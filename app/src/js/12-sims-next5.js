/* 3D scenes, group "next5": chemical bonds (build a molecule, splitting water, give-share-pool, salt and electricity,
   the water dome, ice) and simple machines (wedge, screw, well winch, bicycle gears, the arm as a lever, scissors, the
   Earth and Moon see-saw). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces
   (12-sims-00-shared.js), the name tags and view lift of 12-sims-life4.js, ELEMENTS (12-sims-atoms.js), the gear shapes
   (12-sims-mechanics.js) and lifeButtons (12-sims-life.js). */

// a ball with a colour at a place in the scene
const nxBall = (T, scene, color, r, [x, y, z], extra) => {
  const m = simShape(T, new T.SphereGeometry(r, 24, 16), color, [x, y, z], extra);
  scene.add(m);
  return m;
};
// a stick that can be laid again between two points: gives set(a, b)
const nxStick = (T, scene, color, r) => {
  const rod = new T.Mesh(new T.CylinderGeometry(r, r, 1, 10), simMat(T, color, 0.5));
  scene.add(rod);
  return (a, b) => {
    rod.visible = !!b;
    if (b) simLay(T, rod, a, b);
  };
};
// the view of most scenes here: from the front, a little above, the picture lifted into the top of the frame
const nxView = (S, [x, y, z], target, near = 5, far = 22) => {
  S.camera.position.set(x, y, z);
  S.orbit.target.set(...target);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};

/* chemistry.bonds: every atom has a number of hands, and the molecule is finished when all of them hold on */
const NX_TETRA = [
  [1, 1, 1],
  [1, -1, -1],
  [-1, 1, -1],
  [-1, -1, 1],
].map((v) => v.map((c) => c / Math.sqrt(3)));
const NX_STRAIGHT = [
  [1, 0.3, 0],
  [1, -0.3, 0],
  [-1, 0.3, 0],
  [-1, -0.3, 0],
].map(([x, y, z]) => [x / Math.hypot(x, y), y / Math.hypot(x, y), z]);
const NX_SIZE = { H: 0.36, C: 0.58, N: 0.54, O: 0.52 };
// the starting atom, the atom added to it, how many hands each added atom uses, where the hands point, and the name for each
// number of atoms joined
const NX_BUILD = [
  {
    button: "Carbon",
    centre: "C",
    partner: "H",
    order: 1,
    dirs: NX_TETRA,
    names: ["Carbon alone", "Not finished", "Not finished", "Not finished", "Methane CH₄"],
  },
  {
    button: "Nitrogen",
    centre: "N",
    partner: "H",
    order: 1,
    dirs: NX_TETRA.slice(0, 3),
    names: ["Nitrogen alone", "Not finished", "Not finished", "Ammonia NH₃"],
  },
  {
    button: "Oxygen",
    centre: "O",
    partner: "H",
    order: 1,
    dirs: NX_TETRA.slice(0, 2),
    names: ["Oxygen alone", "Not finished", "Water H₂O"],
  },
  {
    button: "O₂ gas",
    centre: "O",
    partner: "O",
    order: 2,
    dirs: NX_STRAIGHT.slice(0, 2),
    names: ["Oxygen atom", "Oxygen gas O₂"],
    shift: -1.2,
  },
  {
    button: "CO₂ gas",
    centre: "C",
    partner: "O",
    order: 2,
    dirs: NX_STRAIGHT,
    names: ["Carbon alone", "Not finished", "Carbon dioxide CO₂"],
  },
];
SIMS["build-a-molecule"] = {
  title: "Build a molecule: every hand holds on",
  run(S) {
    const { T, scene } = S,
      el = (s) => atomEl(s).color,
      group = new T.Group(),
      centreBall = nxBall(T, group, 0, 1, [0, 0, 0]),
      partners = Array.from({ length: 5 }, () => nxBall(T, group, 0, 1, [0, 0, 0])),
      joins = Array.from({ length: 5 }, () => [nxStick(T, group, 0xdfe5f2, 0.08), nxStick(T, group, 0xdfe5f2, 0.08)]),
      stubs = Array.from({ length: 4 }, () => [
        nxStick(T, group, 0xffd84a, 0.07),
        nxBall(T, group, 0xffd84a, 0.15, [0, 0, 0]),
      ]),
      title = life4Name(S, "", [0, 2.7, 0], 0.9),
      centreTag = life4Name(S, "", [0, 0, 0.8]),
      partnerTag = life4Name(S, "", [0, 0, 0.8]),
      handTag = life4Name(S, "Open hand", [0, 0, 0]),
      lostTag = life4Name(S, "No free hand", [3.2, -1.6, 0]);
    let mode = NX_BUILD[0],
      count = 2;
    scene.add(group);
    nxView(S, [0, 2, 7], [0, 1.2, 0], 4);
    const draw = () => {
      const { centre, partner, order, dirs, names } = mode,
        cap = Math.floor(dirs.length / order),
        joined = Math.min(count, cap),
        rc = NX_SIZE[centre],
        rp = NX_SIZE[partner],
        far = rc + rp + 0.55 + (order - 1) * 0.15,
        at = (i) => {
          const a = dirs[i * order],
            b = dirs[i * order + order - 1],
            d = new T.Vector3(a[0] + b[0], a[1] + b[1], a[2] + b[2]).normalize();
          return d;
        };
      group.position.x = mode.shift || 0;
      centreBall.material.color.setHex(el(centre));
      centreBall.scale.setScalar(rc);
      partners.forEach((ball, i) => {
        ball.visible = i < joined || (i === cap && count > cap);
        ball.material.color.setHex(el(partner));
        ball.scale.setScalar(rp);
        if (i < cap) ball.position.copy(at(i)).multiplyScalar(far);
        else ball.position.set(2.6, -0.6, 0);
        joins[i].forEach((stick, n) => {
          const off = order === 2 ? (n ? -0.12 : 0.12) : 0;
          stick(
            new T.Vector3(0, off, 0),
            i < joined && n < order ? ball.position.clone().add(new T.Vector3(0, off, 0)) : null,
          );
        });
      });
      // the hands nobody holds
      let firstOpen = null;
      stubs.forEach(([stick, tip], i) => {
        const open = i < dirs.length && i >= joined * order,
          d = open && new T.Vector3(...dirs[i]);
        tip.visible = open;
        if (!open) return stick(new T.Vector3(), null);
        stick(d.clone().multiplyScalar(rc), d.clone().multiplyScalar(rc + 0.95));
        tip.position.copy(d).multiplyScalar(rc + 0.95);
        firstOpen ||= tip.position.clone().addScaledVector(d, 0.7);
      });
      handTag.visible = !!firstOpen;
      if (firstOpen) handTag.position.copy(firstOpen).add(new T.Vector3(group.position.x, 0.2, 0.3));
      lostTag.visible = count > cap;
      lostTag.position.set(2.6 + group.position.x, 0, 0.3);
      centreTag.userData.set(atomEl(centre).name);
      centreTag.position.set(group.position.x, 0, 0.9);
      partnerTag.visible = joined > 0;
      partnerTag.userData.set(atomEl(partner).name);
      if (joined > 0)
        partnerTag.position.copy(partners[0].position).add(new T.Vector3(group.position.x + 1.1, rp + 0.3, 0.3));
      title.userData.set(names[joined]);
      const open = dirs.length - joined * order;
      S.say(
        count > cap
          ? `${atomEl(centre).name} has only ${dirs.length} hand${dirs.length > 1 ? "s" : ""}. The extra atom has nowhere to join.`
          : open
            ? `${atomEl(centre).name} has ${dirs.length} hands. ${open} still open: add ${open === 1 ? "one more" : "more"}.`
            : `All ${dirs.length} hands hold on, so the molecule is finished. A model: atoms are not hard balls on sticks.`,
      );
    };
    lifeButtons(
      S,
      NX_BUILD.map((m) => [
        m.button,
        () => {
          mode = m;
          draw();
        },
      ]),
    );
    S.slider("Atoms added", [0, 5, 2, 1], "", (v) => ((count = v), draw()));
  },
};

