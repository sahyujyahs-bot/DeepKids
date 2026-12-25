/* 3D scenes about chemistry, changes, forces, energy and materials (list: app/content/3d_sims/MASTER.md): the periodic
   table as a map, four kinds of reaction, the ion jigsaw, the refinery tower, ink up a paper strip, rust using up air,
   egg threads, the pull inside a nucleus, reading a forcemeter, force diagrams, the torch jar on a balance, the sheet
   and marbles, moong in the dark and the plate that follows a magnet. Engine and the way a scene is written:
   12-sim-engine.js. Pieces reused from other files: chemBench, chemGlass (12-sims-chem.js), atomTap, atomRnd
   (12-sims-atoms.js) and mechText (12-sims-mechanics.js). */
const c2Mesh = (T, geo, color, [x, y, z], rough) => {
  const m = new T.Mesh(geo, simMat(T, color, rough ?? 0.6));
  m.position.set(x, y, z);
  return m;
};
const c2Look = (S, from, at, near, far) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...at);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
};
const C2_SUB = "₀₁₂₃₄₅₆₇₈₉";

/* chemistry.elements: the first 54 elements laid out by their number of protons. Masses are how many times as heavy as
   a hydrogen atom one atom is, rounded. Families: a alkali metals, e alkaline earth metals, t transition metals,
   p other metals, m metalloids, n non-metals, h halogens, g noble gases. */
const PT_FAMILIES = {
  a: ["Alkali metals", 0xff6b5a, "soft metals that fizz or flame in water", true],
  e: ["Alkaline earth metals", 0xffa03c, "metals like the calcium in bones and chalk", true],
  t: ["Transition metals", 0xe8cf4a, "strong, shiny metals such as iron, copper and silver"],
  p: ["Other metals", 0x9aa7b8, "softer metals such as aluminium and tin"],
  m: ["Metalloids", 0x52c7a0, "in between a metal and a non-metal, like the silicon in chips"],
  n: ["Non-metals", 0x58a6ff, "the stuff of air and of living bodies"],
  h: ["Halogens", 0xc77dff, "sharp non-metals that make salts with metals", true],
  g: ["Noble gases", 0xff8ad0, "gases that hardly ever join with anything", true],
};
const PT_ELEMENTS =
  "H Hydrogen 1 n,He Helium 4 g,Li Lithium 7 a,Be Beryllium 9 e,B Boron 11 m,C Carbon 12 n,N Nitrogen 14 n,O Oxygen 16 n,F Fluorine 19 h,Ne Neon 20 g,Na Sodium 23 a,Mg Magnesium 24 e,Al Aluminium 27 p,Si Silicon 28 m,P Phosphorus 31 n,S Sulphur 32 n,Cl Chlorine 35.5 h,Ar Argon 40 g,K Potassium 39 a,Ca Calcium 40 e,Sc Scandium 45 t,Ti Titanium 48 t,V Vanadium 51 t,Cr Chromium 52 t,Mn Manganese 55 t,Fe Iron 56 t,Co Cobalt 59 t,Ni Nickel 59 t,Cu Copper 63.5 t,Zn Zinc 65 t,Ga Gallium 70 p,Ge Germanium 73 m,As Arsenic 75 m,Se Selenium 79 n,Br Bromine 80 h,Kr Krypton 84 g,Rb Rubidium 85.5 a,Sr Strontium 88 e,Y Yttrium 89 t,Zr Zirconium 91 t,Nb Niobium 93 t,Mo Molybdenum 96 t,Tc Technetium 98 t,Ru Ruthenium 101 t,Rh Rhodium 103 t,Pd Palladium 106 t,Ag Silver 108 t,Cd Cadmium 112 t,In Indium 115 p,Sn Tin 119 p,Sb Antimony 122 m,Te Tellurium 128 m,I Iodine 127 h,Xe Xenon 131 g"
    .split(",")
    .map((row, i) => {
      const [s, name, mass, fam] = row.split(" "),
        z = i + 1,
        // column and row of the usual table
        at =
          z === 1
            ? [0, 0]
            : z === 2
              ? [17, 0]
              : z < 11
                ? [z < 5 ? z - 3 : z + 7, 1]
                : z < 19
                  ? [z < 13 ? z - 11 : z - 1, 2]
                  : z < 37
                    ? [z - 19, 3]
                    : [z - 37, 4];
      return { s, name, mass: +mass, fam, z, at };
    });
const PT_GASES = [1, 2, 7, 8, 9, 10, 17, 18, 36, 54];
SIMS["periodic-table-map"] = {
  title: "The periodic table as a map",
  run(S) {
    const { T, scene } = S,
      box = new T.BoxGeometry(0.9, 1, 0.9).translate(0, 0.5, 0),
      face = new T.PlaneGeometry(0.86, 0.86).rotateX(-Math.PI / 2),
      title = S.label("", [0, 1, -3.2], 1.25),
      fams = Object.keys(PT_FAMILIES),
      cells = PT_ELEMENTS.map((el) => {
        const cv = document.createElement("canvas"),
          g = cv.getContext("2d"),
          col = new T.Color(PT_FAMILIES[el.fam][1]),
          body = c2Mesh(T, box, col.getHex(), [el.at[0] - 8.5, 0, el.at[1] - 2], 0.5),
          top = new T.Mesh(face, new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv) }));
        cv.width = cv.height = 64;
        g.fillStyle = "#" + col.getHexString();
        g.fillRect(0, 0, 64, 64);
        g.fillStyle = "#101828";
        g.font = "700 38px sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText(el.s, 32, 35);
        body.userData.el = el;
        body.add(top);
        scene.add(body);
        return { el, body, top, col };
      });
    let upTo = 54,
      tall = true,
      fam = -1,
      picked = null;
    S.ambient.intensity = 1.5;
    c2Look(S, [0, 21, 11], [0, 0, -2.4], 8, 32);
    // the names of the families, each in its own colour, above the table
    fams.forEach((f, i) => {
      const name = PT_FAMILIES[f][0],
        tag = S.label(
          name.length > 14 ? name.replace(" metals", "") : name,
          [i < 4 ? -5 : 5, 1, -8.9 + (i % 4) * 1.45],
          1.25,
        );
      tag.material.color.setHex(PT_FAMILIES[f][1]);
    });
    const show = () => {
      for (const { el, body, top, col } of cells) {
        const lit = fam < 0 || el.fam === fams[fam],
          h = tall ? 0.25 + (el.mass / 131) * 2.2 : 0.25;
        body.visible = el.z <= upTo;
        body.scale.y = h;
        top.position.y = 1 + 0.01 / h;
        body.material.color.copy(col).multiplyScalar(lit ? 1 : 0.22);
        top.material.color.setScalar(lit ? 1 : 0.3);
        body.material.emissive.setHex(el === picked ? 0x555555 : 0);
      }
      title.userData.set(
        picked ? `${picked.s} · ${picked.name} · ${picked.z}` : fam < 0 ? "Tap a box" : PT_FAMILIES[fams[fam]][0],
      );
      if (picked) {
        const [name] = PT_FAMILIES[picked.fam],
          state = PT_GASES.includes(picked.z) ? "a gas" : picked.z === 35 ? "a liquid" : "a solid";
        S.say(
          `${picked.name}: ${picked.z} proton${picked.z > 1 ? "s" : ""}, ${state}, in the ${name.toLowerCase()} family.` +
            (picked.z === 1
              ? " It is not a metal; some tables put it in two places."
              : tall
                ? ` One atom is about ${picked.mass} times as heavy as hydrogen.`
                : ""),
        );
      } else if (fam >= 0) {
        const [name, , about, column] = PT_FAMILIES[fams[fam]];
        S.say(`${name}: ${about}.` + (column ? " They share a column because they behave alike." : " Tap a box."));
      } else if (upTo < 54)
        S.say(
          `The first ${upTo} element${upTo > 1 ? "s" : ""}, in order of protons. Each new row starts after a noble gas.`,
        );
      else
        S.say(
          "Elements 1 to 54 by protons (118 exist). Colour shows the family" +
            (tall ? "; a tall box is a heavy atom" : "") +
            ". Tap a box.",
        );
    };
    S.slider("Protons up to", [1, 54, 54, 1], "", (v) => {
      upTo = v;
      if (picked && picked.z > v) picked = null;
      show();
    });
    S.buttons([
      [
        "Next family",
        () => {
          fam = fam + 1 < fams.length ? fam + 1 : -1;
          picked = null;
          show();
        },
      ],
      [
        "All families",
        () => {
          fam = -1;
          picked = null;
          show();
        },
      ],
    ]);
    S.toggle("Tall = heavy atom", true, (on) => ((tall = on), show()));
    atomTap(
      S,
      () => cells.filter((c) => c.body.visible).map((c) => c.body),
      (hit) => {
        picked = hit ? hit.object.userData.el : null;
        show();
      },
    );
  },
};

/* chemistry.kinds-of-reactions: joining, splitting, swapping and burning with the same balls. Each atom is
   [kind, x and y before, x and y after]; `before` and `after` list which atoms are joined. */