// a glass of water with two pencil-lead wires: the glass, the water, and the two wires standing in it at x = -ex and ex
const nxGlass = (T, scene, wide, water, ex) => {
  const glass = new T.Mesh(
      new T.CylinderGeometry(wide, wide - 0.2, 3, 32, 1, true),
      new T.MeshStandardMaterial({
        color: 0xcfe8ff,
        transparent: true,
        opacity: 0.18,
        side: T.DoubleSide,
        roughness: 0.1,
      }),
    ),
    liquid = new T.Mesh(
      new T.CylinderGeometry(wide - 0.1, wide - 0.3, 2.4, 32),
      new T.MeshStandardMaterial({ color: water, transparent: true, opacity: 0.45, roughness: 0.2 }),
    ),
    lead = simMat(T, 0x3a3f4a, 0.5),
    copper = simMat(T, 0xd9a441, 0.4);
  glass.position.y = -0.4;
  liquid.position.y = -0.7;
  scene.add(glass, liquid);
  for (const x of [-ex, ex])
    scene.add(simRod(T, [x, -1.5, 0], [x, 1.8, 0], 0.12, lead), simRod(T, [x, 1.8, 0], [x, 2.5, 0], 0.05, copper));
  return liquid;
};
// a battery of four slots, the first `cells` of them gold; the minus end is on the left
const nxBattery = (T, scene, cx, y) => {
  const slots = Array.from({ length: 4 }, (_, i) => {
    const m = new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 0.46, 18), simMat(T, 0xe8b84a, 0.4, { transparent: true }));
    m.rotation.z = Math.PI / 2;
    m.position.set(cx - 0.75 + i * 0.5, y, 0);
    scene.add(m);
    return m;
  });
  return (cells) =>
    slots.forEach((m, i) => {
      m.material.color.setHex(i < cells ? 0xe8b84a : 0x555a66);
      m.material.opacity = i < cells ? 1 : 0.35;
    });
};

SIMS["split-water"] = {
  title: "Split water with a battery",
  run(S) {
    const { T, scene } = S,
      cellsOn = (nxGlass(T, scene, 2.3, 0x2f8fe0, 1), nxBattery(T, scene, 0, 2.5)),
      rnd = simRandom(7),
      seeds = Array.from({ length: 44 }, () => [rnd(), rnd(), rnd()]),
      bubbles = [0xe9f4ff, 0xff7a6a].map((color, n) => {
        const mesh = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), simMat(T, color, 0.3), n ? 22 : 44);
        scene.add(mesh);
        return mesh;
      }),
      dummy = new T.Object3D(),
      water = [
        [-0.3, -0.7],
        [0.4, -0.3],
        [0.1, -1.2],
        [-0.1, 0.1],
      ].map(([x, y], i) => {
        const g = new T.Group();
        g.add(
          nxBall(T, g, 0xff4338, 0.26, [0, 0, 0]),
          nxBall(T, g, 0xffffff, 0.15, [0.24, -0.2, 0]),
          nxBall(T, g, 0xffffff, 0.15, [-0.24, -0.2, 0]),
        );
        g.position.set(x, y, 0.3);
        g.rotation.z = i * 1.3;
        scene.add(g);
        return g;
      }),
      pair = (color, r, [x, y], gap) => {
        for (const d of [-1, 1]) nxBall(T, scene, color, r, [x + d * gap, y, 0.3]);
      };
    // the same gases, drawn large beside the glass: two hydrogen molecules for every oxygen molecule
    pair(0xffffff, 0.2, [-4, 0.2], 0.22);
    pair(0xffffff, 0.2, [-4, -0.9], 0.22);
    pair(0xff4338, 0.3, [4, -0.35], 0.3);
    life4Name(S, "Battery", [0, 3.15, 0]);
    life4Name(S, "Minus wire", [-2.6, 2.0, 0]);
    life4Name(S, "Plus wire", [2.6, 2.0, 0]);
    life4Name(S, "Water molecules", [0, -2.35, 0]);
    life4Name(S, "Hydrogen gas", [-4, 1.1, 0]);
    life4Name(S, "2 parts", [-4, -1.6, 0]);
    life4Name(S, "Oxygen gas", [4, 0.6, 0]);
    life4Name(S, "1 part", [4, -1.1, 0]);
    life4Name(S, "Ask a grown-up", [-4, -2.35, 0]);
    life4Name(S, "Small battery only", [4, -2.35, 0]);
    let cells = 3,
      salt = 1,
      rate = 0,
      time = 0;
    nxView(S, [0, 1.5, 11], [0, 0.8, 0], 6);
    const draw = () => {
      rate = simClamp((cells * 1.5 - 1.2) / 3.6) * (0.3 + (0.7 * salt) / 3);
      bubbles[0].count = Math.round(rate * 44);
      bubbles[1].count = Math.round(rate * 22);
      cellsOn(cells);
      S.say(
        rate === 0
          ? "Too weak: the battery cannot break water apart. Add cells. Never the wall socket."
          : `Hydrogen bubbles at the minus wire, twice as many as oxygen at the plus wire. ${salt < 0.5 ? "Add salt: plain water carries little current." : "Salt helps the current."}`,
      );
    };
    S.frame((dt) => {
      if (!S.calm) time += dt;
      bubbles.forEach((mesh, n) => {
        for (let i = 0; i < mesh.count; i++) {
          const [a, b, c] = seeds[i],
            up = (time * (0.2 + 0.5 * rate) * (0.7 + c * 0.6) + a) % 1;
          dummy.position.set((n ? 1 : -1) + (b - 0.5) * 0.5 + Math.sin(time * 3 + i) * 0.08, -1.5 + up * 1.95, 0.2);
          dummy.scale.setScalar(0.07 + 0.06 * c);
          dummy.updateMatrix();
          mesh.setMatrixAt(i, dummy.matrix);
        }
        mesh.instanceMatrix.needsUpdate = true;
      });
      water.forEach((g, i) => (g.rotation.z = i * 1.3 + (S.calm ? 0 : time * 0.6)));
    });
    S.slider("Battery cells", [0, 4, 3, 1], "", (v) => ((cells = v), draw()));
    S.slider("Salt spoons", [0, 3, 1, 0.5], "", (v) => ((salt = v), draw()));
  },
};

// where the k-th of n places round a ring sits (angle in degrees, 0 pointing right)
const nxRing = (cx, cy, r, deg) => [cx + r * Math.cos((deg * Math.PI) / 180), cy + r * Math.sin((deg * Math.PI) / 180)];
// the seven outer electrons of chlorine, with one place (the one facing `gap` degrees) left for the eighth or the shared one
const NX_SIX = [50, 102, 154, 206, 258, 310];

SIMS["give-share-pool"] = {
  title: "Give, share or pool: three ways to bond",
  run(S) {
    const { T, scene } = S,
      cores = Array.from({ length: 5 }, () => nxBall(T, scene, 0xffffff, 1, [0, 0, 0])),
      clouds = cores.map(() =>
        nxBall(T, scene, 0xffffff, 1, [0, 0, 0], { transparent: true, opacity: 0.2, depthWrite: false }),
      ),
      elec = Array.from({ length: 24 }, () => nxBall(T, scene, 0xffd84a, 0.13, [0, 0, 0.5], { emissive: 0x6a5400 })),
      title = life4Name(S, "", [0, 2.9, 0], 0.9),
      tagA = life4Name(S, "", [0, 0, 0.9]),
      tagB = life4Name(S, "", [0, 0, 0.9]),
      tagE = life4Name(S, "Electron", [0, 0, 0.9], 0.55),
      tagMid = life4Name(S, "", [0, -1.7, 0.9], 0.6);
    let mode = "give",
      k = 0.4,
      time = 0;
    nxView(S, [0, 2, 10], [0, 1, 0], 6);
    const atom = (i, color, core, cloud, x, y = 0) => {
        cores[i].visible = clouds[i].visible = true;
        cores[i].material.color.setHex(color);
        clouds[i].material.color.setHex(color);
        cores[i].scale.setScalar(core);
        clouds[i].scale.setScalar(cloud);
        cores[i].position.set(x, y, 0);
        clouds[i].position.set(x, y, 0);
      },
      show = (n, items) =>
        elec.forEach((e, i) => ((e.visible = i < n), items[i] && e.position.set(items[i][0], items[i][1], 0.55))),
      poses = {
        // sodium gives its one outer electron to chlorine
        give() {
          const e = simEase(k, 0.1, 0.9),
            na = -2.1 + 0.5 * e,
            cl = 2.1 - 0.5 * e,
            from = nxRing(na, 0, 1.2, 0),
            to = nxRing(cl, 0, 1.1, 180),
            sevens = [45, 90, 135, 225, 270, 315, 0].map((d) => nxRing(cl, 0, 1.1, d)),
            jump = [simMix(from[0], to[0], e), simMix(from[1], to[1], e) + 0.9 * Math.sin(Math.PI * e)];
          cores.forEach((c, i) => (c.visible = clouds[i].visible = false));
          atom(0, 0xab5cf2, 0.55, simMix(1.5, 0.85, e), na);
          atom(1, 0x2fd24a, 0.6, simMix(1.35, 1.5, e), cl);
          show(8, [jump, ...sevens]);
          tagA.userData.set(e > 0.95 ? "Sodium +" : "Sodium");
          tagB.userData.set(e > 0.95 ? "Chlorine −" : "Chlorine");
          tagA.position.set(na, 1.9, 0.9);
          tagB.position.set(cl, 1.9, 0.9);
          tagE.visible = e > 0.05 && e < 0.95;
          tagE.position.set(jump[0], jump[1] + 0.55, 0.9);
          tagMid.userData.set(e > 0.95 ? "Pull together" : "");
          tagMid.position.set((na + cl) / 2, -1.9, 0.9);
          title.userData.set(e > 0.95 ? "Salt (sodium chloride)" : e > 0.05 ? "One electron jumps" : "Two atoms");
          S.say(
            e > 0.95
              ? "Sodium is now plus, chlorine minus, and they pull together: salt. Real bonds are often a mix of ways."
              : "Sodium has 1 loose outer electron. Chlorine has room for one more. Slide to give it. Inner electrons not drawn.",
          );
        },
        // two chlorines each put one electron in the middle and hold it together
        share() {
          const e = simEase(k, 0, 1),
            a = -2.3 + 1.45 * e,
            b = -a,
            list = [
              ...NX_SIX.map((d) => nxRing(a, 0, 1.05, d)),
              ...NX_SIX.map((d) => nxRing(b, 0, 1.05, 180 - d)),
              [simMix(a + 1.05, 0, e), 0.3 * e],
              [simMix(b - 1.05, 0, e), -0.3 * e],
            ];
          cores.forEach((c, i) => (c.visible = clouds[i].visible = false));
          atom(0, 0x2fd24a, 0.6, 1.3, a);
          atom(1, 0x2fd24a, 0.6, 1.3, b);
          show(14, list);
          tagA.userData.set("Chlorine");
          tagB.userData.set("Chlorine");
          tagA.position.set(a - 0.6 * e, 1.9, 0.9);
          tagB.position.set(b + 0.6 * e, 1.9, 0.9);
          tagE.visible = false;
          tagMid.userData.set(e > 0.9 ? "Shared pair" : "");
          tagMid.position.set(0, -1.4, 0.9);
          title.userData.set(e > 0.9 ? "Chlorine gas Cl₂" : "Two chlorine atoms");
          S.say(
            e > 0.9
              ? "Each atom puts in one electron. The shared pair holds both atoms: a molecule. Real bonds are often a mix."
              : "Each chlorine has 7 outer electrons and wants one more. Slide to bring them together and share.",
          );
        },
        // a row of copper atoms let go of an electron each, and the electrons roam free between them
        pool() {
          const e = simEase(k, 0.1, 0.9),
            list = [];
          cores.forEach((c, i) => atom(i, 0xd98a4a, 0.55, simMix(0.95, 0.75, e), -3.2 + i * 1.6));
          for (let i = 0; i < 5; i++) {
            const home = nxRing(-3.2 + i * 1.6, 0, 0.85, 90),
              free = [
                -3.2 + i * 1.6 + 0.8 + 0.3 * Math.sin(time * 1.7 + i * 2.3),
                (i % 2 ? 1 : -1) * 0.95 + 0.2 * Math.cos(time * 1.3 + i),
              ];
            list.push([simMix(home[0], free[0], e), simMix(home[1], free[1], e)]);
          }
          show(5, list);
          tagA.userData.set(e > 0.9 ? "Copper +" : "Copper");
          tagA.position.set(-3.2, 1.5, 0.9);
          tagB.userData.set("");
          tagB.visible = false;
          tagE.visible = true;
          tagE.position.set(list[2][0], list[2][1] + 0.5, 0.9);
          tagMid.userData.set(e > 0.9 ? "Sea of electrons" : "");
          tagMid.position.set(0, -1.7, 0.9);
          title.userData.set(e > 0.9 ? "Metal: atoms in a sea" : "A row of copper atoms");
          S.say(
            e > 0.9
              ? "Every atom let go of an electron. They roam freely and hold the atoms together, so metal bends and carries electricity."
              : "Each copper atom holds one loose outer electron. Slide to let them go free.",
          );
        },
      },
      draw = () => {
        tagB.visible = true;
        tagE.visible = true;
        cores.forEach((c, i) => (c.visible = clouds[i].visible = false));
        poses[mode]();
      };
    lifeButtons(
      S,
      [
        ["Give", "give"],
        ["Share", "share"],
        ["Pool", "pool"],
      ].map(([label, id]) => [
        label,
        () => {
          mode = id;
          draw();
        },
      ]),
    );
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      if (mode === "pool") draw();
    });
    S.slider("Move electrons", [0, 1, 0.4, 0.02], "", (v) => ((k = v), draw()));
  },
};

// a wrap-round: x kept inside [-w, w]
const nxWrap = (x, w) => ((((x + w) % (2 * w)) + 2 * w) % (2 * w)) - w;