const REACT_ATOMS = {
  H: [0xffffff, 0.3, "Hydrogen"],
  O: [0xff4338, 0.46, "Oxygen"],
  C: [0x5a6070, 0.5, "Carbon"],
  Fe: [0x9aa3b5, 0.58, "Iron"],
  Cu: [0xd98a4a, 0.58, "Copper"],
  S: [0xffe030, 0.52, "Sulphur"],
};
const REACT_WATER = {
  atoms: [
    ["H", -3.2, 1.2, -2.35, 1.5],
    ["H", -2.4, 1.2, -0.85, 1.5],
    ["H", -3.2, -1.2, 0.85, -0.3],
    ["H", -2.4, -1.2, 2.35, -0.3],
    ["O", 1.6, 0.6, -1.6, 0.9],
    ["O", 1.6, -0.6, 1.6, -0.9],
  ],
  before: [
    [0, 1],
    [2, 3],
    [4, 5],
  ],
  after: [
    [4, 0],
    [4, 1],
    [5, 2],
    [5, 3],
  ],
};
const REACT_KINDS = [
  {
    name: "Join",
    to: "water",
    tagAt: {
      O: [
        [0, -0.76],
        [0, -0.76],
      ],
    },
    eq: "2 H₂ + O₂ → 2 H₂O",
    ...REACT_WATER,
    says: "Joining: hydrogen and oxygen become water. This one also gives out heat and light, so it is burning too.",
  },
  {
    name: "Split",
    to: "hydrogen and oxygen",
    tagAt: {
      O: [
        [0, -0.76],
        [0, -0.76],
      ],
    },
    eq: "2 H₂O → 2 H₂ + O₂",
    atoms: REACT_WATER.atoms.map(([k, a, b, c, d]) => [k, c, d, a, b]),
    before: REACT_WATER.after,
    after: REACT_WATER.before,
    says: "Splitting: electricity pulls water apart into hydrogen and oxygen, the joining reaction run backwards.",
  },
  {
    name: "Swap",
    to: "iron sulphate and copper",
    tagAt: {
      Cu: [
        [-1.1, 0],
        [-1.1, 0],
      ],
      S: [
        [2, 0],
        [2, 0],
      ],
    },
    eq: "Fe + CuSO₄ → FeSO₄ + Cu",
    atoms: [
      ["Fe", -3, 1.3, 0.2, 0],
      ["Cu", 0.2, 0, -1.6, -1.8],
      ["S", 1.9, 0, 1.9, 0],
      ["O", 1.1, 0.8, 1.1, 0.8],
      ["O", 2.7, 0.8, 2.7, 0.8],
      ["O", 1.1, -0.8, 1.1, -0.8],
      ["O", 2.7, -0.8, 2.7, -0.8],
    ],
    before: [
      [2, 3],
      [2, 4],
      [2, 5],
      [2, 6],
      [1, 3],
      [1, 5],
    ],
    after: [
      [2, 3],
      [2, 4],
      [2, 5],
      [2, 6],
      [0, 3],
      [0, 5],
    ],
    says: "Swapping: iron in blue copper sulphate water takes copper's place, and the copper coats the nail brown. Sulphur and its four oxygens stay together.",
  },
  {
    name: "Burn",
    to: "carbon dioxide and water",
    tagAt: {
      C: [
        [1, 0],
        [0, -0.8],
      ],
    },
    eq: "CH₄ + 2 O₂ → CO₂ + 2 H₂O",
    atoms: [
      ["C", -2.4, 0, 0, 1.3],
      ["H", -3.2, 0.8, -2.55, -0.5],
      ["H", -1.6, 0.8, 1.05, -0.5],
      ["H", -3.2, -0.8, -1.05, -0.5],
      ["H", -1.6, -0.8, 2.55, -0.5],
      ["O", 1, 1.2, -1.2, 1.3],
      ["O", 2.2, 1.2, 1.2, 1.3],
      ["O", 1, -1.2, -1.8, -1.1],
      ["O", 2.2, -1.2, 1.8, -1.1],
    ],
    before: [
      [0, 1],
      [0, 2],
      [0, 3],
      [0, 4],
      [5, 6],
      [7, 8],
    ],
    after: [
      [0, 5],
      [0, 6],
      [7, 1],
      [7, 3],
      [8, 2],
      [8, 4],
    ],
    says: "Burning: methane, a cooking gas, reacts with oxygen and gives out heat and light. It becomes carbon dioxide and water.",
  },
];
SIMS["join-split-swap-burn"] = {
  title: "Join, split, swap, burn",
  run(S) {
    const { T, scene } = S,
      ball = new T.SphereGeometry(1, 20, 14),
      stickMat = simMat(T, 0xc9d2e3, 0.5),
      atoms = new T.Group(),
      sticks = new T.Group(),
      panel = mechText(S, [0, 0, 0], 0.0095, 2, true),
      tags = Array.from({ length: 4 }, () => S.label("", [0, 0, 0], 0.55)),
      stage = S.label("", [0, 3.45, 0], 0.75);
    let kind = 3,
      kinds = [], // each kind of atom in this reaction, named once
      p = 0,
      playing = false,
      equation = false,
      slider;
    scene.add(atoms, sticks);
    S.ambient.intensity = 1.4;
    c2Look(S, [0, -0.9, 12], [0, -0.9, 0], 5, 14);
    S.label("stick = joined", [0, 2.85, 0], 0.55);
    const place = () => {
      const k = REACT_KINDS[kind],
        e = p * p * (3 - 2 * p),
        joins = p < 0.4 ? k.before : p > 0.6 ? k.after : [];
      sticks.children.forEach((s) => s.geometry.dispose());
      sticks.clear();
      atoms.children.forEach((m, i) => {
        const [, x0, y0, x1, y1] = k.atoms[i];
        m.position.set(x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, 0);
      });
      // each kind of atom is named once, beside its first atom (the table says where, before and after)
      tags.forEach((t, j) => {
        const at = k.atoms.findIndex(([el]) => el === kinds[j]);
        if (at < 0) return;
        const [dx, dy] = k.tagAt?.[kinds[j]]?.[p < 0.5 ? 0 : 1] || [0, REACT_ATOMS[kinds[j]][1] + 0.3];
        t.position.set(atoms.children[at].position.x + dx, atoms.children[at].position.y + dy, 0.6);
      });
      for (const [a, b] of joins)
        sticks.add(simRod(T, atoms.children[a].position, atoms.children[b].position, 0.09, stickMat));
      const count = {};
      for (const [el] of k.atoms) count[el] = (count[el] || 0) + 1;
      const tally = Object.entries(count)
        .map(([el, n]) => `${n} ${el}`)
        .join(" · ");
      panel.set(equation ? [k.eq, `Atoms: ${tally}`] : [`Atoms: ${tally}`]);
      stage.userData.set(p < 0.4 ? "Before" : p > 0.6 ? "After" : "Atoms swap partners");
      S.say(
        p < 0.4
          ? k.says + " Same colour, same kind of atom."
          : p > 0.6
            ? `After: ${k.to}, made of the very same atoms. None was made and none was lost.`
            : "Old joins break; atoms find new partners. A model: real atoms have no colour, and real reactions take many steps.",
      );
    };
    const choose = (i) => {
      kind = i;
      playing = false;
      atoms.clear();
      REACT_KINDS[i].atoms.forEach(([el]) => {
        const [color, r] = REACT_ATOMS[el],
          m = new T.Mesh(ball, simMat(T, color, 0.45));
        m.scale.setScalar(r);
        atoms.add(m);
      });
      kinds = [...new Set(REACT_KINDS[i].atoms.map(([el]) => el))];
      tags.forEach((t, j) => {
        t.visible = j < kinds.length;
        if (kinds[j]) t.userData.set(REACT_ATOMS[kinds[j]][2]);
      });
      slider ? slider.set(0) : place();
    };
    choose(3);
    slider = S.slider("Reaction", [0, 1, 0.25, 0.025], "", (v) => ((p = v), place()));
    S.buttons([
      ...REACT_KINDS.map((k, i) => [k.name, () => choose(i)]),
      [
        "React",
        () => {
          if (S.calm) return slider.set(1);
          if (p >= 1) slider.set(0);
          playing = true;
        },
      ],
    ]);
    S.toggle("Show the equation", false, (on) => ((equation = on), place()));
    S.frame((dt) => {
      if (!playing) return;
      slider.set(Math.min(1, p + dt * 0.3));
      if (p >= 1) playing = false;
    });
  },
};

/* chemistry.names-and-formulas: ions fit until the charges add up to zero. Each plus charge is a bead, each minus
   charge a ring; the rows are the same length when every bead has a ring. */