SIMS["salt-and-electricity"] = {
  title: "Salt and electricity: the lamp",
  run(S) {
    const { T, scene } = S,
      liquid = nxGlass(T, scene, 2.7, 0x2f8fe0, 1.8),
      cellsOn = nxBattery(T, scene, -0.9, 2.5),
      copper = simMat(T, 0xd9a441, 0.4),
      bulb = nxBall(T, scene, 0xfff2b0, 0.42, [0.9, 2.5, 0], { emissive: 0xffd84a, emissiveIntensity: 0 }),
      glow = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,230,120,1)"],
            [1, "rgba(255,230,120,0)"],
          ]),
          transparent: true,
          depthTest: false,
        }),
      ),
      ions = [0xab5cf2, 0x2fd24a].map((color, n) => {
        const mesh = new T.InstancedMesh(new T.SphereGeometry(n ? 0.25 : 0.17, 14, 10), simMat(T, color, 0.4), 28);
        scene.add(mesh);
        return mesh;
      }),
      dummy = new T.Object3D(),
      rnd = simRandom(11),
      loose = Array.from({ length: 28 }, () => [rnd() * 2 - 1, rnd(), rnd() * 6.28]),
      title = life4Name(S, "", [0, -2.35, 0], 0.8),
      tagNa = life4Name(S, "Sodium +", [0, 0, 0.9], 0.55),
      tagCl = life4Name(S, "Chlorine −", [0, 0, 0.9], 0.55);
    scene.add(
      simRod(T, [0.1, 2.5, 0], [0.48, 2.5, 0], 0.05, copper),
      simRod(T, [1.32, 2.5, 0], [1.8, 2.5, 0], 0.05, copper),
    );
    glow.position.set(0.9, 2.5, 0.2);
    glow.renderOrder = 9;
    scene.add(glow);
    life4Name(S, "Battery", [-0.9, 3.15, 0], 0.6);
    life4Name(S, "Lamp", [0.9, 3.15, 0], 0.6);
    let state = "water",
      cells = 2,
      time = 0,
      drift = 0,
      glowNow = 0;
    nxView(S, [0, 1.5, 11], [0, 0.8, 0], 6);
    const bright = () => (state === "dry" ? 0 : cells / 4),
      draw = () => {
        const dry = state === "dry",
          free = !dry;
        liquid.visible = free;
        liquid.material.color.setHex(state === "melted" ? 0xe8801e : 0x2f8fe0);
        cellsOn(cells);
        title.userData.set(
          dry ? "A dry salt crystal" : state === "melted" ? "Melted salt: lab only" : "Salt dissolved in water",
        );
        S.say(
          cells === 0
            ? "No battery, no push: the lamp stays off."
            : dry
              ? "In the crystal the ions are locked in place. They cannot move, so no current flows and the lamp stays off."
              : state === "melted"
                ? "Heat frees the ions too. Plus ions go to the minus wire, minus ions to the plus wire. Over 800 °C: lab only."
                : "Water frees the ions. Plus ions drift to the minus wire, minus ions to the plus wire. The lamp lights.",
        );
      },
      place = () => {
        const dry = state === "dry";
        ions.forEach((mesh, n) => {
          for (let i = 0; i < 28; i++) {
            const [a, b, c] = loose[i];
            if (dry) {
              // a crystal: 7 across, 4 high, plus and minus taking turns
              const col = i % 7,
                row = Math.floor(i / 7),
                same = (col + row) % 2 === n;
              dummy.position.set(-1.4 + col * 0.47 + (same ? 0 : 99), -1.7 + row * 0.47, 0.1);
              dummy.position.x += S.calm ? 0 : Math.sin(time * 9 + i) * 0.015;
            } else {
              const go = (n ? 1 : -1) * drift * bright(),
                shake = state === "melted" ? 0.28 : 0.15;
              dummy.position.set(
                nxWrap(a * 2.2 + go, 2.2) + (S.calm ? 0 : Math.sin(time * 2.1 + c) * shake),
                -1.7 + b * 2 + (S.calm ? 0 : Math.cos(time * 1.7 + c * 2) * shake),
                0.1,
              );
            }
            dummy.updateMatrix();
            mesh.setMatrixAt(i, dummy.matrix);
          }
          mesh.instanceMatrix.needsUpdate = true;
        });
      };
    S.frame((dt) => {
      if (!S.calm) {
        time += dt;
        drift += dt * 0.9;
      }
      glowNow += (bright() - glowNow) * Math.min(1, dt * 6);
      bulb.material.emissiveIntensity = glowNow * 2.5;
      glow.material.opacity = glowNow;
      glow.scale.setScalar(0.4 + glowNow * 2.4);
      place();
      // the two names follow the first plus and the first minus ion
      const dry = state === "dry",
        p = new T.Matrix4(),
        v = new T.Vector3();
      ions[0].getMatrixAt(dry ? 26 : 0, p);
      tagNa.position.copy(v.setFromMatrixPosition(p)).add(new T.Vector3(dry ? 0.3 : 0, dry ? 0.65 : 0.5, 0.9));
      ions[1].getMatrixAt(dry ? 21 : 0, p);
      tagCl.position.copy(v.setFromMatrixPosition(p)).add(new T.Vector3(dry ? -0.3 : 0, dry ? 0.65 : -0.5, 0.9));
    });
    lifeButtons(
      S,
      [
        ["Dry salt", "dry"],
        ["In water", "water"],
        ["Melted", "melted"],
      ].map(([label, id]) => [
        label,
        () => {
          state = id;
          draw();
        },
      ]),
    );
    S.slider("Battery cells", [0, 4, 2, 1], "", (v) => ((cells = v), draw()));
  },
};

// a cap of a ball: base radius a, height h (the shape a drop takes on a coin)
const nxCap = (T, a, h) => {
  const R = (a * a + h * h) / (2 * h),
    g = new T.SphereGeometry(
      R,
      40,
      20,
      0,
      Math.PI * 2,
      0,
      Math.asin(Math.min(1, a / R)) + (h > a ? Math.PI - 2 * Math.asin(a / R) : 0),
    );
  g.translate(0, h - R, 0);
  return g;
};
// one water molecule: an oxygen with two hydrogens, drawn at a place and turned by `turn`
const nxWater = (T, group, [x, y, z], turn, scale = 1) => {
  const g = new T.Group();
  g.add(
    nxBall(T, g, 0xff4338, 0.32, [0, 0, 0]),
    nxBall(T, g, 0xffffff, 0.2, [0.4, -0.31, 0]),
    nxBall(T, g, 0xffffff, 0.2, [-0.4, -0.31, 0]),
  );
  g.position.set(x, y, z);
  g.rotation.z = turn;
  g.scale.setScalar(scale);
  group.add(g);
  return g;
};

SIMS["water-dome"] = {
  title: "Why water sticks to itself",
  run(S) {
    const { T, scene } = S,
      coin = new T.Mesh(new T.CylinderGeometry(2.3, 2.3, 0.16, 40), simMat(T, 0xc9a24a, 0.35, { metalness: 0.5 })),
      dome = new T.Mesh(
        nxCap(T, 2, 1),
        new T.MeshStandardMaterial({
          color: 0x4aa8ff,
          transparent: true,
          opacity: 0.6,
          roughness: 0.1,
          side: T.DoubleSide,
        }),
      ),
      zoom = new T.Group(),
      rnd = simRandom(5),
      cols = 4,
      rows = 3,
      links = [],
      soaps = [],
      // water molecules of the zoom view, in rows: the top row is the surface of the dome
      grid = Array.from({ length: cols * rows }, (_, i) => [
        -2.25 + (i % cols) * 1.5,
        1.3 - Math.floor(i / cols) * 1.3,
      ]),
      tagDome = life4Name(S, "Water dome", [-1.6, 0, 0.9], 0.6),
      tagSoap = life4Name(S, "Soap", [-3.7, -0.3, 0.9], 0.6);
    life4Name(S, "Coin", [-1.6, -1.55, 0.9], 0.6);
    coin.position.set(-1.6, -1.1, 0);
    dome.position.set(-1.6, -1.02, 0);
    zoom.position.set(0, -40, 0);
    scene.add(coin, dome, zoom);
    grid.forEach(([x, y]) => nxWater(T, zoom, [x, y, 0], rnd() * 6.28));
    // the pulls between neighbours: a thin rod from each molecule to the next along the row and down the column
    grid.forEach(([x, y], i) => {
      for (const [dx, dy] of [
        [1.5, 0],
        [0, -1.3],
      ]) {
        if ((i % cols === cols - 1 && dx) || (i >= cols * (rows - 1) && dy)) continue;
        const set = nxStick(T, zoom, 0xffe98a, 0.045),
          a = new T.Vector3(x + dx * 0.36, y + dy * 0.36, 0),
          b = new T.Vector3(x + dx * 0.64, y + dy * 0.64, 0);
        links.push({ top: !dy && i < cols, show: (on) => set(a, on ? b : null) });
        set(a, b);
      }
    });
    // soap: a long tail and a round head, standing in the top row
    for (let i = 0; i < cols; i++) {
      const g = new T.Group();
      g.add(
        nxBall(T, g, 0xff9d2e, 0.2, [0, 0.3, 0]),
        simRod(T, [0, 0.1, 0], [0, -0.5, 0], 0.07, simMat(T, 0xff9d2e, 0.5)),
      );
      g.position.set(-2.25 + i * 1.5, 2.55, 0);
      g.visible = false;
      zoom.add(g);
      soaps.push(g);
    }
    const eye = new T.PerspectiveCamera(40, 1, 0.1, 100);
    eye.position.set(0, -39.4, 9.5);
    eye.lookAt(0, -39.4, 0);
    S.inset(eye, "Zoom in: water", [0.6, 0.42, 0.36]);
    let drops = 26,
      soap = false;
    nxView(S, [0, 1.8, 9.5], [0, 0.2, 0], 6);
    const draw = () => {
      const full = soap ? 14 : 40,
        h = (soap ? 0.12 : 0.2) + (soap ? 0.03 : 0.043) * Math.min(drops, full),
        spill = drops > full;
      simReshape(dome, nxCap(T, 2 + 0.07 * Math.max(0, drops - full), h));
      tagDome.position.y = -1.02 + h + 0.5;
      tagSoap.visible = soap;
      links.forEach((l) => l.top && l.show(!soap));
      soaps.forEach((g) => (g.visible = soap));
      S.say(
        soap
          ? "Soap weakens the pull between the molecules at the top. The dome sags flat. Each pull lasts only a tiny moment."
          : spill
            ? "Too much: the dome spills over the edge."
            : "Water molecules pull on each other, so the drops hold a dome. Each pull lasts only a tiny moment. Add drops.",
      );
    };
    S.toggle("Add soap", false, (on) => ((soap = on), draw()));
    S.slider("Drops", [0, 44, 26, 1], "", (v) => ((drops = v), draw()));
  },
};

/* forces.simple-machines */
SIMS["wedge-splits-log"] = {
  title: "A wedge splits a log",
  run(S) {
    const { T, scene } = S,
      wood = simMat(T, 0xb07a45, 0.8),
      halves = [-1, 1].map(() => {
        const m = new T.Mesh(new T.BoxGeometry(2.4, 3, 1.8), wood);
        scene.add(m);
        return m;
      }),
      wedge = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xdfe5f0, 0.3, { metalness: 0.2 })),
      push = simArrow(S, 0xffd84a, 0.09),
      apart = [simArrow(S, 0xff7a6a, 0.09), simArrow(S, 0xff7a6a, 0.09)],
      tagWedge = life4Name(S, "Wedge", [2.9, 1.2, 0.9], 0.7),
      tagPush = life4Name(S, "", [0, 3.4, 0.9], 0.7),
      tall = 1.8;
    scene.add(wedge);
    life4Name(S, "Log", [-2.4, -2.55, 0.9], 0.7);
    life4Name(S, "Pushed apart", [2.2, -2.55, 0.9], 0.7);
    let angle = 25,
      driven = 0.4;
    nxView(S, [0, 1.5, 11], [0, 0.6, 0], 6);
    const draw = () => {
      const half = Math.tan((angle * Math.PI) / 360),
        sunk = driven * tall,
        gap = 2 * sunk * half,
        hw = tall * half,
        shape = new T.Shape();
      shape.moveTo(-hw, 0);
      shape.lineTo(hw, 0);
      shape.lineTo(0, -tall);
      shape.closePath();
      simReshape(wedge, new T.ExtrudeGeometry(shape, { depth: 1.4, bevelEnabled: false }).translate(0, 0, -0.7));
      wedge.position.set(0, 0.5 - sunk + tall, 0.1);
      halves.forEach((m, i) => {
        m.position.set((i ? 1 : -1) * (1.2 + gap / 2 + 0.02), -1, 0);
        m.rotation.z = (i ? -1 : 1) * simClamp(gap - 1, 0, 1) * 0.12;
      });
      const top = 0.5 - sunk + tall,
        len = 0.35 + 0.6 * (half / 0.577);
      push.set(0, top + len, 0.1, 0, -len, 0);
      apart.forEach((a, i) => a.set((i ? 1 : -1) * (hw * (sunk / tall) + 0.3), -0.3, 1.2, (i ? 1 : -1) * 1.1, 0, 0));
      tagPush.position.set(-1.9, top + 0.3, 0.9);
      tagPush.userData.set(half < 0.25 ? "Small push" : "Big push");
      tagWedge.position.set(hw + 1.3, top - 0.1, 0.9);
      S.say(
        gap > 1
          ? "Split! The wedge turned a push down into a push sideways."
          : half < 0.25
            ? "A thin wedge needs only a small push, but it must go in a long way."
            : "A fat wedge spreads the log fast, but needs a bigger push. Friction not counted.",
      );
    };
    S.slider("Wedge angle", [10, 60, 25, 1], "°", (v) => ((angle = v), draw()));
    S.slider("Hammer it in", [0, 1, 0.4, 0.02], "", (v) => ((driven = v), draw()));
  },
};

SIMS["screw-unwrap"] = {
  title: "A screw is a ramp wrapped round",
  run(S) {
    const { T, scene } = S,
      turns = 2.5,
      pole = new T.Mesh(new T.CylinderGeometry(0.5, 0.5, 4.6, 24), simMat(T, 0x8d96a8, 0.35, { metalness: 0.5 })),
      thread = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xffd84a, 0.4)),
      paper = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.35, side: T.DoubleSide }),
      ),
      tagThread = life4Name(S, "Thread = ramp", [0, 0, 0.9], 0.7),
      tagPole = life4Name(S, "Pole", [0, 0, 0.9], 0.7),
      tagStart = life4Name(S, "Start", [0, 0, 0.9], 0.55),
      tagTop = life4Name(S, "Top", [0, 0, 0.9], 0.55);
    scene.add(pole, thread, paper);
    let wrap = 1,
      pitch = 0.7;
    nxView(S, [3, 2.5, 10], [0, 0.5, 0], 6);
    const draw = () => {
      const r = 0.5,
        len = 2 * Math.PI * r * turns,
        rise = turns * pitch,
        spot = (s) => {
          const l = s * len,
            wrapped = [r * Math.cos(l / r), s * rise - rise / 2, r * Math.sin(l / r)],
            flat = [l - len / 2, s * rise - rise / 2, r + 0.9];
          return flat.map((f, i) => simMix(f, wrapped[i], wrap));
        },
        pts = Array.from({ length: 90 }, (_, i) => spot(i / 89));
      pole.scale.y = Math.max(1, rise / 4.6 + 0.2);
      simReshape(thread, simPipe(T, pts, 0.09, 120));
      // the paper triangle the ramp is cut from: it is only seen once the thread has come off the pole
      const flatA = [-len / 2, -rise / 2, r + 0.9],
        flatB = [len / 2, -rise / 2, r + 0.9],
        flatC = [len / 2, rise / 2, r + 0.9];
      simReshape(paper, new T.BufferGeometry().setFromPoints([flatA, flatB, flatC].map((p) => new T.Vector3(...p))));
      paper.material.opacity = 0.5 * (1 - wrap);
      tagStart.position.set(...pts[0].map((v, i) => v + (i === 1 ? -0.5 : 0)));
      tagTop.position.set(...pts[89].map((v, i) => v + (i === 1 ? 0.5 : 0)));
      tagThread.position.set(...pts[55].map((v, i) => v + (i === 1 ? 0.6 : 0)));
      tagPole.position.set(-0.1, -rise / 2 - 0.9, 0.9);
      tagPole.visible = wrap > 0.6;
      S.say(
        wrap < 0.2
          ? `Unwrapped, the thread is a long ramp. ${pitch < 0.6 ? "Close threads: a gentle slope." : "Far-apart threads: a steep slope."}`
          : `Wrap the ramp round a pole and it is a screw. ${pitch < 0.6 ? "Close threads: easy to turn, many turns." : "Far-apart threads: harder to turn, few turns."}`,
      );
    };
    S.slider("Wrapped round", [0, 1, 1, 0.02], "", (v) => ((wrap = v), draw()));
    S.slider("Thread spacing", [0.4, 1.2, 0.7, 0.05], "", (v) => ((pitch = v), draw()));
  },
};