const ION_PLUS = [
  ["Na", "Sodium", 1],
  ["Mg", "Magnesium", 2],
  ["Al", "Aluminium", 3],
  ["Ca", "Calcium", 2],
];
const ION_MINUS = [
  ["Cl", "chloride", 1],
  ["O", "oxide", 2],
];
const ION_KNOWN = {
  NaCl: "This is table salt.",
  CaO: "This is quicklime (chuna is made from it).",
  "Al₂O₃": "Rubies and sapphires are mostly this.",
  "CaCl₂": "This is used to melt ice on roads.",
};
SIMS["ion-jigsaw"] = {
  title: "The ion jigsaw",
  run(S) {
    const { T, scene } = S,
      U = 0.8,
      rows = [new T.Group(), new T.Group()],
      names = [S.label("", [0, 1.75, 0], 0.6), S.label("", [0, -1.75, 0], 0.6)],
      result = S.label("", [0, 2.6, 0], 0.9),
      bead = new T.SphereGeometry(0.16, 14, 10),
      ring = new T.TorusGeometry(0.24, 0.06, 8, 20);
    let plus = 2,
      minus = 1,
      nPlus = 2,
      nMinus = 2;
    scene.add(...rows);
    S.ambient.intensity = 1.4;
    c2Look(S, [0, -0.5, 11], [0, -0.5, 0], 5, 14);
    S.label("bead = plus", [-2.2, 3.5, 0], 0.5);
    S.label("ring = minus", [2.2, 3.5, 0], 0.5);
    const show = () => {
      const [ps, pName, pc] = ION_PLUS[plus],
        [ms, mName, mc] = ION_MINUS[minus],
        totals = [nPlus * pc, nMinus * mc];
      rows.forEach((g, r) => {
        const n = r ? nMinus : nPlus,
          c = r ? mc : pc,
          y = r ? -0.75 : 0.75;
        g.clear();
        for (let i = 0; i < n; i++) {
          const x = -3.6 + (i * c + c / 2) * U;
          g.add(c2Mesh(T, new T.BoxGeometry(c * U - 0.08, 1, 0.8), r ? 0x4f95e8 : 0xf0824e, [x, y, 0], 0.5));
          for (let k = 0; k < c; k++) {
            const m = c2Mesh(T, r ? ring : bead, r ? 0xbfe0ff : 0xffe08a, [-3.6 + (i * c + k + 0.5) * U, 0, 0.3], 0.3);
            m.position.y = r ? -0.02 : 0.02;
            g.add(m);
          }
        }
        names[r].position.x = -3.6 + (n * c * U) / 2;
        names[r].userData.set(r ? `${mName[0].toUpperCase() + mName.slice(1)} −${mc}` : `${pName} +${pc}`);
      });
      const done = totals[0] === totals[1],
        gcd = (a, b) => (b ? gcd(b, a % b) : a),
        f = gcd(nPlus, nMinus),
        sub = (n) => (n / f > 1 ? C2_SUB[n / f] : ""),
        formula = ps + sub(nPlus) + ms + sub(nMinus);
      result.userData.set(done ? `${formula} · ${pName.toLowerCase()} ${mName}` : `${totals[0]}+ and ${totals[1]}−`);
      S.say(
        done
          ? `Every plus bead sits in a minus ring: ${totals[0]} plus and ${totals[1]} minus add up to zero. The formula ${formula} gives how many of each. ${ION_KNOWN[formula] || ""}`
          : `${totals[0]} plus against ${totals[1]} minus. Add ${totals[0] > totals[1] ? "minus" : "plus"} ions, or take some away, until the rows match.`,
      );
    };
    S.slider("Plus ions", [1, 3, 2, 1], "", (v) => ((nPlus = v), show()));
    S.slider("Minus ions", [1, 3, 2, 1], "", (v) => ((nMinus = v), show()));
    S.buttons([
      ["Change the metal", () => ((plus = (plus + 1) % ION_PLUS.length), show())],
      ["Change the non-metal", () => ((minus = (minus + 1) % ION_MINUS.length), show())],
    ]);
  },
};

/* chemistry.chemistry-in-industry: the refinery tower. Each part of crude oil: name, chain length, the furnace heat at
   which it starts to boil off and the heat by which most of it has (°C, about), the height it is collected at, colour. */