SIMS["well-winch"] = {
  title: "The well winch: a long handle",
  run(S) {
    const { T, scene } = S,
      iron = simMat(T, 0x555d6e, 0.4, { metalness: 0.4 }),
      axle = new T.Mesh(new T.CylinderGeometry(0.25, 0.25, 1.8, 20), simMat(T, 0xb07a45, 0.7)),
      crank = new T.Group(),
      arm = new T.Mesh(new T.BoxGeometry(1, 0.14, 0.14), iron),
      knob = nxBall(T, crank, 0xff7a3a, 0.2, [0, 0, 0.3]),
      bucket = new T.Group(),
      rope = nxStick(T, scene, 0xe0cfa0, 0.04),
      tagBucket = life4Name(S, "Bucket 10 kg", [0, 0, 0.9], 0.6),
      tagPush = life4Name(S, "", [0, 0, 0.9], 0.6),
      tagRope = life4Name(S, "Rope", [0.55, 0, 0.9], 0.55),
      tagHandle = life4Name(S, "Handle", [0, 0, 0.9], 0.6);
    axle.rotation.x = Math.PI / 2;
    axle.position.set(0, 0.9, 0);
    arm.position.x = 0.5;
    crank.add(arm);
    crank.position.set(0, 0.9, 0.95);
    bucket.add(
      new T.Mesh(new T.CylinderGeometry(0.4, 0.3, 0.5, 18), simMat(T, 0x4fb0c6, 0.4)),
      simShape(T, new T.TorusGeometry(0.4, 0.03, 8, 20), 0x333a48, [0, 0.25, 0]),
    );
    scene.add(
      axle,
      crank,
      bucket,
      simRod(T, [0, -0.2, -1], [0, 0.9, -1], 0.1, iron),
      simRod(T, [0, -0.2, 1], [0, 0.9, 1], 0.1, iron),
      simShape(T, new T.BoxGeometry(0.7, 2, 1.8), 0x9a8a78, [-2.1, -1.2, 0]),
      simShape(T, new T.BoxGeometry(0.7, 2, 1.8), 0x9a8a78, [2.1, -1.2, 0]),
      simShape(T, new T.BoxGeometry(4.9, 0.2, 1.8), 0x2f6f9f, [0, -2.1, 0], { transparent: true, opacity: 0.8 }),
    );
    life4Name(S, "Axle", [-1.3, 0.3, 0.9], 0.55);
    life4Name(S, "Well wall", [-3.2, -2.4, 0.9], 0.6);
    let handle = 1.2,
      turns = 0.6;
    nxView(S, [1.5, 2.2, 10], [0, 0.3, 0], 6);
    const draw = () => {
      const a = -turns * 2 * Math.PI,
        rise = turns * 2 * Math.PI * 0.25,
        y = -1.75 + rise,
        tip = new T.Vector3(handle * Math.cos(a), handle * Math.sin(a), 0);
      crank.rotation.z = a;
      arm.scale.x = handle;
      arm.position.x = handle / 2;
      knob.position.x = handle;
      axle.rotation.y = a;
      bucket.position.set(0.25, y, 0);
      rope(new T.Vector3(0.25, 0.9, 0.1), new T.Vector3(0.25, y + 0.25, 0.1));
      tagBucket.position.set(-0.9, y, 0.9);
      tagRope.position.set(0.9, (y + 0.9) / 2, 0.9);
      tagHandle.position.set(tip.x + (tip.x < 0 ? -0.9 : 0.9), 0.9 + tip.y + 0.35, 0.9);
      tagPush.position.set(3.5, 0.3, 0.9);
      tagPush.userData.set(`Push ${+((10 * 0.25) / handle).toFixed(1)} kg`);
      S.say(
        `A longer handle means a lighter push: ${+((10 * 0.25) / handle).toFixed(1)} kg, not 10. But your hand goes ${+(handle / 0.25).toFixed(0)} times further than the bucket.`,
      );
    };
    S.slider("Handle length", [0.5, 1.6, 1.2, 0.1], "", (v) => ((handle = v), draw()));
    S.slider("Turns", [0, 1.5, 0.6, 0.02], "", (v) => ((turns = v), draw()));
  },
};

const NX_FRONT = [28, 44]; // teeth on the front gear: small and big
const NX_REAR = [32, 26, 21, 16, 12]; // teeth on the back gear, from the easiest to the hardest
const NX_PITCH = 0.09; // the size of one tooth on a bicycle gear
SIMS["bicycle-gears"] = {
  title: "Bicycle gears: easy or fast",
  run(S) {
    const { T, scene } = S,
      steel = simMat(T, 0x9aa3b5, 0.35, { metalness: 0.5 }),
      front = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xe8821e, 0.4, { metalness: 0.3 })),
      cog = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x2f6fd0, 0.4, { metalness: 0.3 })),
      wheel = new T.Group(),
      chain = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x333a48, 0.5)),
      beads = new T.InstancedMesh(new T.SphereGeometry(0.05, 8, 6), simMat(T, 0xcfd6e4, 0.4), 70),
      pedal = new T.Group(),
      dummy = new T.Object3D(),
      F = new T.Vector3(-2.7, -0.3, 0),
      R = new T.Vector3(1.9, -0.3, 0),
      tagPedal = life4Name(S, "Pedal", [0, 0, 0.9], 0.6),
      tagFront = life4Name(S, "Front gear", [F.x, F.y + 2.55, 0.9], 0.6),
      tagBack = life4Name(S, "Back gear", [R.x - 0.1, R.y + 0.5, 0.9], 0.55),
      tagChain = life4Name(S, "Chain", [0, 0, 0.9], 0.6);
    let frontN = 44,
      rearN = 21,
      turns = 1.2,
      path = [],
      lap = 1;
    for (let i = 0; i < 10; i++) {
      const spoke = new T.Mesh(new T.CylinderGeometry(0.015, 0.015, 5, 4), steel);
      spoke.rotation.z = (i * Math.PI) / 10;
      wheel.add(spoke);
    }
    wheel.add(new T.Mesh(new T.TorusGeometry(2.5, 0.09, 8, 48), simMat(T, 0x20242c, 0.8)));
    wheel.position.copy(R);
    pedal.add(
      simRod(T, [0, 0, 0.25], [1.3, 0, 0.25], 0.07, steel),
      simShape(T, new T.BoxGeometry(0.6, 0.12, 0.3), 0xffd84a, [1.3, 0, 0.3]),
    );
    pedal.position.copy(F);
    front.position.copy(F);
    cog.position.copy(R);
    scene.add(
      front,
      cog,
      wheel,
      chain,
      beads,
      pedal,
      simRod(T, [F.x, F.y, -0.2], [R.x, R.y, -0.2], 0.07, steel),
      simRod(T, [F.x, F.y, -0.2], [F.x - 0.35, F.y + 2.3, -0.2], 0.07, steel),
      simShape(T, new T.BoxGeometry(0.8, 0.12, 0.3), 0x20242c, [F.x - 0.35, F.y + 2.4, -0.2]),
    );
    nxView(S, [0.5, 2.4, 12], [-0.2, 0.7, 0], 6);
    // the chain: round both gears and along the two straight runs between them
    const loop = () => {
      const r1 = (frontN * NX_PITCH) / 2,
        r2 = (rearN * NX_PITCH) / 2,
        d = R.x - F.x,
        a = Math.acos((r1 - r2) / d),
        arc = (c, r, from, to) =>
          Array.from({ length: 14 }, (_, i) => {
            const t = simMix(from, to, i / 13);
            return new T.Vector3(c.x + r * Math.cos(t), c.y + r * Math.sin(t), 0);
          });
      // upper run left to right, round the back gear, lower run right to left, round the front gear
      path = [...arc(F, r1, a, a), ...arc(R, r2, a, -a), ...arc(F, r1, -a, -(2 * Math.PI - a))];
      lap = 0;
      for (let i = 1; i < path.length; i++) lap += path[i].distanceTo(path[i - 1]);
      lap += path[0].distanceTo(path[path.length - 1]);
      simReshape(
        chain,
        simPipe(
          T,
          [...path, path[0]].map((p) => [p.x, p.y, 0]),
          0.03,
          200,
        ),
      );
    };
    const along = (s) => {
      let at = ((s % lap) + lap) % lap;
      for (let i = 0; i < path.length; i++) {
        const a = path[i],
          b = path[(i + 1) % path.length],
          seg = a.distanceTo(b);
        if (at <= seg) return a.clone().lerp(b, at / seg);
        at -= seg;
      }
      return path[0];
    };
    const draw = () => {
      const ratio = frontN / rearN,
        r1 = (frontN * NX_PITCH) / 2,
        angle = -turns * 2 * Math.PI;
      front.geometry.dispose();
      front.geometry = new T.ExtrudeGeometry(gearShape(T, frontN, NX_PITCH, 0.1), {
        depth: 0.12,
        bevelEnabled: false,
      }).translate(0, 0, -0.06);
      cog.geometry.dispose();
      cog.geometry = new T.ExtrudeGeometry(gearShape(T, rearN, NX_PITCH, 0.08), {
        depth: 0.12,
        bevelEnabled: false,
      }).translate(0, 0, -0.06);
      loop();
      front.rotation.z = pedal.rotation.z = angle;
      cog.rotation.z = wheel.rotation.z = angle * ratio;
      for (let i = 0; i < 70; i++) {
        const p = along((i * lap) / 70 + turns * 2 * Math.PI * r1);
        dummy.position.copy(p);
        dummy.updateMatrix();
        beads.setMatrixAt(i, dummy.matrix);
      }
      beads.instanceMatrix.needsUpdate = true;
      tagPedal.position.set(F.x + Math.cos(angle) * 1.3, F.y + Math.sin(angle) * 1.3 - 0.5, 0.9);
      tagChain.position.set((F.x + R.x) / 2 + 0.3, F.y + (r1 + (rearN * NX_PITCH) / 2) / 2 + 0.4, 0.9);
      tagBack.userData.set(`Back gear ${rearN}`);
      tagFront.userData.set(`Front gear ${frontN}`);
      S.say(
        `One pedal turn spins the wheel ${+ratio.toFixed(1)} times. ${ratio > 2.5 ? "Hard to push, but fast." : ratio < 1.5 ? "Easy to push, but slow." : "A middle gear."}`,
      );
    };
    lifeButtons(
      S,
      NX_FRONT.map((n, i) => [
        i ? "Big front" : "Small front",
        () => {
          frontN = n;
          draw();
        },
      ]),
    );
    S.slider("Back gear", [1, 5, 3, 1], "", (v) => ((rearN = NX_REAR[v - 1]), draw()));
    S.slider("Pedal turns", [0, 6, 1.2, 0.05], "", (v) => ((turns = v), draw()));
  },
};