const REFINERY = [
  ["LPG gas", "3 or 4", -50, 0, 6, 0xbfe8ff],
  ["Petrol", "about 5 to 12", 40, 200, 4.6, 0xffe27a],
  ["Kerosene", "about 10 to 16", 150, 275, 3.2, 0xffa95c],
  ["Diesel", "about 12 to 20", 250, 350, 1.8, 0xd08040],
  ["Bitumen", "the longest", 9999, 9999, 0.35, 0x8a7468],
];
SIMS["refinery-tower"] = {
  title: "The refinery tower",
  run(S) {
    const { T, scene } = S,
      PER = 12,
      dots = REFINERY.map(([, , , , , color]) => {
        const m = new T.InstancedMesh(new T.SphereGeometry(0.11, 10, 8), new T.MeshBasicMaterial({ color }), PER);
        m.frustumCulled = false;
        scene.add(m);
        return m;
      }),
      furnace = c2Mesh(T, new T.BoxGeometry(1.5, 1.1, 1.4), 0x553333, [-2.3, 0.55, 0], 0.8),
      panel = mechText(S, [0, 0, 0], 0.0085, 6, true),
      m4 = new T.Matrix4();
    let heat = 220,
      numbers = false,
      clock = 0;
    scene.add(
      new T.Mesh(
        new T.CylinderGeometry(1.05, 1.05, 6.4, 32, 1, true),
        new T.MeshStandardMaterial({
          color: 0xcfe0f5,
          transparent: true,
          opacity: 0.2,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ).translateY(3.2),
      furnace,
      c2Mesh(T, new T.CylinderGeometry(0.12, 0.12, 1.4, 10).rotateZ(Math.PI / 2), 0x8892a6, [-1.5, 0.5, 0], 0.5),
    );
    REFINERY.forEach(([name, , , , y, color], i) => {
      S.label(name, [3.5, y, 0], 0.75).material.color.setHex(color); // each name in its part's dot colour
      scene.add(
        c2Mesh(T, new T.CylinderGeometry(0.1, 0.1, 1.3, 10).rotateZ(Math.PI / 2), 0x8892a6, [1.6, y, 0], 0.5),
        ...(i && i < 4
          ? [c2Mesh(T, new T.CylinderGeometry(1.03, 1.03, 0.05, 32), 0x6f7c93, [0, y - 0.18, 0], 0.6)]
          : []),
      );
    });
    S.label("furnace", [-2.3, 1.5, 0], 0.7);
    S.label("cooler top", [0, 6.95, 0], 0.7);
    S.label("glass tower", [-2.9, 4.6, 0], 0.7);
    S.label("hot vapour", [-2.9, 3.3, 0], 0.7);
    S.ambient.intensity = 1.4;
    c2Look(S, [0.4, 2.2, 13.4], [0.4, 1.6, 0], 6, 18);
    const share = ([, , lo, hi]) => (hi > 9000 ? 1 : simClamp((heat - lo) / (hi - lo)));
    const draw = () => {
      REFINERY.forEach((part, i) => {
        const y = part[4],
          n = Math.ceil(share(part) * PER);
        dots[i].count = n;
        for (let k = 0; k < n; k++) {
          const u = (k / PER + clock * 0.12 + i * 0.13) % 1,
            a = k * 2.4 + i,
            // up the tower (or along the bottom, for bitumen), then out through the pipe
            up = Math.min(1, u / 0.7),
            out = Math.max(0, (u - 0.7) / 0.3);
          m4.setPosition(
            out ? 0.9 + out * 1.3 : Math.cos(a) * 0.6 * (1 - up * 0.3),
            i === 4 ? y : 0.4 + (y - 0.4) * up,
            out ? 0 : Math.sin(a) * 0.6,
          );
          dots[i].setMatrixAt(k, m4);
        }
        dots[i].instanceMatrix.needsUpdate = true;
      });
    };
    const show = () => {
      const off = REFINERY.filter((p) => p[3] < 9000 && share(p) > 0).map((p) =>
        p[0].replace(/^[A-Z][a-z]/, (c) => c.toLowerCase()),
      );
      panel.set(numbers ? ["Carbons in a chain"].concat(REFINERY.map((p) => `${p[0]}: ${p[1]}`)) : []);
      furnace.material.color.setHex(0x553333).lerp(new T.Color(0xff5a1e), simClamp((heat - 20) / 380));
      draw();
      S.say(
        `Furnace at about ${heat} °C: ${off.join(", ")} boil${off.length > 1 ? "" : "s"} off and rise` +
          (heat >= 350
            ? ". Thick bitumen never boils: it runs out at the bottom and binds our roads."
            : ", short chains highest. Longer chains need more heat: turn the furnace up."),
      );
    };
    S.slider("Furnace heat", [20, 400, 220, 10], " °C", (v) => ((heat = v), show()));
    S.toggle("Show chain lengths", false, (on) => ((numbers = on), show()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

/* chemistry-detectives.finding-out-whats-inside: ink travels up a paper strip. Each dye is [colour, share of the
   water's climb it travels]; a share of 0 means the liquid cannot dissolve that ink. Shares are model values. */
const INK_PENS = [
  [
    "Pen A",
    [
      ["#1f6fe0", 0.86],
      ["#e0342c", 0.56],
      ["#f2c200", 0.3],
    ],
  ],
  [
    "Pen B",
    [
      ["#12b3c7", 0.9],
      ["#a23bd6", 0.6],
      ["#f07a1c", 0.34],
    ],
  ],
  ["Marker", [["#1a1a1a", 0]]],
  ["Note ink", null],
];
const INK_SPIRIT_MARKER = [
  ["#5b2bd0", 0.74],
  ["#0d5c4a", 0.42],
];
SIMS["ink-up-the-strip"] = {
  title: "Ink travels up the strip",
  run(S) {
    const { T, scene } = S,
      W = 64,
      H = 320,
      DOT = 0.14, // where the ink dot sits, as a share of the strip from the bottom
      liquid = c2Mesh(T, new T.BoxGeometry(6, 0.3, 1.4), 0x4d9be0, [0, 0.2, 0], 0.2),
      strips = INK_PENS.map(([name], i) => {
        const cv = document.createElement("canvas"),
          m = new T.Mesh(
            new T.PlaneGeometry(0.85, 4.25),
            new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv), side: T.DoubleSide }),
          );
        cv.width = W;
        cv.height = H;
        m.position.set(i * 1.45 - 2.175, 2.3, 0);
        scene.add(m);
        S.label(name, [m.position.x, 4.95, 0], 0.55);
        return { g: cv.getContext("2d"), m };
      });
    let minutes = 6,
      spirit = false;
    scene.add(
      liquid,
      c2Mesh(T, new T.BoxGeometry(6.4, 0.12, 1.8), 0x9aa7b8, [0, 0, 0], 0.5),
      c2Mesh(T, new T.CylinderGeometry(0.07, 0.07, 6.4, 10).rotateZ(Math.PI / 2), 0xe0b050, [0, 4.45, 0], 0.6),
    );
    S.ambient.intensity = 1.4;
    c2Look(S, [0, 1.3, 11.6], [0, 0.9, 0], 4, 13);
    S.label("water in a tray", [0, -0.5, 0.9], 0.6);
    S.label("ink starts ▸", [-3.9, 0.77, 0], 0.55);
    S.label("paper strip", [-4, 2.4, 0], 0.55);
    S.label("stick", [-3.7, 4.45, 0], 0.55);
    const edge = S.label("◂ water edge", [3.9, 0, 0], 0.55),
      bands = S.label("◂ dye bands", [3.9, 0, 0], 0.55);
    const show = () => {
      const front = 0.05 + 0.9 * Math.sqrt(minutes / 10), // the wet edge, as a share of the strip (fast first, then slower)
        run = Math.max(0, front - DOT);
      liquid.material.color.setHex(spirit ? 0xcfd8e6 : 0x4d9be0);
      edge.position.y = 0.175 + 4.25 * front;
      bands.position.y = 0.175 + 4.25 * (DOT + 0.45 * run);
      bands.visible = run > 0.25;
      edge.userData.set(spirit ? "◂ spirit edge" : "◂ water edge");
      strips.forEach(({ g, m }, i) => {
        const dyes = (i === 3 ? INK_PENS[1][1] : i === 2 && spirit ? INK_SPIRIT_MARKER : INK_PENS[i][1]).map(
          ([c, share]) => [c, share * (spirit && i !== 2 ? 0.9 : 1)],
        );
        g.globalCompositeOperation = "source-over";
        g.fillStyle = "#f6f1e4";
        g.fillRect(0, 0, W, H);
        g.fillStyle = spirit ? "#e6e7e2" : "#d9e6ee";
        g.fillRect(0, H * (1 - front), W, H * front);
        g.globalCompositeOperation = "multiply";
        for (const [c, share] of dyes) {
          const y = H * (1 - DOT - share * run),
            tall = 15 + share * run * 60;
          g.fillStyle = c;
          g.globalAlpha = share * run > 0.02 ? 0.85 : 1;
          g.beginPath();
          g.ellipse(W / 2, y, 12 + share * run * 22, tall / 2, 0, 0, 7);
          g.fill();
        }
        g.globalAlpha = 1;
        m.material.map.needsUpdate = true;
      });
      S.say(
        run <= 0
          ? "Each strip has one dark dot of ink: a pen, a marker, or the note's ink. Their ends dip in the liquid. Slide the minutes on."
          : spirit
            ? "Spirit can dissolve the marker's ink, so now the marker splits into dyes too."
            : "The liquid carries the dyes up; the paper holds each back differently, so one dot spreads into bands. Marker ink does not dissolve in water." +
              (run > 0.3 ? " Which pen wrote the note? (A model.)" : ""),
      );
    };
    S.slider("Minutes", [0, 10, 6, 0.25], " min", (v) => ((minutes = v), show()));
    S.toggle("Spirit instead of water", false, (on) => ((spirit = on), show()));
  },
};

/* changes.chemical-reactions: wet steel wool rusts in an upturned glass. Oxygen, about a fifth of the air (5 dots in
   25 here), ends up in the rust, and the water climbs about a fifth of the way. */
SIMS["rust-uses-air"] = {
  title: "Rust uses up the air",
  run(S) {
    const { T, scene } = S,
      LEVEL = 0.45,
      TOP = 3.4,
      dish = chemGlass(T, 2.4, 0.75, 0x3b8ed0, 0.6),
      jar = chemGlass(T, 1, TOP - 0.1, 0x3b8ed0, 0.1),
      wool = c2Mesh(T, new T.SphereGeometry(0.42, 9, 7), 0x9aa3b5, [0, TOP - 0.6, 0], 0.9),
      rnd = atomRnd(11),
      gas = Array.from({ length: 25 }, (_, i) => {
        const m = c2Mesh(T, new T.SphereGeometry(0.12, 10, 8), i < 5 ? 0xff5a4d : 0x6f9bff, [0, 0, 0], 0.4),
          a = rnd() * 6.28,
          r = 0.25 + Math.sqrt(rnd()) * 0.6;
        m.userData = { x: Math.cos(a) * r, z: Math.sin(a) * r, u: rnd(), w: rnd() * 6.28 };
        scene.add(m);
        return m;
      }),
      push = simArrow(S, 0xffd24a),
      mark = S.label("◂ water level", [2.9, 1, 0], 0.6);
    let days = 3,
      salt = false,
      clock = 0;
    jar.group.position.y = 0.1;
    jar.group.add(c2Mesh(T, new T.CylinderGeometry(1, 1, 0.06, 32), 0xdfefff, [0, TOP - 0.1, 0], 0.1));
    jar.group.children[2].material = jar.glass.material;
    scene.add(dish.group, jar.group, wool);
    push.set(-1.7, 1.7, 0, 0, -1.1, 0);
    S.label("air pushes down", [-2.6, 2.2, 0], 0.6);
    S.label("wet steel wool", [0, TOP + 0.5, 0], 0.6);
    S.label("upturned glass", [3.2, 3.2, 0], 0.6);
    S.label("dish of water", [-3.3, 0.3, 0], 0.6);
    S.label("red: oxygen", [3.2, 2.5, 0], 0.6);
    S.label("blue: nitrogen", [3.2, 1.9, 0], 0.6);
    S.ambient.intensity = 1.4;
    c2Look(S, [0, 1.3, 9.5], [0, 0.8, 0], 4.5, 14);
    const used = () => 1 - Math.exp(-days / (salt ? 0.9 : 2.4));
    const place = () => {
      const gone = Math.round(used() * 5),
        level = LEVEL + ((TOP - LEVEL) / 5) * (gone / 5);
      gas.forEach((m, i) => {
        const { x, z, u, w } = m.userData,
          jig = S.calm ? 0 : 0.05;
        m.visible = i >= gone;
        m.position.set(
          x + Math.sin(clock * 3 + w) * jig,
          level + 0.15 + u * (TOP - 1.25 - level) + Math.cos(clock * 2.3 + w) * jig,
          z,
        );
      });
      return [gone, level];
    };
    const show = () => {
      const [gone, level] = place();
      jar.liquid.scale.y = (level - 0.1) / (TOP - 0.1);
      wool.material.color.setHex(0x9aa3b5).lerp(new T.Color(0xb5532a), used());
      mark.position.y = level;
      S.say(
        (gone === 0
          ? "Day 0. Wet steel wool sits in an upturned glass of air: red dots are oxygen, about a fifth of the air, and blue dots are nitrogen."
          : gone < 5
            ? `Day ${days}. Iron, water and oxygen are joining into rust: ${gone} of the 5 oxygen dots ${gone > 1 ? "are" : "is"} locked in it.`
            : `Day ${days}. Nearly all the oxygen is in the rust, and the water has climbed about a fifth of the way.`) +
          (gone ? " The air outside pushes the water in; it is not sucked." : "") +
          (salt ? " Salt makes iron rust faster." : ""),
      );
    };
    S.slider("Days", [0, 10, 3, 0.5], "", (v) => ((days = v), show()));
    S.toggle("Salt in the water", false, (on) => ((salt = on), show()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

/* changes.reversible-and-irreversible: egg white protein threads. Heat past about 60 to 65 °C shakes the folds open and the
   open threads join into a net; cooling does not undo it. Six threads stand for a number nobody could count. */
SIMS["egg-threads"] = {
  title: "A cooking egg",
  run(S) {
    const { T, scene } = S,
      N = 6,
      LEN = 18,
      rnd = atomRnd(4),
      beads = new T.InstancedMesh(new T.SphereGeometry(0.13, 10, 8), simMat(T, 0xffffff, 0.4), N * LEN),
      white = new T.Mesh(
        new T.SphereGeometry(1, 32, 20),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.1, depthWrite: false }),
      ),
      folded = [],
      tangled = [],
      m4 = new T.Matrix4(),
      colour = new T.Color();
    let heat = 25,
      hottest = 25,
      clock = 0;
    for (let i = 0; i < N; i++) {
      const cx = (i % 3) * 2.3 - 2.3,
        cy = i < 3 ? 1 : -1;
      let x = (rnd() - 0.5) * 4,
        y = (rnd() - 0.5) * 2.4,
        z = (rnd() - 0.5) * 0.8;
      for (let k = 0; k < LEN; k++) {
        const a = k * 2.4,
          b = k * 0.37,
          turn = rnd() * 6.28;
        folded.push([cx + Math.sin(b) * Math.cos(a) * 0.42, cy + Math.cos(b) * 0.42, Math.sin(b) * Math.sin(a) * 0.42]);
        tangled.push([x, y, z]);
        x += Math.cos(turn) * 0.42 - x * 0.03;
        y += Math.sin(turn) * 0.42 - y * 0.06;
        z += (rnd() - 0.5) * 0.3 - z * 0.2;
        beads.setColorAt(i * LEN + k, colour.setHSL(i / N, 0.75, 0.62));
      }
    }
    white.scale.set(4, 2.6, 1.2);
    scene.add(white, beads);
    S.ambient.intensity = 1.5;
    c2Look(S, [0, -0.2, 9.5], [0, -0.55, 0], 5, 14);
    S.label("egg white", [0, 0.05, 0], 0.7);
    S.label("protein threads", [0, 3.05, 0], 0.7);
    const state = S.label("", [-3, 2.1, 0], 0.7),
      temp = S.label("", [3, 2.1, 0], 0.8);
    const cooked = () => simClamp((hottest - 62) / 22);
    const place = () => {
      const c = cooked(),
        e = c * c * (3 - 2 * c),
        jig = S.calm ? 0 : 0.015 + ((heat - 20) / 80) * 0.07;
      folded.forEach((f, i) => {
        const t = tangled[i];
        m4.setPosition(
          f[0] + (t[0] - f[0]) * e + Math.sin(clock * 9 + i * 1.7) * jig,
          f[1] + (t[1] - f[1]) * e + Math.cos(clock * 8 + i * 2.3) * jig,
          f[2] + (t[2] - f[2]) * e,
        );
        beads.setMatrixAt(i, m4);
      });
      beads.instanceMatrix.needsUpdate = true;
    };
    const show = () => {
      const c = cooked();
      white.material.opacity = 0.08 + c * 0.5;
      place();
      state.userData.set(c === 0 ? "folded" : c < 1 ? "unfolding" : "tangled");
      temp.userData.set(`${heat} °C`);
      S.say(
        c === 0
          ? `Raw egg white at ${heat} °C: each coloured string of beads is a protein thread, folded small, so the white is runny and clear. Six stand for far more.`
          : heat < hottest - 5
            ? `Cooled to ${heat} °C: the tangle stays. No thread broke, but they are too knotted to undo themselves, so this change does not go back.`
            : c < 1
              ? `${heat} °C. From about 60 to 65 °C the folds shake open and the open threads stick to each other.`
              : `${heat} °C. Cooked: the threads form one net that holds the water still, so the white is solid and no longer clear.`,
      );
    };
    S.slider("Heat", [20, 100, 25, 1], " °C", (v) => {
      heat = v;
      hottest = Math.max(hottest, v);
      show();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

/* forces.four-forces: one proton moved away from a small nucleus. The electric push fades slowly with distance; the
   strong pull is much bigger close in and is gone a few proton-widths out. Arrow lengths are a picture, not measured. */
SIMS["nucleus-tug"] = {
  title: "Inside the nucleus",
  run(S) {
    const { T, scene } = S,
      ball = new T.SphereGeometry(0.5, 24, 16),
      neutrons = [
        [-0.3, 0.5, 0.35],
        [-0.3, -0.5, 0.35],
      ].map((p) => c2Mesh(T, ball, 0x9aa3b5, p, 0.45)),
      mover = c2Mesh(T, ball, 0xff5a4d, [1, 0, 0], 0.45),
      pull = simArrow(S, 0x6fe08a, 0.09),
      push = simArrow(S, 0xffd24a, 0.09),
      pullTag = S.label("strong pull", [0, 0, 0], 0.6),
      pushTag = S.label("electric push", [0, 0, 0], 0.6),
      moverTag = S.label("this proton", [0, 0, 0.6], 0.55),
      neutronTags = [0.75, -0.75].map((y) => S.label("neutron", [-2.1, y, 0], 0.6)),
      verdict = S.label("", [4.2, 2.75, 0], 0.9);
    let gap = 1,
      withNeutrons = true;
    scene.add(c2Mesh(T, ball, 0xff5a4d, [-0.45, 0, -0.35], 0.45), ...neutrons, mover);
    S.label("proton", [-2.1, 0, 0], 0.6);
    S.label("nucleus", [-0.6, -1.5, 0], 0.6);
    pullTag.material.color.setHex(0x6fe08a); // each name in the colour of its arrow
    pushTag.material.color.setHex(0xffd24a);
    S.ambient.intensity = 1.4;
    c2Look(S, [1.9, -0.6, 9.8], [1.9, -1.1, 0], 5, 16);
    const show = () => {
      const x = gap - 0.35,
        electric = 1.6 / (gap * gap),
        strong = (withNeutrons ? 4 : 1.1) * Math.exp(-(gap - 1) / 0.55),
        held = strong > electric;
      mover.position.x = moverTag.position.x = x;
      moverTag.position.y = 0.95;
      neutrons.forEach((n) => (n.visible = withNeutrons));
      neutronTags.forEach((t) => (t.visible = withNeutrons));
      pull.set(x, 1.45, 0, -Math.min(strong, 3.2), 0, 0);
      push.set(x, -1.4, 0, electric, 0, 0);
      pullTag.visible = strong > 0.05;
      pullTag.position.set(x - 0.6, 2, 0);
      pushTag.position.set(x + 0.6, -2, 0);
      verdict.userData.set(held ? "held in" : "pushed away");
      S.say(
        (!withNeutrons
          ? "Two protons alone: the electric push beats the strong pull, so no such nucleus lasts. Neutrons add pull without adding push."
          : held
            ? "Red protons and grey neutrons. Close in, the strong pull is bigger than the electric push, so the proton is held."
            : "Out here the strong pull has faded, but the electric push reaches further, so it wins.") +
          " Arrows are not measured.",
      );
    };
    S.slider("Gap, in proton widths", [1, 6, 1, 0.1], "", (v) => ((gap = v), show()));
    S.toggle("Neutrons in the nucleus", true, (on) => ((withNeutrons = on), show()));
  },
};

/* forces.measuring-forces: a forcemeter whose pointer rides a little in front of its scale. Looked at from above or
   below, the pointer seems to sit at the wrong mark; the scene works the seen reading out from where the eye really is. */
SIMS["read-it-right"] = {
  title: "Read it right",
  run(S) {
    const { T, scene, camera } = S,
      GAP = 0.35, // how far the pointer rides in front of the scale
      STEP = 0.3, // height of one newton on the scale
      ZERO_Y = 5.5,
      FACE_Z = 0.16,
      EYE = 10,
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      pointer = new T.Mesh(new T.BoxGeometry(1.05, 0.06, 0.06), new T.MeshBasicMaterial({ color: 0xe02020 })),
      rod = c2Mesh(T, new T.CylinderGeometry(0.03, 0.03, 1, 8).translate(0, -0.5, 0), 0xc9d2e3, [0, 0, 0], 0.4),
      load = c2Mesh(T, new T.CylinderGeometry(0.5, 0.5, 0.8, 24).translate(0, -1.4, 0), 0xb9c2cf, [0, 0, 0], 0.3);
    let weight = 6,
      zeroOff = 0,
      angle = 25,
      said = "";
    cv.width = 128;
    cv.height = 512;
    g.fillStyle = "#f4efe0";
    g.fillRect(0, 0, 128, 512);
    g.fillStyle = "#16203a";
    g.font = "700 30px sans-serif";
    g.textBaseline = "middle";
    for (let k = 0; k <= 20; k++) {
      const y = 42.7 + k * 21.33;
      g.fillRect(8, y - 1.5, k % 2 ? 26 : 44, 3);
      if (k % 2 === 0) g.fillText(k / 2, 68, y + 1);
    }
    pointer.add(rod, load);
    scene.add(
      c2Mesh(T, new T.BoxGeometry(1.4, 4.2, 0.3), 0x2f6fb5, [0, 4, 0], 0.5),
      new T.Mesh(new T.PlaneGeometry(0.9, 3.6), new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv) })).translateY(
        4,
      ),
      c2Mesh(T, new T.TorusGeometry(0.18, 0.04, 8, 20), 0xc9d2e3, [0, 6.3, 0], 0.4),
      pointer,
    );
    scene.children[scene.children.length - 3].position.z = FACE_Z;
    S.label("forcemeter", [-2.2, 6.45, 0], 0.5);
    S.label("scale, in N", [2.4, 6, 0], 0.5);
    S.label("zero mark ▸", [-2.2, ZERO_Y, 0], 0.5);
    S.label("hook", [1.1, 6.6, 0], 0.5);
    const pointerTag = S.label("◂ red pointer", [2.3, 0, 0], 0.5),
      loadTag = S.label("weight ▸", [-1.6, 0, 0], 0.5);
    S.ambient.intensity = 1.5;
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 12;
    const place = () => {
      const a = (angle * Math.PI) / 180;
      pointer.position.set(0, ZERO_Y - (weight + zeroOff) * STEP, FACE_Z + GAP);
      S.orbit.target.set(0, 2.8, pointer.position.z); // looks at the lower scale: the action sits high
      pointerTag.position.set(2.3, pointer.position.y, FACE_Z + GAP);
      loadTag.position.set(-1.6, pointer.position.y - 1.4, FACE_Z + GAP);
      camera.position.set(0, pointer.position.y + EYE * Math.sin(a), pointer.position.z + EYE * Math.cos(a));
    };
    S.slider("Eye height", [-30, 30, 25, 1], "°", (v) => ((angle = v), place()));
    S.slider("Pull", [0, 9, 6, 0.5], " N", (v) => ((weight = v), place()));
    S.toggle("Zero is off", false, (on) => ((zeroOff = on ? 0.4 : 0), place()));
    S.frame(() => {
      const ahead = camera.position.z - pointer.position.z,
        at = +(weight + zeroOff).toFixed(1),
        seen = +(at + (GAP * (camera.position.y - pointer.position.y)) / Math.max(0.3, ahead) / STEP).toFixed(1),
        text =
          ahead < 0.3
            ? "From behind you cannot read the scale. Come round to the front."
            : Math.abs(seen - at) < 0.1
              ? `Your eye is level with the pointer: it reads ${at} N.` +
                (zeroOff ? "" : " Check the zero, pull steadily, and write the unit: newtons (N).")
              : `From ${seen > at ? "above" : "below"}, the pointer seems to read ${seen} N, but it is at ${at} N: it rides in front of the scale. Bring your eye level.`;
      const full =
        text +
        (zeroOff
          ? ` This forcemeter rests at 0.4 N with nothing on it, so every reading is 0.4 N too big: the true pull is ${weight} N.`
          : "");
      if (full !== said) S.say((said = full));
    });
  },
};

/* forces.everyday-forces: the forces on one thing, found with two questions. Each force is [name, across, up (as shares
   of the Earth's pull), does it come from something touching?]. */
const FORCE_THINGS = [
  {
    name: "Book",
    at: [0, 1.75, 0.7],
    forces: [
      ["Earth pulls", 0, -1, false],
      ["Table pushes", 0, 1, true],
    ],
    touch: "The table touches the book, and pushes up on it.",
    both: "The Earth pulls the book down and the table pushes up just as hard. The forces balance, so the book stays still.",
    names: [
      ["book", 1.5, 2.5],
      ["table", 3.1, 1.3],
    ],
  },
  {
    name: "Bucket",
    at: [0, 2.6, 0.6],
    forces: [
      ["Earth pulls", 0, -1, false],
      ["Rope pulls", 0, 1, true],
    ],
    touch: "The rope touches the bucket, and pulls up on it.",
    both: "The Earth pulls the bucket down and the rope pulls up just as hard. The forces balance, so the bucket hangs still.",
    names: [
      ["bucket", 1.7, 2.4],
      ["rope", 1.2, 3.7],
      ["beam", 2.9, 5.2],
    ],
  },
  {
    name: "Kite",
    at: [1.2, 3.8, 0.1],
    forces: [
      ["Earth pulls", 0, -0.55, false],
      ["String pulls", -0.51, -0.42, true],
      ["Wind pushes", 0.51, 0.97, true],
    ],
    touch: "Two things touch the kite: the string pulls it towards the flyer, and the wind pushes it up and away.",
    both: "The Earth pulls down, the string pulls towards the flyer, and the wind pushes up and away. Together they cancel, so the kite hangs steady.",
    names: [
      ["kite", 2.9, 3.2],
      ["string", -2.7, 1.7],
    ],
  },
  {
    name: "Falling cone",
    at: [0, 3, 0.7],
    forces: [
      ["Earth pulls", 0, -1, false],
      ["Air pushes", 0, 1, true],
    ],
    touch: "Only the air touches the falling paper cone, and pushes up on it.",
    both: "A paper cone falling at a steady speed: the Earth pulls down and the air pushes up just as hard. Balanced forces keep it moving; no 'force of motion' is needed.",
    names: [["paper cone", 1.8, 3]],
  },
];
const FORCE_LOOKS = [
  [8.5, 0.6],
  [11, 1.3],
  [11, 1.3],
  [8.5, 1.8],
]; // camera distance and the height it looks at, for each thing
SIMS["force-diagrams"] = {
  title: "Force diagram builder",
  run(S) {
    const { T, scene } = S,
      groups = FORCE_THINGS.map(() => new T.Group()),
      arrows = [0xffd24a, 0x6fe0ff, 0xff9a8a].map((c) => simArrow(S, c, 0.08)),
      tags = arrows.map(() => S.label("", [0, 0, 0], 0.6)),
      [book, bucket, kite, cone] = groups,
      names = FORCE_THINGS.map((t) => t.names.map(([word, x, y]) => S.label(word, [x, y, 0], 0.6))),
      hand = S.label("flyer's hand", [-2.8, 0.1, 0], 0.55),
      paper = new T.MeshStandardMaterial({ color: 0xf08a3c, side: T.DoubleSide, roughness: 0.7 });
    let thing = 0,
      looked = -1,
      heavy = 3,
      touch = false,
      far = true;
    book.add(
      c2Mesh(T, new T.BoxGeometry(4, 0.2, 2), 0x9a6b3f, [0, 1.5, 0], 0.8),
      ...[-1.8, 1.8].flatMap((x) =>
        [-0.8, 0.8].map((z) => c2Mesh(T, new T.BoxGeometry(0.16, 1.5, 0.16), 0x7a5230, [x, 0.75, z], 0.8)),
      ),
      c2Mesh(T, new T.BoxGeometry(1.5, 0.3, 1.1), 0x3f8fd8, [0, 1.75, 0], 0.6),
    );
    bucket.add(
      c2Mesh(T, new T.BoxGeometry(3.4, 0.2, 0.4), 0x7a5230, [0, 5.2, 0], 0.8),
      c2Mesh(T, new T.CylinderGeometry(0.035, 0.035, 2.2, 8), 0xe8dcc0, [0, 4.1, 0], 0.9),
      c2Mesh(T, new T.CylinderGeometry(0.6, 0.45, 0.95, 24), 0xa8b3c4, [0, 2.6, 0], 0.35),
    );
    kite.add(
      new T.Mesh(new T.PlaneGeometry(1.3, 1.3).rotateZ(Math.PI / 4), paper).translateX(1.2).translateY(3.8),
      simRod(T, new T.Vector3(1.2, 3.8, 0), new T.Vector3(-2.8, 0.5, 0), 0.02, simMat(T, 0xffffff, 0.9)),
      c2Mesh(T, new T.SphereGeometry(0.16, 12, 10), 0xd9a066, [-2.8, 0.5, 0], 0.7),
    );
    cone.add(new T.Mesh(new T.ConeGeometry(0.65, 1, 28, 1, true).rotateX(Math.PI), paper).translateY(3));
    scene.add(...groups);
    chemBench(S, 9, 4);
    S.ambient.intensity = 1.4;
    const floorTag = S.label("floor", [-3.2, 0.25, 1.8], 0.6);
    const show = () => {
      const t = FORCE_THINGS[thing],
        pull = 0.6 + heavy * 0.25,
        name = t.name.toLowerCase();
      if (looked !== thing) {
        // each thing is framed so that it sits high, above the text
        const [d, y] = FORCE_LOOKS[thing];
        c2Look(S, [0, y + 0.6, d], [0, y, 0], 5, 16);
        looked = thing;
      }
      groups.forEach((g, i) => (g.visible = i === thing));
      hand.visible = thing === 2;
      floorTag.visible = thing !== 3;
      names.forEach((list, i) => list.forEach((tag) => (tag.visible = i === thing)));
      arrows.forEach((a, i) => {
        const f = t.forces[i],
          on = !!f && (f[3] ? touch : far);
        a.g.visible = tags[i].visible = on;
        if (!on) return;
        a.set(...t.at, f[1] * pull, f[2] * pull, 0);
        tags[i].position.set(
          t.at[0] + f[1] * pull + Math.sign(f[1]) * 0.9,
          t.at[1] + f[2] * pull + Math.sign(f[2]) * 0.3,
          t.at[2],
        );
        tags[i].userData.set(f[0]);
      });
      S.say(
        touch && far
          ? t.both + (heavy > 3 ? " Heavier things are pulled, and pushed back, harder." : "")
          : touch
            ? t.touch + " What pulls it from far away, without touching?"
            : far
              ? `The Earth pulls the ${name} down from far away, without touching. It is not speeding up, so something else must act: what touches it?`
              : `Two questions about the ${name}: what touches it, and what pulls it from far away? Switch each on.`,
      );
    };
    S.slider("How heavy", [1, 5, 3, 1], "", (v) => ((heavy = v), show()));
    S.buttons(FORCE_THINGS.map((t, i) => [t.name, () => ((thing = i), show())]));
    S.toggle("What touches it?", false, (on) => ((touch = on), show()));
    S.toggle("What pulls from far?", true, (on) => ((far = on), show()));
  },
};

/* energy.e-mc2: a torch of about 1 watt shines out through a sealed jar. Energy that leaves takes mass with it:
   mass lost = energy / c², with c² = 8.98755 × 10¹⁶ (m/s)². 600 joules (10 minutes) is 6.7 trillionths of a gram. The
   dial is the sum drawn as a needle, enlarged by a named factor; nothing can weigh this. */
const JAR_ZOOMS = { 3: "a thousand", 6: "a million", 9: "a billion", 12: "a trillion" };
SIMS["jar-on-balance"] = {
  title: "The closed jar and the balance",
  run(S) {
    const { T, scene } = S,
      jar = chemGlass(T, 0.9, 2, 0xffffff, 0),
      bulb = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), new T.MeshBasicMaterial({ color: 0xfff2a0 })),
      rays = new T.Group(),
      rayMat = new T.MeshBasicMaterial({ color: 0xffe06a, transparent: true, opacity: 0.55 }),
      needle = new T.Group(),
      panel = mechText(S, [0, 0, 0], 0.0095, 2, true),
      FACE = [3.1, 1.6, 0];
    let minutes = 10,
      zeros = 12,
      on = true,
      sum = false;
    jar.liquid.visible = false;
    jar.group.position.set(-1.2, 0.72, 0);
    bulb.position.set(-1.2, 2, 0);
    for (let i = 0; i < 10; i++) {
      const a = (i / 10) * 6.283,
        dir = new T.Vector3(Math.cos(a), Math.sin(a) * 0.8 + 0.15, Math.sin(a * 3) * 0.4).normalize();
      rays.add(
        simRod(
          T,
          bulb.position.clone().addScaledVector(dir, 0.3),
          bulb.position.clone().addScaledVector(dir, 2.3),
          0.03,
          rayMat,
        ),
      );
    }
    needle.add(c2Mesh(T, new T.BoxGeometry(0.07, 1.5, 0.04).translate(0, 0.75, 0), 0xe02020, [0, 0, 0], 0.5));
    needle.position.set(FACE[0], FACE[1], 0.08);
    for (let k = 0; k <= 10; k++) {
      const a = (k / 10) * (Math.PI / 2),
        tick = c2Mesh(
          T,
          new T.BoxGeometry(0.05, k % 5 ? 0.16 : 0.3, 0.02),
          0x16203a,
          [FACE[0] - Math.sin(a) * 1.65, FACE[1] + Math.cos(a) * 1.65, 0.05],
          0.5,
        );
      tick.rotation.z = a;
      scene.add(tick);
    }
    scene.add(
      c2Mesh(T, new T.BoxGeometry(3, 0.5, 2.2), 0x56627a, [-1.2, 0.25, 0], 0.5),
      c2Mesh(T, new T.CylinderGeometry(1.3, 1.3, 0.12, 32), 0xc9d2e3, [-1.2, 0.62, 0], 0.3),
      c2Mesh(T, new T.CylinderGeometry(0.93, 0.93, 0.14, 32), 0xd04a4a, [-1.2, 2.8, 0], 0.5),
      c2Mesh(T, new T.CylinderGeometry(0.2, 0.2, 1.05, 16), 0x3a4a6a, [-1.2, 1.3, 0], 0.5),
      c2Mesh(T, new T.CircleGeometry(2, 40), 0xf4efe0, [FACE[0] - 0.6, FACE[1] + 0.6, 0], 0.9),
      jar.group,
      bulb,
      rays,
      needle,
    );
    S.label("0", [FACE[0], FACE[1] + 2.05, 0.1], 0.6);
    S.label("lighter", [FACE[0] - 1.7, FACE[1] + 2.05, 0.1], 0.6);
    S.label("sealed jar", [-1.2, 3.3, 0], 0.65);
    S.label("torch ▸", [-3.6, 1.6, 0], 0.6);
    S.label("light rays", [-4, 2.9, 0], 0.6);
    S.label("kitchen scale", [-1.2, -0.45, 0], 0.65);
    S.label("enlarged dial", [FACE[0] - 0.6, 0, 0], 0.65);
    S.label("◂ needle", [5.3, 2.5, 0.1], 0.65);
    S.ambient.intensity = 1.4;
    c2Look(S, [0.7, 0.9, 12], [0.7, 0.3, 0], 5, 16);
    const show = () => {
      const joules = on ? minutes * 60 : 0,
        grams = (joules / 8.98755e16) * 1000,
        trillionths = grams * 1e12,
        steps = grams * 10 ** zeros, // one mark on the dial is 1 gram shrunk by the enlargement
        words = trillionths < 1 ? "less than 1 trillionth" : `about ${Math.round(trillionths)} trillionths`,
        zoom = (JAR_ZOOMS[zeros] || `1 and ${zeros} zeros`) + " times";
      rays.visible = on;
      bulb.material.color.setHex(on ? 0xfff2a0 : 0x555b66);
      needle.rotation.z = simClamp(steps / 10) * (Math.PI / 2);
      panel.set(sum ? [`${joules} J ÷ c² (9 and 16 zeros)`, `= ${words} of a gram`] : []);
      S.say(
        !on
          ? "Torch off. No energy leaves the jar, so its mass stays the same."
          : minutes === 0
            ? "A torch shines inside a sealed jar on a kitchen scale. Slide the minutes on."
            : `${minutes} minutes of this 1 watt torch's light carry energy, and ${words} of a gram of mass, out of the jar. ` +
              (steps < 0.3
                ? "The scale shows no change: slide the zeros up to enlarge the dial."
                : steps > 10
                  ? "The needle runs off the dial."
                  : `The dial is enlarged ${zoom}${zeros === 12 ? " (a lakh crore)" : ""}: the needle is a sum, not a weighing.`) +
              (sum ? " Energy that leaves takes its own mass along." : ""),
      );
    };
    S.slider("Minutes", [0, 60, 10, 1], " min", (v) => ((minutes = v), show()));
    S.slider("Zoom zeros", [0, 12, 12, 1], "", (v) => ((zeros = v), show()));
    S.toggle("Torch on", true, (v) => ((on = v), show()));
    S.toggle("Show the sum", false, (v) => ((sum = v), show()));
  },
};

/* gravity.spacetime: the stretched sheet model, and what it gets wrong. The marble's path is worked out from the slope
   of the sheet under it, as on a real bedsheet (which is the model's first fault: it borrows the Earth's pull). */
SIMS["sheet-and-marbles"] = {
  title: "Stretched sheet and marbles",
  run(S) {
    const { T, scene } = S,
      geo = new T.PlaneGeometry(12, 12, 36, 36).rotateX(-Math.PI / 2),
      ball = c2Mesh(T, new T.SphereGeometry(1, 28, 18), 0xffa03c, [0, 0, 0], 0.5),
      marble = c2Mesh(T, new T.SphereGeometry(0.2, 16, 12), 0xffffff, [0, 0, 0], 0.3),
      trail = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), new T.MeshBasicMaterial({ color: 0xffe08a }), 160),
      panel = mechText(S, [0, 0, 0], 0.0115, 3, true),
      ballTag = S.label("heavy ball", [0, 0, 0], 0.85),
      marbleTag = S.label("marble", [0, 0, 0], 0.85),
      pathTag = S.label("marble's path", [0, 0, 0], 0.85),
      m4 = new T.Matrix4(),
      path = [];
    let mass = 5,
      speed = 2.6,
      faults = false,
      clock = 0,
      end = "";
    trail.frustumCulled = false;
    scene.add(
      new T.Mesh(geo, new T.MeshStandardMaterial({ color: 0x2f55b8, side: T.DoubleSide, roughness: 0.8 })),
      new T.Mesh(geo, new T.MeshBasicMaterial({ color: 0x9fc0ff, wireframe: true, transparent: true, opacity: 0.35 })),
      ball,
      marble,
      trail,
    );
    S.label("stretched sheet", [3.4, 0.3, -5.6], 1.1);
    S.ambient.intensity = 1.3;
    c2Look(S, [0, 6.5, 12.6], [0, -0.6, 2.4], 6, 22);
    const dip = (r2) => (-0.22 * mass) / Math.sqrt(r2 + 0.8);
    const show = () => {
      const pos = geo.attributes.position,
        R = 0.45 + mass * 0.03;
      for (let i = 0; i < pos.count; i++) pos.setY(i, dip(pos.getX(i) ** 2 + pos.getZ(i) ** 2));
      pos.needsUpdate = true;
      geo.computeVertexNormals();
      ball.visible = mass > 0;
      ball.scale.setScalar(R);
      ball.position.y = dip(0) + R * 0.8;
      path.length = 0;
      end = "circles on";
      let x = -5.7,
        z = 2.2,
        vx = speed,
        vz = 0;
      for (let i = 0; i < 1600; i++) {
        const r2 = x * x + z * z,
          k = (-9 * 0.22 * mass) / (r2 + 0.8) ** 1.5; // the slope of the sheet, times the Earth's pull
        vx += k * x * 0.01;
        vz += k * z * 0.01;
        x += vx * 0.01;
        z += vz * 0.01;
        if (mass > 0 && r2 < (R + 0.2) ** 2) end = "falls in to the ball";
        else if (Math.abs(x) > 5.9 || Math.abs(z) > 5.9) end = "rolls off the sheet";
        if (end !== "circles on") break;
        if (i % 10 === 0) path.push([x, dip(x * x + z * z) + 0.2, z]);
      }
      trail.count = path.length;
      path.forEach((p, i) => trail.setMatrixAt(i, m4.setPosition(...p)));
      trail.instanceMatrix.needsUpdate = true;
      marble.position.set(...path[0]);
      ballTag.visible = mass > 0;
      ballTag.position.set(0, dip(0) + R * 1.8 + 0.5, 0);
      pathTag.position.set(...path[0]).z += 1.2;
      marbleTag.position.set(...path[0]).y += 0.6;
      panel.set(faults ? ["1 Earth's pull does the rolling", "2 Time is left out", "3 Space has no outside"] : []);
      S.say(
        faults
          ? "A model that misleads in three ways (listed above): it uses gravity to explain gravity, it leaves out bent time, and real space has no outside to bend into."
          : mass === 0
            ? "No heavy ball: the sheet is flat and the marble rolls straight across."
            : `A marble passes a heavy ball on a stretched sheet and ${end}. The ball does not pull it: the marble follows the sheet's shape, which the ball made.`,
      );
    };
    S.slider("Ball's mass", [0, 10, 5, 0.5], "", (v) => ((mass = v), show()));
    S.slider("Marble's speed", [1, 5, 2.6, 0.1], "", (v) => ((speed = v), show()));
    S.toggle("Show the three faults", false, (on) => ((faults = on), show()));
    S.frame((dt) => {
      if (S.calm || !path.length) return;
      clock += dt;
      marble.position.set(...path[Math.floor(clock * 22) % path.length]);
      marbleTag.position.copy(marble.position).y += 0.6;
    });
  },
};

/* energy.energy-in-living-things: two moong seedlings, one in a dark cupboard and one by a window. Both grow on the
   food stored in the seed; only the one in light can make more. Heights and days are a model, not measurements. */
SIMS["moong-in-dark"] = {
  title: "Dark cupboard moong",
  run(S) {
    const { T, scene } = S,
      pale = simMat(T, 0xf2e6a8, 0.7),
      green = simMat(T, 0x4caf50, 0.7),
      leaf = new T.SphereGeometry(1, 16, 10),
      plants = [-2.2, 2.2].map((x, i) => {
        const seed = c2Mesh(T, new T.SphereGeometry(0.34, 16, 12), 0xb9c46a, [x, 0.62, 0.25], 0.7),
          shoot = new T.Mesh(new T.BufferGeometry(), i ? green : pale),
          leaves = [-1, 1].map((side) => {
            const m = new T.Mesh(leaf, i ? green : pale);
            m.userData.side = side;
            return m;
          }),
          store = S.label("", [x, -0.25, 0.9], 0.65),
          tags = [
            S.label("seed", [x - 1, 1.05, 0.3], 0.6),
            S.label("shoot", [0, 0, 0.3], 0.6),
            S.label("leaves", [0, 0, 0.3], 0.6),
          ];
        S.label("bowl", [x + (i ? 1.7 : -1.7), 0.25, 0.3], 0.6);
        scene.add(
          seed,
          shoot,
          ...leaves,
          c2Mesh(T, new T.CylinderGeometry(0.95, 0.6, 0.6, 28), 0xa8b3c4, [x, 0.3, 0], 0.3),
          c2Mesh(T, new T.CylinderGeometry(0.88, 0.88, 0.05, 28), 0xf4f1e6, [x, 0.6, 0], 0.9),
        );
        return { x, seed, shoot, leaves, store, tags };
      });
    let days = 5;
    // the cupboard round the left bowl (open at the front), and the window behind the right one
    scene.add(
      new T.Mesh(
        new T.BoxGeometry(3.6, 6, 2.6),
        new T.MeshStandardMaterial({ color: 0x1a1410, side: T.BackSide, roughness: 1 }),
      )
        .translateX(-2.2)
        .translateY(3),
      c2Mesh(T, new T.PlaneGeometry(2.6, 3.2), 0xfff1b0, [2.2, 3.2, -1.3], 1),
      c2Mesh(T, new T.BoxGeometry(2.8, 0.12, 0.12), 0x7a5230, [2.2, 3.2, -1.25], 0.8),
      c2Mesh(T, new T.BoxGeometry(0.12, 3.4, 0.12), 0x7a5230, [2.2, 3.2, -1.25], 0.8),
    );
    scene.children[scene.children.length - 3].material = new T.MeshBasicMaterial({ color: 0xfff1b0 });
    chemBench(S, 10, 4);
    S.label("Dark cupboard", [-2.2, 6.4, 0], 0.7);
    S.label("By the window", [2.2, 6.4, 0], 0.7);
    S.label("window", [4.4, 3.2, 0], 0.6);
    S.ambient.intensity = 1.5;
    c2Look(S, [0, 2, 13.6], [0, 1.4, 0], 6, 18);
    const show = () => {
      const grown = 1 - Math.exp(-days / 3.5),
        store = Math.max(0, 1 - days / 9),
        droop = simClamp((days - 9) / 3);
      plants.forEach(({ x, seed, shoot, leaves, store: tag, tags: [, shootTag, leafTag] }, i) => {
        const h = (i ? 1.9 : 4.4) * grown,
          lean = i ? 0.1 : 0.25 + droop * 1.5,
          tip = new T.Vector3(x + lean, 0.62 + h - (i ? 0 : droop * h * 0.45), 0),
          size = i ? 0.5 * simClamp((days - 2.5) / 4) : 0.14 * simClamp((days - 2) / 3);
        shoot.geometry.dispose();
        shoot.visible = days > 0.4;
        shoot.geometry = new T.TubeGeometry(
          new T.CatmullRomCurve3([
            new T.Vector3(x, 0.62, 0.25),
            new T.Vector3(x - 0.05, 0.62 + h * 0.5, 0.1),
            new T.Vector3(x + lean * 0.4, 0.62 + h * 0.92, 0),
            tip,
          ]),
          24,
          i ? 0.075 : 0.05,
          8,
        );
        seed.scale.setScalar(0.35 + 0.65 * store);
        leaves.forEach((m) => {
          m.visible = size > 0.01;
          m.scale.set(size, size * 0.12, size * 0.55);
          m.position.set(tip.x + m.userData.side * size * 0.9, tip.y, 0);
          m.rotation.z = m.userData.side * (i ? 0.25 : -1.1);
        });
        shootTag.visible = h > 0.8;
        shootTag.position.set(x + 0.85, 0.62 + h * 0.5, 0.3);
        leafTag.visible = leaves[0].visible;
        leafTag.position.set(tip.x + 0.2, tip.y + 0.6, 0.3);
        tag.userData.set(`store: ${store > 0.8 ? "full" : store > 0.35 ? "half" : store > 0.05 ? "low" : "used up"}`);
      });
      S.say(
        days < 0.5
          ? "Two soaked moong seeds, each with a store of food that their mother plant made from sunlight."
          : days < 9
            ? `Day ${days}. Both live on the seed's stored food. Dark: a long, thin, pale shoot reaching for light. Window: short and green, making new sugar. A model: grow your own.`
            : `Day ${days}. The stores are used up. The window seedling feeds themself from light; the dark seedling can make no food and droops.`,
      );
    };
    S.slider("Days", [0, 12, 5, 0.5], "", (v) => ((days = v), show()));
  },
};

/* materials.magnetic-materials: two magnets carried round above a plate that is free to turn. Moving magnets make
   swirls of current (eddy currents) in metal; the swirls drag the plate after the magnets. How strongly each plate
   follows is a model value: copper more than aluminium, plastic not at all, a slotted plate much less. */
const PLATE_KINDS = [
  ["Aluminium", 0.5, 0xc9d2e3],
  ["Copper", 0.65, 0xd98a4a],
  ["Plastic", 0, 0x5fbf7a],
];
SIMS["plate-follows-magnet"] = {
  title: "The plate that follows a magnet",
  run(S) {
    const { T, scene } = S,
      plate = new T.Group(),
      disc = c2Mesh(T, new T.CylinderGeometry(2.4, 2.4, 0.12, 48), 0xc9d2e3, [0, 0, 0], 0.35),
      slotBars = new T.Group(),
      wheel = new T.Group(),
      swirls = new T.Group(),
      swirlMat = new T.MeshBasicMaterial({ color: 0x6fe0ff, transparent: true }),
      drag = simArrow(S, 0xffd24a, 0.08),
      slow = simArrow(S, 0xff8a8a, 0.08),
      dragTag = S.label("drags plate", [-3.4, 0.7, -1.2], 0.65),
      slowTag = S.label("slows magnet", [3.4, 0.7, -1.2], 0.65),
      swirlTag = S.label("swirls", [3.3, 0.15, 1.1], 0.65),
      spotTag = S.label("red spot", [0, 0, 0], 0.6),
      slotTag = S.label("slot", [0, 0, 0], 0.6),
      magnetTag = S.label("magnet", [0, 0, 0], 0.65),
      eye = new T.Vector3();
    let speed = 3,
      kind = 0,
      slots = false,
      turned = 0, // how far the magnets have gone round
      plateSpeed = 0;
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * 6.283,
        bar = c2Mesh(T, new T.BoxGeometry(1.5, 0.02, 0.07), 0x10131f, [Math.cos(a) * 1.5, 0.065, Math.sin(a) * 1.5], 1);
      bar.rotation.y = -a;
      slotBars.add(bar);
    }
    plate.add(disc, slotBars, c2Mesh(T, new T.BoxGeometry(0.5, 0.02, 0.5), 0xe02020, [1.9, 0.07, 0], 0.6));
    [-1, 1].forEach((side) => {
      wheel.add(
        c2Mesh(T, new T.BoxGeometry(0.5, 0.35, 0.5), 0xe02020, [side * 1.5, 0.95, 0], 0.5),
        c2Mesh(T, new T.BoxGeometry(0.5, 0.35, 0.5), 0x3f6fe0, [side * 1.5, 0.6, 0], 0.5),
      );
      [-0.42, 0.42].forEach((z) => {
        const ring = new T.Mesh(new T.TorusGeometry(0.3, 0.035, 8, 28).rotateX(Math.PI / 2), swirlMat);
        ring.position.set(side * 1.5, 0.09, z);
        swirls.add(ring);
      });
    });
    wheel.add(
      c2Mesh(T, new T.BoxGeometry(3.4, 0.1, 0.18), 0x8892a6, [0, 1.18, 0], 0.5),
      c2Mesh(T, new T.CylinderGeometry(0.06, 0.06, 1.3, 10), 0x8892a6, [0, 1.8, 0], 0.5),
      swirls,
    );
    scene.add(plate, wheel, c2Mesh(T, new T.CylinderGeometry(0.08, 0.3, 0.8, 12), 0x56627a, [0, -0.45, 0], 0.5));
    dragTag.material.color.setHex(0xffd24a); // each name in the colour of its arrow or rings
    slowTag.material.color.setHex(0xff8a8a);
    swirlTag.material.color.setHex(0x6fe0ff);
    S.label("plate", [-3.2, 0.2, 1.4], 0.65);
    S.label("stand", [0, -1.2, 0.4], 0.65);
    S.ambient.intensity = 1.4;
    c2Look(S, [0, 4.8, 9.4], [0, 0.4, 1.8], 4, 15);
    const follow = () => PLATE_KINDS[kind][1] * (slots ? 0.25 : 1);
    const place = () => {
      const c = Math.cos(turned),
        s = Math.sin(turned),
        force = (speed / 6) * follow() * 3.2;
      wheel.rotation.y = turned;
      plate.updateMatrixWorld();
      spotTag.position.copy(plate.localToWorld(eye.set(1.9, 0.5, 0)));
      slotTag.position.copy(plate.localToWorld(eye.set(0, 0.5, 1.5)));
      magnetTag.position.set(1.5 * c, 2.3, -1.5 * s);
      drag.set(1.5 * c, 0.3, -1.5 * s, -s * force, 0, -c * force);
      slow.set(-1.5 * c, 1.5, 1.5 * s, -s * force, 0, -c * force);
      dragTag.visible = slowTag.visible = force > 0.05;
      slotTag.visible = slots;
    };
    const show = () => {
      const [name, , color] = PLATE_KINDS[kind],
        metal = name !== "Plastic";
      disc.material.color.setHex(color);
      slotBars.visible = slots;
      swirls.visible = swirlTag.visible = metal && speed > 0;
      swirls.children.forEach((r) => r.scale.setScalar(slots ? 0.5 : 1));
      swirlMat.opacity = simClamp(0.25 + (speed / 6) * follow() * 1.6);
      if (S.calm) plateSpeed = 0;
      place();
      S.say(
        speed === 0
          ? `The magnets are still, so nothing happens: a magnet does not attract ${name.toLowerCase()}.`
          : !metal
            ? "Plastic carries no electric current, so no swirls form and the plate is not pushed at all."
            : `Moving magnets make swirls of current (blue rings) in the ${name.toLowerCase()}; they drag the plate along and slow the magnets. ` +
              (slots
                ? "Slots cut the swirls short: a weaker push."
                : name === "Copper"
                  ? "Copper carries current better: a stronger push."
                  : "Faster magnets, stronger swirls.") +
              " The rings are a model.",
      );
    };
    S.slider("Magnet speed", [0, 6, 3, 0.5], "", (v) => ((speed = v), show()));
    S.buttons(PLATE_KINDS.map(([name], i) => [name, () => ((kind = i), show())]));
    S.toggle("Cut slots in the plate", false, (on) => ((slots = on), show()));
    S.frame((dt) => {
      if (S.calm) return;
      turned += speed * 0.5 * dt;
      plateSpeed += (speed * 0.5 * follow() - plateSpeed) * Math.min(1, dt * 1.5);
      plate.rotation.y += plateSpeed * dt;
      place();
    });
  },
};