SIMS["arm-lever"] = {
  title: "Your arm is a lever",
  run(S) {
    const { T, scene } = S,
      skin = simMat(T, 0xc98a5b, 0.6),
      upper = new T.Mesh(new T.CylinderGeometry(0.3, 0.26, 1, 16), skin),
      fore = new T.Mesh(new T.CylinderGeometry(0.26, 0.17, 1, 16), skin),
      muscle = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 14), simMat(T, 0xd8433a, 0.5)),
      load = nxBall(T, scene, 0x6f7a90, 0.3, [0, 0, 0]),
      weightArrow = simArrow(S, 0x4fb0c6, 0.1),
      pullArrow = simArrow(S, 0xff7a6a, 0.1),
      E = new T.Vector3(-2.6, -0.6, 0),
      A = new T.Vector3(-2.35, 0.7, 0),
      tagMuscle = life4Name(S, "Muscle", [0, 0, 0.9], 0.6),
      tagWeight = life4Name(S, "", [0, 0, 0.9], 0.6),
      arm = 3.3, // elbow to hand
      near = 0.55; // elbow to where the muscle joins the forearm
    scene.add(upper, fore, muscle);
    nxBall(T, scene, 0xc98a5b, 0.36, [-2.6, 1.6, 0]);
    nxBall(T, scene, 0xffd84a, 0.3, [-2.6, -0.6, 0.1]);
    simLay(T, upper, new T.Vector3(-2.6, 1.6, 0), E);
    upper.scale.set(1.0, upper.scale.y, 1.0);
    life4Name(S, "Elbow", [-3.8, -0.6, 0.9], 0.6);
    life4Name(S, "Shoulder", [-3.8, 1.6, 0.9], 0.6);
    let bend = 40,
      kg = 2;
    nxView(S, [-0.4, 2, 10.5], [-1, 0.9, 0], 6);
    const draw = () => {
      const a = (bend * Math.PI) / 180,
        dir = new T.Vector3(Math.cos(a), Math.sin(a), 0),
        hand = E.clone().addScaledVector(dir, arm),
        join = E.clone()
          .addScaledVector(dir, near)
          .add(new T.Vector3(-Math.sin(a) * 0.2, Math.cos(a) * 0.2, 0.1)),
        pull = kg * (arm / near);
      simLay(T, fore, E, hand);
      simLay(T, muscle, A, join);
      muscle.scale.x = muscle.scale.z = 0.13 + 0.006 * pull;
      load.position.copy(hand).add(new T.Vector3(0, -0.1, 0.1));
      load.scale.setScalar(0.4 + 0.06 * kg);
      load.visible = kg > 0;
      weightArrow.set(hand.x + 0.55, hand.y, 0.2, 0, -0.1 - kg * 0.18, 0);
      pullArrow.set(join.x + 0.55, join.y, 0.2, 0, pull * 0.05, 0);
      tagMuscle.position.set(-3.8, (A.y + join.y) / 2, 0.9);
      tagMuscle.userData.set(kg ? `Muscle ${+pull.toFixed(0)} kg` : "Muscle");
      tagWeight.position.set(hand.x + 1.5, hand.y - 0.2, 0.9);
      tagWeight.userData.set(kg ? `Weight ${kg} kg` : "");
      S.say(
        kg
          ? `The muscle joins close to the elbow, so it pulls ${+(arm / near).toFixed(0)} times harder than the weight. Muscles only pull.`
          : "Nothing in the hand. Add a weight and watch how hard the muscle pulls. Muscles only pull.",
      );
    };
    S.slider("Bend arm", [0, 80, 40, 1], "°", (v) => ((bend = v), draw()));
    S.slider("Weight in hand", [0, 5, 2, 0.5], " kg", (v) => ((kg = v), draw()));
  },
};

SIMS["earth-moon-seesaw"] = {
  title: "Earth and Moon on a see-saw",
  run(S) {
    const { T, scene } = S,
      earth = nxBall(T, scene, 0x2f7fd0, 0.9, [0, 0, 0]),
      moon = nxBall(T, scene, 0xbfc3cc, 0.2, [0, 0, 0]),
      plank = nxStick(T, scene, 0xd9a441, 0.05),
      ringE = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0x6fb2ff, side: T.DoubleSide })),
      ringM = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0xcfd3dc, side: T.DoubleSide })),
      tagEarth = life4Name(S, "Earth", [0, 0, 0], 0.7),
      tagMoon = life4Name(S, "Moon", [0, 0, 0], 0.7),
      tagPoint = life4Name(S, "Balance point", [0, 0, 0], 0.6),
      gap = 5;
    ringE.rotation.x = ringM.rotation.x = -Math.PI / 2;
    scene.add(ringE, ringM);
    nxBall(T, scene, 0xffd84a, 0.14, [0, 0.05, 0]);
    life4Name(S, "Not to scale", [-4.2, 0, -3.2], 0.6);
    let share = 1.2,
      angle = 0.8;
    nxView(S, [0, 12, 6], [0, 0, 0.8], 6);
    const ring = (mesh, r) => simReshape(mesh, new T.RingGeometry(Math.max(0.01, r - 0.02), r + 0.02, 80));
    const draw = () => {
      const m = share / 100,
        dE = (gap * m) / (1 + m),
        dM = gap - dE,
        d = new T.Vector3(Math.cos(angle), 0, Math.sin(angle)),
        e = d.clone().multiplyScalar(-dE),
        mo = d.clone().multiplyScalar(dM);
      earth.position.copy(e);
      moon.position.copy(mo);
      moon.scale.setScalar(Math.cbrt(m) * 4.5);
      plank(e, mo);
      ring(ringE, dE);
      ring(ringM, dM);
      tagEarth.position.set(e.x, 1.4, e.z + 0.4);
      tagMoon.position.set(mo.x, 1.0, mo.z + 0.4);
      tagPoint.position.set(0, 0.3, 1.3);
      S.say(
        m < 0.03
          ? "Earth and Moon both circle one balance point, nearer the heavier Earth. For the real Moon it is inside the Earth, so the Earth only wobbles."
          : "Both circle one balance point, nearer the heavier one. Make the Moon heavier and the point moves out.",
      );
    };
    S.frame((dt) => {
      if (S.calm) return;
      angle += dt * 0.5;
      draw();
    });
    S.slider("Moon's weight", [1, 100, 1.2, 0.1], "%", (v) => ((share = v), draw()));
    S.slider("Turn", [0, 6.28, 0.8, 0.05], "", (v) => ((angle = v), draw()));
  },
};

SIMS["scissors-and-sarota"] = {
  title: "Scissors and the sarota: two levers",
  run(S) {
    const { T, scene } = S,
      steel = simMat(T, 0xb7c0d0, 0.3, { metalness: 0.6 }),
      arms = [1, -1].map(() => {
        const bar = new T.Mesh(new T.BoxGeometry(8, 0.2, 0.3), steel);
        scene.add(bar);
        return bar;
      }),
      rings = [1, -1].map(() => {
        const ring = simShape(T, new T.TorusGeometry(0.5, 0.08, 8, 24), 0xff7a3a, [0, 0, 0]);
        scene.add(ring);
        return ring;
      }),
      nut = nxBall(T, scene, 0x8a5a36, 0.3, [0, 0, 0.1]),
      halves = [1, -1].map(() => nxBall(T, scene, 0x8a5a36, 0.24, [0, 0, 0.1])),
      handArrows = [simArrow(S, 0xffd84a, 0.07), simArrow(S, 0xffd84a, 0.07)],
      nutArrows = [simArrow(S, 0xff7a6a, 0.07), simArrow(S, 0xff7a6a, 0.07)],
      tagNut = life4Name(S, "Nut", [0, 0, 0.9], 0.6),
      tagHand = life4Name(S, "", [-3.4, 0, 0.9], 0.6),
      tagCut = life4Name(S, "", [0, 0, 0.9], 0.6),
      arm = 3.6; // pivot to handle
    nxBall(T, scene, 0xffd84a, 0.16, [0, 0, 0.25]);
    life4Name(S, "Pivot", [0, -0.7, 0.9], 0.55);
    let spot = 1.2,
      squeeze = 0.3;
    nxView(S, [0, 1.5, 10.5], [0.2, 0.4, 0], 6);
    const draw = () => {
      const a = (simMix(26, 3, squeeze) * Math.PI) / 180,
        cutting = spot * Math.tan(a) <= 0.32,
        ratio = arm / spot;
      arms.forEach((bar, i) => {
        bar.rotation.z = (i ? -1 : 1) * a;
        bar.position.set(0.4 * Math.cos(a), (i ? -1 : 1) * 0.4 * Math.sin(a), i ? 0.05 : -0.05);
      });
      rings.forEach((ring, i) => ring.position.set(-arm * Math.cos(a) - 0.5, (i ? 1 : -1) * arm * Math.sin(a), 0));
      nut.visible = !cutting;
      nut.position.x = spot;
      halves.forEach((ball, i) => {
        ball.visible = cutting;
        ball.position.set(spot, (i ? -1 : 1) * 0.2, 0.1);
      });
      handArrows.forEach((arrow, i) => {
        const y = (i ? 1 : -1) * arm * Math.sin(a);
        arrow.set(-arm * Math.cos(a) - 0.5, y + (i ? 1 : -1) * 1.7, 0.1, 0, i ? -1 : 1, 0);
      });
      nutArrows.forEach((arrow, i) => {
        const len = Math.min(1.8, ratio * 0.22);
        arrow.set(spot, (i ? -1 : 1) * (0.5 + len), 0.3, 0, (i ? 1 : -1) * len, 0);
      });
      tagNut.position.set(spot + 1.4, 0.1, 0.9);
      tagHand.position.set(-arm * Math.cos(a) + 1.4, 0, 0.9);
      tagHand.userData.set("Hand 10 kg");
      tagCut.position.set(spot, 2.4 + Math.min(1.8, ratio * 0.22), 0.9);
      tagCut.userData.set(`Nut feels ${+(10 * ratio).toFixed(0)} kg`);
      S.say(
        cutting
          ? `Cut! Close to the pivot your 10 kg push becomes ${+(10 * ratio).toFixed(0)} kg on the nut. That is why a sarota holds the nut near the hinge.`
          : `Nut ${+spot.toFixed(1)} from the pivot: it feels ${+ratio.toFixed(1)} times your push. Squeeze the handles, or slide the nut nearer the pivot.`,
      );
    };
    S.slider("Nut distance", [0.6, 3, 1.2, 0.1], "", (v) => ((spot = v), draw()));
    S.slider("Squeeze", [0, 1, 0.3, 0.02], "", (v) => ((squeeze = v), draw()));
  },
};

// the corners of three hexagons joined side by side: the open rings of ice (side s)
const nxIceSpots = (s) => {
  const spots = [];
  for (const [cx, cy] of [
    [-0.866 * s, 0.75 * s],
    [0.866 * s, 0.75 * s],
    [0, -0.75 * s],
  ])
    for (let k = 0; k < 6; k++) {
      const a = (Math.PI / 180) * (30 + 60 * k),
        p = [cx + s * Math.cos(a), cy + s * Math.sin(a)];
      if (!spots.some((q) => Math.hypot(q[0] - p[0], q[1] - p[1]) < 0.05)) spots.push(p);
    }
  return spots;
};
SIMS["ice-floats"] = {
  title: "Why ice floats",
  run(S) {
    const { T, scene } = S,
      ice = nxIceSpots(1.15),
      liquidAt = (i, c) => [c * Math.sqrt(i + 0.5) * Math.cos(2.4 * i), c * Math.sqrt(i + 0.5) * Math.sin(2.4 * i)],
      glass = new T.Mesh(
        new T.CylinderGeometry(1.7, 1.5, 3, 32, 1, true),
        new T.MeshStandardMaterial({
          color: 0xcfe8ff,
          transparent: true,
          opacity: 0.2,
          side: T.DoubleSide,
          roughness: 0.1,
        }),
      ),
      water = new T.Mesh(
        new T.CylinderGeometry(1.62, 1.44, 2.4, 32),
        new T.MeshStandardMaterial({
          color: 0x2f8fe0,
          transparent: true,
          opacity: 0.45,
          roughness: 0.2,
          depthWrite: false,
        }),
      ),
      cube = new T.Mesh(
        new T.BoxGeometry(1.5, 1.5, 1.5),
        simMat(T, 0xffffff, 0.2, { transparent: true, opacity: 0.95, emissive: 0x335566 }),
      ),
      zoom = new T.Group(),
      rings = ice.flatMap((p, i) =>
        ice
          .slice(i + 1)
          .filter((q) => Math.abs(Math.hypot(q[0] - p[0], q[1] - p[1]) - 1.15) < 0.05)
          .map((q) => [i, ice.indexOf(q)]),
      ),
      pulls = rings.map(() => nxStick(T, zoom, 0xffe98a, 0.05)),
      mols = ice.map((_, i) => nxWater(T, zoom, [0, 0, 0], i * 1.9)),
      tagCube = life4Name(S, "Ice cube", [-1.6, 0.9, 0.9], 0.6),
      tagWater = life4Name(S, "Water", [-1.6, -1.5, 0.9], 0.6),
      tagTemp = life4Name(S, "", [-3.8, 0.1, 0.9], 0.6),
      tagDense = life4Name(S, "Heaviest here", [-1.6, 2.4, 0.9], 0.6);
    glass.position.set(-1.6, -0.5, 0);
    water.position.set(-1.6, -0.8, 0);
    zoom.position.set(0, -40, 0);
    scene.add(glass, water, cube, zoom);
    const eye = new T.PerspectiveCamera(40, 1, 0.1, 100);
    eye.position.set(0, -40, 7.5);
    eye.lookAt(0, -40, 0);
    S.inset(eye, "Zoom in: water", [0.6, 0.42, 0.36]);
    let temp = 8;
    nxView(S, [0, 1.8, 9.5], [0, 0.2, 0], 6);
    const draw = () => {
      const frozen = simEase(-temp, -0.5, 0.5),
        c = simMix(0.45, 0.5, simClamp((temp - 4) / 16)) * (temp < 4 ? 1 + 0.03 * (4 - Math.max(temp, 0)) : 1);
      mols.forEach((m, i) => {
        const l = liquidAt(i, c);
        m.position.set(simMix(l[0], ice[i][0], frozen), simMix(l[1], ice[i][1], frozen), 0);
      });
      cube.visible = tagCube.visible = frozen > 0.5;
      cube.position.set(-1.6, -0.23, 0.2);
      rings.forEach(([i, j], n) => {
        const a = mols[i].position,
          b = mols[j].position;
        pulls[n](frozen > 0.5 ? a.clone().lerp(b, 0.28) : a, frozen > 0.5 ? a.clone().lerp(b, 0.72) : null);
      });
      tagWater.visible = frozen <= 0.5;
      tagDense.visible = temp > 2.5 && temp < 5.5;
      tagTemp.userData.set(`${+temp.toFixed(0)} °C`);
      S.say(
        frozen > 0.5
          ? "Ice: the molecules lock into open rings with gaps in them. So ice is lighter than water and floats."
          : temp <= 4
            ? "Cooling: the molecules slow down and pack closest at 4 °C. Water is heaviest there."
            : "Warm water: the molecules jiggle fast and sit a bit further apart. Cool it and slide on.",
      );
    };
    S.slider("Temperature", [-8, 20, 8, 1], " °C", (v) => ((temp = v), draw()));
  },
};
