/* 3D scenes about bodies, cells and the family of living beings (lists: app/content/3d_sims/batch01.md, 02, 03, 04, 08
   and 10). Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, lifeMat and
   lifeMesh (12-sims-life.js), bodyDots (12-sims-body.js), mechText (12-sims-mechanics.js), elfChosen (12-sims-earthlife.js). */

// a bone that can be laid between two points again and again: a rod with a round knob at each end
const life4Bone = (T, scene, color) => {
  const mat = simMat(T, color, 0.5),
    rod = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 12), mat),
    ends = [0, 1].map(() => new T.Mesh(new T.SphereGeometry(1, 14, 10), mat));
  scene.add(rod, ...ends);
  return (a, b, r) => {
    const show = a.distanceTo(b) > 0.05;
    rod.visible = ends[0].visible = ends[1].visible = show;
    if (!show) return;
    simLay(T, rod, a, b);
    rod.scale.x = rod.scale.z = r;
    ends[0].position.copy(a);
    ends[1].position.copy(b);
    ends[0].scale.setScalar(r * 1.3);
    ends[1].scale.setScalar(r * 1.3);
  };
};
// four limbs with the same set of bones. Each: shoulder, elbow, wrist, then five fingers of three points each (a finger
// that is missing sits folded into the wrist), all as [across, up]; `thick` is how fat the bones are
const LIFE4_LIMBS = [
  {
    name: "A person's arm",
    says: "A person's arm: one upper bone, two forearm bones, a bunch of wrist bones, then finger bones.",
    thick: 0.16,
    pts: [
      [-3.6, 0, -1.1, 0, 1.2, 0],
      [1.7, 0.45, 2.0, 0.75, 2.25, 0.95],
      [2.2, 0.3, 2.8, 0.4, 3.2, 0.45],
      [2.25, 0.05, 2.95, 0.05, 3.4, 0.05],
      [2.2, -0.2, 2.8, -0.28, 3.2, -0.33],
      [2.05, -0.42, 2.5, -0.58, 2.8, -0.68],
    ],
  },
  {
    name: "A bat's wing",
    says: "A bat's wing: the same bones. Her finger bones are very long and thin, and skin stretches between them.",
    thick: 0.07,
    pts: [
      [-3.6, -0.6, -2.3, 0.6, -0.2, 1.0],
      [0.0, 1.35, 0.15, 1.6, 0.25, 1.75],
      [1.3, 1.3, 2.4, 1.5, 3.0, 1.55],
      [1.4, 0.8, 2.7, 0.5, 3.6, 0.2],
      [1.0, 0.2, 1.9, -0.7, 2.5, -1.4],
      [0.5, -0.1, 0.9, -1.2, 1.1, -2.0],
    ],
  },
  {
    name: "A whale's flipper",
    says: "A whale's flipper: the same bones, short and thick, with extra small bones in the fingers, all inside a paddle.",
    thick: 0.24,
    pts: [
      [-3.6, 0, -2.3, 0, -0.9, 0],
      [-0.2, 0.6, 0.4, 0.8, 0.8, 0.9],
      [0.4, 0.35, 1.9, 0.4, 3.0, 0.3],
      [0.4, 0, 1.9, -0.1, 3.2, -0.3],
      [0.3, -0.4, 1.4, -0.7, 2.2, -1.0],
      [-0.1, -0.7, 0.6, -1.1, 1.0, -1.4],
    ],
  },
  {
    name: "A bird's wing",
    says: "A bird's wing: the same upper and forearm bones. Only three fingers are left, partly joined. Scientists still argue which three.",
    thick: 0.1,
    pts: [
      [-3.6, -0.3, -1.6, 0.5, 0.8, -0.2],
      [1.1, 0.1, 1.5, 0.35, 1.7, 0.45],
      [1.9, -0.35, 2.9, -0.6, 3.5, -0.8],
      [1.9, -0.55, 2.6, -0.85, 2.6, -0.85],
      [0.8, -0.2, 0.8, -0.2, 0.8, -0.2],
      [0.8, -0.2, 0.8, -0.2, 0.8, -0.2],
    ],
  },
];
SIMS["same-bones"] = {
  title: "Same bones, different limbs",
  run(S) {
    const { T, scene, camera } = S,
      flat = LIFE4_LIMBS.map((l) => l.pts.flat()),
      P = Array.from({ length: 18 }, () => new T.Vector3()),
      upper = life4Bone(T, scene, 0xe8663d),
      fore = [life4Bone(T, scene, 0xf2c94c), life4Bone(T, scene, 0x4fb0c6)],
      wrist = lifeMesh(T, new T.SphereGeometry(1, 16, 12), lifeMat(T, 0xb388eb), [0, 0, 0]),
      fingers = Array.from({ length: 15 }, () => life4Bone(T, scene, 0x8bc34a)),
      title = S.label("", [0, 2.75, 0], 1.1),
      names = [
        S.label("1 upper bone", [0, 0, 0], 0.75),
        S.label("2 forearm bones", [0, 0, 0], 0.75),
        S.label("Wrist", [0, 0, 0], 0.75),
        S.label("Fingers", [0, 0, 0], 0.75),
      ],
      side = new T.Vector3(),
      a = new T.Vector3(),
      b = new T.Vector3();
    let chips = [];
    scene.add(wrist);
    camera.position.set(0, 0.3, 9.3);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const draw = (v) => {
      const i = Math.min(2, Math.floor(v)),
        k = v - i,
        r = simMix(LIFE4_LIMBS[i].thick, LIFE4_LIMBS[i + 1].thick, k),
        near = Math.round(v);
      P.forEach((p, n) =>
        p.set(simMix(flat[i][n * 2], flat[i + 1][n * 2], k), simMix(flat[i][n * 2 + 1], flat[i + 1][n * 2 + 1], k), 0),
      );
      upper(P[0], P[1], r);
      // the two forearm bones lie side by side
      side
        .subVectors(P[2], P[1])
        .normalize()
        .set(-side.y, side.x, 0)
        .multiplyScalar(r * 1.15);
      fore.forEach((bone, n) =>
        bone(a.copy(P[1]).addScaledVector(side, n ? -1 : 1), b.copy(P[2]).addScaledVector(side, n ? -1 : 1), r * 0.8),
      );
      wrist.position.copy(P[2]);
      wrist.scale.set(r * 2.4, r * 2.4, r * 1.6);
      for (let f = 0; f < 5; f++)
        for (let n = 0; n < 3; n++) fingers[f * 3 + n](n ? P[3 + f * 3 + n - 1] : P[2], P[3 + f * 3 + n], r * 0.6);
      names[0].position.set((P[0].x + P[1].x) / 2, (P[0].y + P[1].y) / 2 - 0.75, 0);
      names[1].position.set((P[1].x + P[2].x) / 2, (P[1].y + P[2].y) / 2 + 0.8, 0);
      names[2].position.set(P[2].x, P[2].y - 0.9 - r, 0);
      names[3].position.set(Math.max(...P.map((p) => p.x)) - 0.6, Math.min(...P.map((p) => p.y)) - 0.55, 0);
      const exact = Math.abs(v - near) < 0.08;
      title.userData.set(exact ? LIFE4_LIMBS[near].name : "Changing…");
      elfChosen(chips, exact ? near : -1);
      S.say(
        exact
          ? `${LIFE4_LIMBS[near].says} Drawn the same length, not their real sizes.`
          : "The same bones stretch, shrink or join. Bats, whales, birds and people all inherited this set from one shared ancestor, long ago.",
      );
    };
    const slider = S.slider("Change the limb", [0, 3, 0, 0.05], "", draw);
    chips = S.buttons(["Person", "Bat", "Whale", "Bird"].map((name, i) => [name, () => slider.set(i)]));
    slider.set(0);
  },
};

// where the blood goes, in beans (one bean = a twentieth of a litre each minute), for a grown-up at rest and in a hard run.
// Rounded from the lesson (sci.body.organs-inside L5): 5 litres a minute at rest, about 20 in hard exercise
const LIFE4_BLOOD = [
  ["Brain", 14, 14],
  ["Heart muscle", 4, 16],
  ["Gut and liver", 27, 12],
  ["Kidneys", 20, 9],
  ["Muscles", 20, 320],
  ["Skin and rest", 15, 29],
];
SIMS["blood-share"] = {
  title: "Where the blood goes: rest and run",
  run(S) {
    const { T, scene, camera } = S,
      GAP = 0.27,
      beans = new T.InstancedMesh(new T.SphereGeometry(0.125, 10, 8), simMat(T, 0xd9363e, 0.45), 420),
      m = new T.Matrix4(),
      // three small shares in front, the three big ones behind
      spot = (i) =>
        [
          [-3.3, 1.5],
          [0, 1.5],
          [0, -1.5],
          [-3.3, -1.5],
          [3.3, -1.5],
          [3.3, 1.5],
        ][i],
      labels = LIFE4_BLOOD.map(([name], i) => S.label(name, [spot(i)[0], spot(i)[0] ? -0.5 : -1.1, spot(i)[1]], 0.75)),
      heart = lifeMesh(T, new T.SphereGeometry(0.42, 20, 14), lifeMat(T, 0xb3202a), [0, 0.5, 0], [1, 1.1, 0.9]);
    let effort = 0,
      numbers = false;
    scene.add(beans, heart, simShape(T, new T.CylinderGeometry(5.4, 5.4, 0.12, 48), 0x24365c, [0, -0.07, 0]));
    LIFE4_BLOOD.forEach((_, i) =>
      scene.add(simRod(T, [0, 0.3, 0], [spot(i)[0] * 0.8, 0.06, spot(i)[1] * 0.8], 0.05, simMat(T, 0x8c1c26))),
    );
    camera.position.set(0, 5.2, 11.2);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    const draw = () => {
      const k = effort / 100;
      let n = 0;
      LIFE4_BLOOD.forEach(([name, rest, run], i) => {
        const count = Math.round(simMix(rest, run, k)),
          [x, z] = spot(i);
        // a pile five beans wide and five deep
        for (let c = 0; c < count; c++)
          beans.setMatrixAt(
            n++,
            m.makeTranslation(
              x + ((c % 5) - 2) * GAP,
              0.13 + Math.floor(c / 25) * GAP,
              z + ((Math.floor(c / 5) % 5) - 2) * GAP,
            ),
          );
        labels[i].userData.set(numbers ? `${name}: ${count}` : name);
        if (z < 0) labels[i].position.y = Math.ceil(count / 25) * GAP + 0.6;
      });
      beans.count = n;
      beans.instanceMatrix.needsUpdate = true;
      const litres = numbers ? ` (about ${Math.round(n / 20)} litres a minute)` : "";
      S.say(
        k < 0.15
          ? `The heart is in the middle. At rest the gut, liver and kidneys get almost half the blood. Each bean is one small share of what the heart pumps in a minute${litres}.`
          : k > 0.85
            ? `In a hard run the heart pumps about four times as much${litres}. Four fifths goes to the muscles. The gut and kidneys get less than half of before; the brain gets the same.`
            : `As the body works harder the heart pumps more${litres}, and more of it is sent to the muscles. Numbers are rounded, for a grown-up; bodies differ.`,
      );
    };
    S.slider("Effort", [0, 100, 0, 5], "", (v) => ((effort = v), draw()));
    S.toggle("Count the beans", false, (on) => ((numbers = on), draw()));
    // the heart beats faster with effort (no rate is shown: it differs from person to person)
    let beat = 0;
    S.frame((dt) => {
      if (S.calm) return;
      beat += dt * simMix(1.1, 2.9, effort / 100);
      heart.scale.setScalar(1 + 0.12 * Math.max(0, Math.sin(beat * 6.283)) ** 3);
    });
  },
};

SIMS["gill-counterflow"] = {
  title: "A gill: which way should the blood flow?",
  run(S) {
    const { T, scene, camera } = S,
      N = 16, // pieces along the gill
      PER = 6, // most oxygen dots in one piece
      W = 8 / N,
      rnd = simRandom(11),
      dots = new T.InstancedMesh(
        new T.SphereGeometry(0.09, 8, 6),
        new T.MeshBasicMaterial({ color: 0xfff2a8 }),
        N * PER * 2,
      ),
      spots = Array.from({ length: N * PER * 2 }, () => [rnd(), rnd() * 0.7 - 0.35, rnd() * 0.7 - 0.35]),
      m = new T.Matrix4(),
      bloodBits = [],
      low = new T.Color(0x5a1420),
      high = new T.Color(0xe23a3a),
      waterArrow = simArrow(S, 0x8fd3ff, 0.08),
      bloodArrow = simArrow(S, 0xff9b9b, 0.08),
      out = S.label("", [0, -2.35, 0], 0.85);
    let against = true,
      ntu = 3,
      time = 0,
      water = [],
      blood = [];
    scene.add(dots);
    scene.add(simShape(T, new T.BoxGeometry(8, 1, 1), 0x2f7fc4, [0, 0.62, 0], { transparent: true, opacity: 0.3 }));
    scene.add(simShape(T, new T.BoxGeometry(8, 0.08, 1.05), 0xf3d9c4, [0, 0, 0]));
    for (let i = 0; i < N; i++) {
      const bit = simShape(T, new T.BoxGeometry(W * 0.98, 1, 1), 0x5a1420, [-4 + (i + 0.5) * W, -0.62, 0], {
        transparent: true,
        opacity: 0.55,
      });
      bloodBits.push(bit);
      scene.add(bit);
    }
    S.label("Water", [-3, 1.5, 0], 0.8);
    S.label("Blood", [-3, -1.5, 0], 0.8);
    S.label("Thin skin of the gill", [2.3, 1.5, 0], 0.7);
    camera.position.set(0, 0.6, 9.4);
    S.orbit.target.set(0, -0.2, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const place = () => {
      let n = 0;
      [water, blood].forEach((levels, ch) => {
        const dir = ch === 0 || !against ? 1 : -1;
        levels.forEach((level, i) => {
          for (let d = 0; d < Math.round(level * PER); d++) {
            const [u, y, z] = spots[(ch * N + i) * PER + d],
              along = (((u + dir * time * 0.5) % 1) + 1) % 1;
            dots.setMatrixAt(n++, m.makeTranslation(-4 + (i + along) * W, (ch ? -0.62 : 0.62) + y, z));
          }
        });
      });
      dots.count = n;
      dots.instanceMatrix.needsUpdate = true;
    };
    const solve = () => {
      // steady sharing between two streams of the same size. Against each other: the gap between them stays the same all
      // the way along. The same way: the gap shrinks until both hold half
      const gain = against ? ntu / (1 + ntu) : (1 - Math.exp(-2 * ntu)) / 2;
      water = [];
      blood = [];
      for (let i = 0; i < N; i++) {
        const x = (i + 0.5) / N,
          gap = Math.exp(-2 * ntu * x);
        water.push(against ? 1 - gain * x : (1 + gap) / 2);
        blood.push(against ? gain * (1 - x) : (1 - gap) / 2);
        bloodBits[i].material.color.copy(low).lerp(high, blood[i]);
      }
      waterArrow.set(-1.9, 1.5, 0, 1.5, 0, 0);
      bloodArrow.set(against ? -0.4 : -1.9, -1.5, 0, against ? -1.5 : 1.5, 0, 0);
      const got = Math.round(gain * 16);
      out.userData.set(`Blood leaves with ${got} of 16`);
      out.position.x = against ? -2 : 2;
      S.say(
        against
          ? `Blood flows against the water, as in a fish's gill. All the way along, the blood meets water holding a little more oxygen (yellow dots) than the blood has, so oxygen keeps crossing. The blood leaves with about ${got} parts of the water's 16.`
          : `Blood flows the same way as the water. Soon both hold the same amount, and the crossing stops. The blood can never leave with more than half: here about ${got} of 16.`,
      );
      place();
    };
    S.slider("Time side by side", [0.5, 5, 3, 0.25], "", (v) => ((ntu = v), solve()));
    S.toggle("Blood flows against the water", true, (on) => ((against = on), solve()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      place();
    });
  },
};

SIMS["bone-mends"] = {
  title: "A broken bone mends",
  run(S) {
    const { T, scene, camera } = S,
      boneMat = simMat(T, 0xf1e6cf, 0.6),
      skinMat = lifeMat(T, 0xc98f6b, 0.22, { depthWrite: false }),
      clotMat = lifeMat(T, 0x7a1220, 0.9),
      softMat = lifeMat(T, 0xe9a9b8, 0.85),
      hardMat = lifeMat(T, 0xf6efdc, 1, { transparent: true }),
      splintMat = simMat(T, 0x9a6b3c, 0.8),
      ball = new T.SphereGeometry(1, 24, 16),
      half = (dir) => {
        const g = new T.Group(),
          shaft = new T.Mesh(new T.CylinderGeometry(0.36, 0.36, 3, 20), boneMat);
        shaft.rotation.z = Math.PI / 2;
        shaft.position.x = dir * 1.56;
        g.add(shaft, lifeMesh(T, ball, boneMat, [dir * 3.1, 0.12, 0], [0.5, 0.48, 0.45]));
        g.add(lifeMesh(T, ball, boneMat, [dir * 3.1, -0.2, 0], [0.42, 0.4, 0.4]));
        scene.add(g);
        return g;
      },
      left = half(-1),
      right = half(1),
      clot = lifeMesh(T, ball, clotMat, [0, 0, 0]),
      soft = lifeMesh(T, ball, softMat, [0, 0, 0]),
      hard = lifeMesh(T, ball, hardMat, [0, 0, 0]),
      skin = lifeMesh(T, new T.CapsuleGeometry(1.05, 6.4, 8, 20), skinMat, [0, 0, 0]),
      splint = new T.Group(),
      film = simShape(T, new T.PlaneGeometry(30, 22), 0x05080f, [0, 0, -2.5]),
      stage = S.label("", [0, 2.5, 0], 1.15);
    let time = 0,
      held = true,
      xray = false,
      wobble = 0;
    skin.rotation.z = Math.PI / 2;
    for (const y of [1.2, -1.2]) splint.add(simShape(T, new T.BoxGeometry(5.6, 0.14, 1.3), 0x9a6b3c, [0, y, 0]));
    for (const x of [-2.2, -0.8, 0.8, 2.2]) {
      const band = new T.Mesh(new T.TorusGeometry(1.27, 0.07, 8, 28), simMat(T, 0xf4f1e8, 0.9));
      band.rotation.y = Math.PI / 2;
      band.scale.z = 0.62;
      band.position.x = x;
      splint.add(band);
    }
    splint.children.slice(0, 2).forEach((board) => (board.material = splintMat));
    scene.add(clot, soft, hard, skin, splint, film);
    camera.position.set(0, 1.2, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const clotK = simEase(time, 0, 8) * (1 - simEase(time, 22, 40)),
        softK = simEase(time, 10, 36) * (1 - simEase(time, 42, 68)),
        hardK = simEase(time, 40, 68),
        trim = simEase(time, 70, 100),
        // without a splint the ends slip and keep moving until hard callus holds them; the bone then stays bent
        loose = held ? 0 : 1,
        shake = loose * (1 - hardK) * Math.sin(wobble * 5) * 0.05;
      right.rotation.z = loose * 0.2 + shake;
      right.position.set(0, loose * -0.12, 0);
      left.rotation.z = -shake;
      clot.scale.set(0.55, 0.6, 0.6).multiplyScalar(0.3 + clotK);
      clot.visible = clotK > 0.02 && !xray;
      soft.scale.set(1.15, 0.78, 0.78).multiplyScalar(0.3 + softK * (1 + loose * 0.25));
      soft.visible = softK > 0.02 && !xray; // soft callus is cartilage, which hardly shows on an X-ray
      hard.scale.set(
        simMix(1.1, 0.7, trim) * (1 + loose * 0.2),
        simMix(0.72, 0.4, trim) * (1 + loose * 0.3),
        simMix(0.72, 0.4, trim) * (1 + loose * 0.3),
      );
      hard.scale.multiplyScalar(0.4 + 0.6 * hardK);
      hard.visible = hardK > 0.02;
      hardMat.opacity = xray ? 0.25 + 0.75 * hardK * simMix(0.6, 1, trim) : 1;
      splint.visible = held;
      film.visible = xray;
      skinMat.opacity = xray ? 0.1 : 0.22;
      skinMat.color.set(xray ? 0xaab4c8 : 0xc98f6b);
      boneMat.color.set(xray ? 0xffffff : 0xf1e6cf);
      boneMat.emissive.set(xray ? 0x8a94a8 : 0x000000);
      const n = time < 10 ? 0 : time < 40 ? 1 : time < 70 ? 2 : 3;
      stage.userData.set(
        ["Hours: blood clot", "2 to 3 weeks: soft callus", "Later: hard callus", "Months on: reshaping"][n],
      );
      S.say(
        (!held && n < 3
          ? "With no splint the broken ends keep moving. The soft callus tears again and again, so mending is slow and the bone may join bent. "
          : !held
            ? "The bone has joined, but bent, because nothing held the ends in line. "
            : "") +
          [
            "Blood from torn vessels clots round the break.",
            `Cells move in and build a soft callus that holds the ends loosely.${xray ? " An X-ray hardly shows it: soft callus is not bone yet." : ""}`,
            "Bone-building cells turn the soft callus into a hard lump of new bone. Now the bone can carry weight again.",
            "Slowly the bone's own cells trim the lump away and make the bone smooth and strong. The splint only held it still: the bone did the mending.",
          ][n],
      );
    };
    S.slider("Time", [0, 100, 24, 1], "", (v) => ((time = v), draw()));
    S.toggle("Splint on", true, (on) => ((held = on), draw()));
    S.toggle("X-ray picture", false, (on) => ((xray = on), draw()));
    S.frame((dt) => {
      if (S.calm || held) return;
      wobble += dt;
      draw();
    });
  },
};

SIMS["squeeze-along"] = {
  title: "Squeezed along, not dropped",
  run(S) {
    const { T, scene, camera } = S,
      RINGS = 24,
      TOP = 2.2,
      LEN = 4.4,
      body = new T.Group(),
      calmMat = lifeMat(T, 0xd98a8f, 0.45, { depthWrite: false }),
      busyMat = simMat(T, 0xe2403a, 0.6),
      ringGeo = new T.TorusGeometry(0.42, 0.1, 10, 28),
      rings = Array.from({ length: RINGS }, (_, i) => {
        const ring = new T.Mesh(ringGeo, calmMat);
        ring.rotation.x = Math.PI / 2;
        ring.position.y = TOP - ((i + 0.5) / RINGS) * LEN;
        body.add(ring);
        return ring;
      }),
      lump = lifeMesh(T, new T.SphereGeometry(0.34, 20, 14), lifeMat(T, 0xffd54a, 1, { emissive: 0x6b4a00 }), [
        0,
        TOP,
        0,
      ]),
      down = simArrow(S, 0xffffff, 0.06),
      mouthName = S.label("Mouth", [0, 0, 0], 0.8),
      stomachName = S.label("Stomach", [0, 0, 0], 0.8);
    let tilt = 0,
      u = 0.35, // how far along the food pipe the lump is
      squeezing = true,
      playing = false;
    body.add(
      lump,
      lifeMesh(T, new T.SphereGeometry(0.75, 24, 16), lifeMat(T, 0xc98f6b, 0.55), [0, TOP + 0.75, 0]),
      lifeMesh(
        T,
        new T.SphereGeometry(0.85, 24, 16),
        lifeMat(T, 0xd98a8f, 0.6),
        [0.35, TOP - LEN - 0.6, 0],
        [1.2, 0.8, 0.8],
      ),
    );
    scene.add(body);
    down.set(-3.4, 1.2, 0, 0, -1.6, 0);
    S.label("Down", [-3.4, 1.6, 0], 0.8);
    camera.position.set(0, 0.4, 10.8);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const put = (label, y, out) => {
      const a = (tilt * Math.PI) / 180;
      label.position.set(-Math.sin(a) * y + Math.cos(a) * out, Math.cos(a) * y + Math.sin(a) * out, 0);
    };
    const draw = () => {
      const y = TOP - u * LEN;
      body.rotation.z = (tilt * Math.PI) / 180;
      lump.position.y = y;
      rings.forEach((ring) => {
        const above = ring.position.y - y, // how far behind the lump this ring is
          tight = squeezing && above > 0.3 && above < 0.95,
          r = tight ? 0.2 : Math.abs(above) < 0.35 ? 0.46 : 0.34;
        ring.scale.set(r / 0.42, r / 0.42, 1);
        ring.material = tight ? busyMat : calmMat;
      });
      put(mouthName, TOP + 0.75, 1.5);
      put(stomachName, TOP - LEN - 0.6, -1.6);
      const headDown = tilt > 100;
      S.say(
        squeezing
          ? headDown
            ? "Head down, the food still travels to the stomach. Rings of muscle (red) squeeze just behind it and push it uphill."
            : "A ring of muscle (red) squeezes just behind the food and pushes it along. The rings in front relax to let it in. Tilt the body: it works every way up."
          : headDown
            ? "Muscles switched off, head down: the food slides back towards the mouth. Only the squeeze can push it up."
            : "Muscles switched off: the food can only slide slowly down, pulled by the Earth. Now tilt the body.",
      );
    };
    const wave = S.slider("Squeeze wave", [0, 1, 0.35, 0.01], "", (v) => ((u = v), draw()));
    S.slider("Tilt the body", [0, 180, 0, 5], "°", (v) => ((tilt = v), draw()));
    S.toggle("Muscles squeeze", true, (on) => ((squeezing = on), draw()));
    S.buttons([
      [
        "Swallow",
        () => {
          squeezing || S.say("Switch the muscles on to swallow.");
          if (!squeezing) return;
          if (S.calm) return wave.set(u >= 1 ? 0 : Math.min(1, u + 0.1));
          wave.set(0);
          playing = true;
        },
      ],
    ]);
    S.frame((dt) => {
      if (S.calm) {
        // no movement asked for: with the muscles off the lump is simply shown where it would end up
        if (!squeezing && u !== (tilt > 90 ? 0 : 1)) wave.set(tilt > 90 ? 0 : 1);
        return;
      }
      if (squeezing && playing) {
        wave.set(Math.min(1, u + dt * 0.28));
        playing = u < 1;
      } else if (!squeezing) {
        const slide = Math.cos((tilt * Math.PI) / 180) * 0.22 * dt;
        if ((slide > 0 && u < 1) || (slide < 0 && u > 0)) wave.set(simClamp(u + slide));
      }
    });
  },
};

SIMS["placenta-cord"] = {
  title: "The placenta and the cord",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 28, 20),
      skin = lifeMat(T, 0xb9825f),
      baby = new T.Group(),
      CORD = [
        [1.55, 1.25, 0.2],
        [1.2, 0.5, 0.9],
        [0.9, -0.4, 0.9],
        [0.55, 0.0, 0.55],
        [0.42, 0.22, 0.3],
      ],
      MOTHER = [
        [3.0, -2.2, 0.3],
        [3.05, -0.8, 0.3],
        [2.75, 0.5, 0.3],
        [2.05, 1.45, 0.25],
      ],
      FAR = -40, // the close-up of the wall is built far below, and seen only in the small second view
      marker = lifeMesh(T, new T.SphereGeometry(0.13, 16, 12), new T.MeshBasicMaterial({ color: 0xffe14d }), [0, 0, 0]),
      nearMarker = lifeMesh(T, new T.SphereGeometry(0.16, 16, 12), marker.material, [0, FAR, 0.2]),
      where = S.label("", [-0.6, 3.3, 0], 0.95),
      path = new T.CatmullRomCurve3([...MOTHER, ...CORD, [-0.1, 0.3, 0]].map((p) => new T.Vector3(...p))),
      near = new T.PerspectiveCamera(30, 1, 0.1, 100),
      rnd = simRandom(5),
      cells = bodyDots(S, 36, 0xe23a3a, 0.26),
      crossing = bodyDots(S, 10, 0xffe14d, 0.16),
      leaving = bodyDots(S, 6, 0xb9c0cc, 0.16),
      seeds = Array.from({ length: 52 }, () => [rnd(), rnd()]),
      v = new T.Vector3();
    let u = 0,
      waste = true,
      time = 0;
    // the womb cut open: a thick wall behind, water inside
    const shell = (r, color, opacity) => {
      const m = new T.Mesh(
        new T.SphereGeometry(r, 36, 24, 0, Math.PI),
        lifeMat(T, color, opacity, { side: T.DoubleSide, depthWrite: false }),
      );
      m.rotation.y = Math.PI;
      m.scale.set(1, 1.08, 1);
      scene.add(m);
    };
    shell(2.95, 0xb5606b, 0.9);
    shell(2.7, 0x9fd6f2, 0.35);
    baby.add(
      lifeMesh(T, ball, skin, [-0.35, -1.1, 0], [0.66, 0.68, 0.64]),
      lifeMesh(T, ball, skin, [-0.15, 0.15, 0], [0.72, 0.95, 0.66]),
      lifeMesh(T, new T.CapsuleGeometry(0.2, 0.75, 6, 12), skin, [0.3, -0.45, 0.45], [1, 1, 1]),
      lifeMesh(T, new T.CapsuleGeometry(0.26, 0.8, 6, 12), skin, [0.25, 1.0, 0.3], [1, 1, 1]),
      lifeMesh(T, new T.CapsuleGeometry(0.22, 0.75, 6, 12), skin, [0.75, 0.75, 0.3], [1, 1, 1]),
    );
    baby.children[2].rotation.z = 0.5;
    baby.children[3].rotation.z = 1.2;
    baby.children[4].rotation.z = -0.3;
    baby.position.set(-0.5, -0.2, 0);
    scene.add(
      baby,
      marker,
      nearMarker,
      lifeMesh(T, ball, lifeMat(T, 0x8e2f3f), [1.9, 1.5, 0], [0.42, 1.0, 1.0]),
      simTube(
        T,
        CORD.map(([x, y, z]) => [x - 0.5, y - 0.2, z])
          .concat([[1.55, 1.25, 0.2]])
          .slice(1)
          .reverse(),
        0.09,
        simMat(T, 0xe9d6cc),
      ),
      simTube(T, MOTHER, 0.1, simMat(T, 0xc9343f)),
    );
    scene.children.at(-3).rotation.z = -0.55;
    // the close-up: the mother's blood on the left, the baby's on the right, a thin wall between
    scene.add(
      simShape(T, new T.PlaneGeometry(1.5, 3.2), 0x7a1826, [-0.85, FAR, 0]),
      simShape(T, new T.PlaneGeometry(1.5, 3.2), 0xa5303c, [0.85, FAR, 0]),
      simShape(T, new T.BoxGeometry(0.2, 3.2, 0.3), 0xf3d9c4, [0, FAR, 0]),
    );
    near.position.set(0, FAR, 6);
    near.lookAt(0, FAR, 0);
    S.inset(near, "Up close: mother | wall | baby", [0.02, 0.02, 0.34]);
    S.label("Placenta", [2.6, 2.75, 0], 0.8);
    S.label("Cord", [1.35, -0.75, 0.9], 0.8);
    S.label("Water", [-1.2, 1.9, 0], 0.8);
    camera.position.set(-1.5, 0.6, 10.4);
    S.orbit.target.set(-1.5, 0.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    const place = () => {
      // close-up: blood cells stream down on the mother's side and up on the baby's; small dots cross the wall
      for (let i = 0; i < 36; i++) {
        const [a, b] = seeds[i],
          mother = i < 18,
          along = (((a + time * 0.12) % 1) * 3 - 1.5) * (mother ? -1 : 1);
        cells.put(i, v.set((mother ? -1 : 1) * (0.25 + b * 1.2), FAR + along, 0.15));
      }
      for (let i = 0; i < 10; i++) {
        const [a, b] = seeds[36 + i];
        crossing.put(i, v.set(((a + time * 0.1) % 1) * 2.4 - 1.2, FAR + b * 2.8 - 1.4, 0.25));
      }
      for (let i = 0; i < 6; i++) {
        const [a, b] = seeds[46 + i];
        leaving.put(i, v.set(1.2 - ((a + time * 0.1) % 1) * 2.4, FAR + b * 2.8 - 1.4, 0.25));
      }
      cells.show(36);
      crossing.show(10);
      leaving.show(waste ? 6 : 0);
    };
    const draw = () => {
      // the yellow marker: along the mother's blood, across the wall (seen up close), then down the cord
      const leg = u < 0.35 ? 0 : u < 0.55 ? 1 : u < 0.92 ? 2 : 3,
        onPath = leg === 0 ? simMix(0, 0.3, u / 0.35) : leg === 1 ? 0.3 : simMix(0.3, 1, simSpan(u, 0.55, 1));
      path.getPoint(onPath, marker.position);
      nearMarker.position.x = simMix(-1.1, 1.1, simSpan(u, 0.35, 0.55));
      where.userData.set(["Mother's blood", "Crossing the wall", "Along the cord", "In the baby"][leg]);
      S.say(
        [
          "The baby cannot eat or breathe in the womb. The mother's blood brings food and oxygen (the yellow dot) to the placenta.",
          "In the placenta the two bloods stay apart, with a very thin wall between them. Food and oxygen pass through the wall into the baby's blood.",
          `The baby's blood carries the food and oxygen along the cord.${waste ? " Waste (grey dots) goes back the other way, and the mother's body gets rid of it." : ""}`,
          "The food and oxygen reach the baby, who is growing in warm water. After birth, the place where the cord joined becomes the belly button.",
        ][leg] + (leg === 1 ? " The picture is simple: a real placenta has many tiny branches." : ""),
      );
      place();
    };
    S.slider("Follow the oxygen", [0, 1, 0.42, 0.01], "", (val) => ((u = val), draw()));
    S.toggle("Show waste going back", true, (on) => ((waste = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      place();
    });
  },
};

// the three single-celled swimmers of the hay pond: name, the line under the picture, the names of three parts and where
// they float, and how fast the water seems to pass
const LIFE4_SWIMMERS = [
  {
    name: "Amoeba",
    says: "An amoeba is one cell. She pushes out false feet, flows into them, and wraps them round food. No mouth, no legs: one cell does every job.",
    parts: [
      ["False foot", [2.1, 1.5, 0]],
      ["Nucleus", [-0.3, -0.75, 0]],
      ["Food bubble", [-1.6, 1.5, 0]],
    ],
    pace: 0.15,
  },
  {
    name: "Paramecium",
    says: "A paramecium is one cell, covered in tiny hairs that beat like oars. Food is swept into her mouth groove, and small pumps push extra water out.",
    parts: [
      ["Tiny hairs", [1.6, 1.55, 0]],
      ["Mouth groove", [0.2, -1.5, 0]],
      ["Water pump", [-2.2, 1.45, 0]],
    ],
    pace: 1.6,
  },
  {
    name: "Euglena",
    says: "A euglena is one cell. Her red eyespot helps her find the light, her whip pulls her there, and her green chloroplasts make sugar from sunlight.",
    parts: [
      ["Whip", [2.8, -0.75, 0]],
      ["Red eyespot", [0.7, -1.25, 0]],
      ["Chloroplasts", [-1.3, 1.3, 0]],
    ],
    pace: 0.8,
  },
];
SIMS["pond-swimmers"] = {
  title: "Three swimmers, one cell each",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 24, 16),
      rnd = simRandom(3),
      groups = LIFE4_SWIMMERS.map(() => new T.Group()),
      names = [0, 1, 2].map(() => S.label("", [0, 0, 0], 0.8)),
      specks = bodyDots(S, 40, 0x9fb7d9, 0.12),
      speckAt = Array.from({ length: 40 }, () => [rnd() * 12 - 6, rnd() * 7 - 3.5, rnd() * 3 - 3]),
      v = new T.Vector3();
    let kind = 1,
      speed = S.calm ? 0 : 1,
      phase = 0,
      drift = 0,
      chips = [];
    scene.add(...groups);
    // amoeba: a soft body with five false feet that reach out and pull back in turn
    const jelly = lifeMat(T, 0xa9c4d8, 0.7, { depthWrite: false }),
      feet = [0.4, 1.7, 2.9, 4.1, 5.3].map((a) => lifeMesh(T, ball, jelly, [Math.cos(a), Math.sin(a), 0]));
    groups[0].add(
      lifeMesh(T, ball, jelly, [0, 0, 0], [1.25, 1.05, 0.8]),
      ...feet,
      lifeMesh(T, ball, lifeMat(T, 0x55607a), [-0.3, -0.15, 0.1], [0.36, 0.36, 0.3]),
      lifeMesh(T, ball, lifeMat(T, 0x6fae4f), [-0.75, 0.45, 0.1], [0.22, 0.22, 0.2]),
      lifeMesh(T, ball, lifeMat(T, 0x6fae4f), [0.5, -0.5, 0.1], [0.16, 0.16, 0.15]),
    );
    // paramecium: a slipper with rows of beating hairs, a groove to feed through and two pumps
    const hairMat = simMat(T, 0xe8f1ff),
      hairGeo = new T.CylinderGeometry(0.02, 0.02, 0.3, 5).translate(0, 0.15, 0),
      hairs = [];
    for (let i = 0; i < 44; i++) {
      const a = (i / 44) * Math.PI * 2,
        hair = new T.Mesh(hairGeo, hairMat);
      hair.position.set(Math.cos(a) * 2.15, Math.sin(a) * 0.78, 0);
      hair.userData.out = Math.atan2(Math.sin(a) * 2.15, Math.cos(a) * 0.78) - Math.PI / 2;
      hairs.push(hair);
      groups[1].add(hair);
    }
    const pumps = [-1.3, 1.35].map((x) => lifeMesh(T, ball, lifeMat(T, 0xdff3ff, 0.85), [x, 0.2, 0.35]));
    groups[1].add(
      lifeMesh(T, ball, lifeMat(T, 0xc7d2b0, 0.8, { depthWrite: false }), [0, 0, 0], [2.15, 0.78, 0.6]),
      lifeMesh(T, ball, lifeMat(T, 0x6b7350), [0.25, -0.38, 0.4], [0.75, 0.2, 0.15]),
      lifeMesh(T, ball, lifeMat(T, 0x55607a), [-0.1, 0.1, 0.2], [0.5, 0.3, 0.25]),
      ...pumps,
    );
    // euglena: a green spindle with a red eyespot and a whip at the front
    const whip = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xe8f1ff));
    groups[2].add(
      lifeMesh(T, ball, lifeMat(T, 0x9ccc65, 0.6, { depthWrite: false }), [0, 0, 0], [1.9, 0.6, 0.55]),
      lifeMesh(T, ball, lifeMat(T, 0xe53935), [1.35, 0.12, 0.3], [0.13, 0.13, 0.1]),
      lifeMesh(T, ball, lifeMat(T, 0x55607a), [-0.2, 0, 0.1], [0.3, 0.3, 0.25]),
      ...[-1.2, -0.8, -0.45, 0.15, 0.5, 0.85].map((x, i) =>
        lifeMesh(T, ball, lifeMat(T, 0x2e7d32), [x, i % 2 ? 0.2 : -0.2, 0.15], [0.2, 0.13, 0.1]),
      ),
      whip,
    );
    const glow = new T.Sprite(
      new T.SpriteMaterial({
        map: simFade(T, [
          [0, "rgba(255,240,170,.9)"],
          [1, "rgba(255,240,170,0)"],
        ]),
        depthTest: false,
      }),
    );
    glow.position.set(3.0, 1.9, -1);
    glow.scale.set(3, 3, 1);
    const light = S.label("Light", [2.9, 2.2, 0], 0.7);
    scene.add(glow);
    camera.position.set(0, 0.3, 7);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 16;
    const move = () => {
      feet.forEach((foot, i) => {
        const a = [0.4, 1.7, 2.9, 4.1, 5.3][i],
          reach = 0.95 + 0.55 * Math.sin(phase * 0.6 + i * 1.9);
        foot.position.set(Math.cos(a) * reach, Math.sin(a) * reach * 0.85, 0);
        foot.scale.set(0.62, 0.5, 0.5);
        foot.rotation.z = a;
      });
      hairs.forEach(
        (hair) => (hair.rotation.z = hair.userData.out + 0.7 * Math.sin(phase * 5 - hair.position.x * 2.2)),
      );
      // each pump fills slowly with water, then empties in one squeeze
      pumps.forEach((pump, i) => pump.scale.setScalar(0.08 + 0.2 * ((phase * 0.25 + i * 0.5) % 1)));
      simReshape(
        whip,
        simPipe(
          T,
          Array.from({ length: 9 }, (_, i) => [1.85 + i * 0.2, 0.28 * Math.sin(phase * 4 - i * 0.9) * (i / 8), 0]),
          0.035,
          24,
        ),
      );
      for (let i = 0; i < 40; i++) {
        const [x, y, z] = speckAt[i];
        specks.put(i, v.set(((((x - drift) % 12) + 18) % 12) - 6, y, z));
      }
      specks.show(40);
    };
    const pick = (k) => {
      kind = k;
      groups.forEach((g, i) => (g.visible = i === k));
      LIFE4_SWIMMERS[k].parts.forEach(([name, at], i) => {
        names[i].userData.set(name);
        names[i].position.set(...at);
      });
      glow.visible = light.visible = k === 2;
      elfChosen(chips, k);
      S.say(`${LIFE4_SWIMMERS[k].says} All three are drawn the same size; really the euglena is much the smallest.`);
      move();
    };
    chips = S.buttons(LIFE4_SWIMMERS.map((s, i) => [s.name, () => pick(i)]));
    // a child who asked for less motion steps the movement by hand
    S.slider(S.calm ? "Step the movement" : "Speed", [0, 2, speed, 0.05], "", (val) => {
      speed = val;
      if (S.calm) (phase = val * 3), (drift = val * 2), move();
    });
    pick(1);
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * speed;
      drift += dt * speed * LIFE4_SWIMMERS[kind].pace;
      move();
    });
  },
};

SIMS["drift-or-walk"] = {
  title: "Drift or be carried?",
  run(S) {
    const { T, scene, camera } = S,
      N = 24, // parcels that drift
      START = -4,
      HOP = 0.12, // how far a drifting parcel is knocked in one beat
      STRIDE = 0.011, // how far the motor protein carries its parcel in one beat
      drifters = new T.InstancedMesh(new T.SphereGeometry(0.13, 10, 8), simMat(T, 0x8fb8e8, 0.5), N),
      m = new T.Matrix4(),
      cargo = lifeMesh(T, new T.SphereGeometry(0.3, 18, 12), lifeMat(T, 0xf59e0b), [START, 0, 0]),
      feet = [0, 1].map(() => lifeMesh(T, new T.SphereGeometry(0.09, 10, 8), lifeMat(T, 0xffe14d), [START, -0.62, 0])),
      line = simShape(T, new T.TorusGeometry(1.2, 0.05, 8, 40), 0x7ee081, [0, 0, 0]),
      finish = S.label("Finish", [0, 1.75, 0], 0.8),
      board = mechText(S, [0, 0, 0], 0.011, 3, true);
    let far = 6,
      beats = 0,
      rnd,
      xs,
      ys,
      zs,
      home, // the beat at which each drifting parcel arrived (0 = still on the way)
      carried = 0,
      acc = 0;
    line.rotation.y = Math.PI / 2;
    scene.add(drifters, cargo, ...feet, line, simRod(T, [-4.8, -0.7, 0], [4.8, -0.7, 0], 0.06, simMat(T, 0xc7d2b0)));
    const cell = lifeMesh(
      T,
      new T.CylinderGeometry(1.2, 1.2, 9.6, 32, 1, true),
      lifeMat(T, 0x9fd6f2, 0.16, { side: T.DoubleSide, depthWrite: false }),
      [0, 0, 0],
    );
    cell.rotation.z = Math.PI / 2;
    scene.add(cell);
    S.label("Track", [2.6, -1.25, 0], 0.7);
    S.label("Start", [START, -1.8, 0], 0.8);
    camera.position.set(0, 1.4, 10.6);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const end = () => START + (far / 12) * 8;
    const show = () => {
      for (let i = 0; i < N; i++) drifters.setMatrixAt(i, m.makeTranslation(xs[i], ys[i], zs[i]));
      drifters.instanceMatrix.needsUpdate = true;
      const x = Math.min(end(), START + beats * STRIDE),
        step = (x / 0.3) % 2;
      cargo.position.set(x, -0.2, 0);
      // the two feet take turns: one holds the track while the other swings past
      feet[0].position.set(x + (step < 1 ? step - 0.5 : 1.5 - step) * 0.3, -0.62, 0);
      feet[1].position.set(x - (step < 1 ? step - 0.5 : 1.5 - step) * 0.3, -0.62, 0);
      const done = home.filter(Boolean).sort((a, b) => a - b),
        half = done[N / 2 - 1];
      board.set([
        `Carried: ${carried ? `home in ${carried} beats` : "on the way"}`,
        `Half the drifters: ${half ? `home in ${half} beats` : "not yet"}`,
        `Drifters home: ${done.length} of ${N}`,
      ]);
    };
    const tick = () => {
      beats++;
      for (let i = 0; i < N; i++) {
        if (home[i]) continue;
        xs[i] = Math.max(START - 0.6, xs[i] + (rnd() < 0.5 ? -HOP : HOP));
        ys[i] = simClamp(ys[i] + (rnd() - 0.5) * 0.1, -0.4, 0.9);
        zs[i] = simClamp(zs[i] + (rnd() - 0.5) * 0.1, -0.7, 0.7);
        if (xs[i] >= end()) home[i] = beats;
      }
      if (!carried && START + beats * STRIDE >= end()) carried = beats;
    };
    const race = () => {
      rnd = simRandom(17);
      beats = carried = acc = 0;
      xs = new Float32Array(N).fill(START);
      ys = Float32Array.from({ length: N }, () => rnd() * 1.2 - 0.3);
      zs = Float32Array.from({ length: N }, () => rnd() * 1.4 - 0.7);
      home = new Array(N).fill(0);
      line.position.x = finish.position.x = end();
      S.say(
        far <= 3
          ? "A short way: wandering parcels (blue) get there about as soon as the one a motor protein carries (orange). Drifting is fine across a small cell."
          : "A long way: the carried parcel goes steadily, step after step along the track. The drifters wander back and forth. Twice as far takes a drifter about four times as long.",
      );
      show();
    };
    const run = (n) => {
      for (let i = 0; i < n; i++) tick();
      show();
    };
    S.slider("How far to go", [2, 12, 6, 1], "", (val) => ((far = val), race()));
    S.buttons([
      ["Race again", race],
      ["Let time pass", () => run(300)],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      acc += dt * 240;
      const n = Math.min(12, Math.floor(acc));
      acc -= n;
      if (n) run(n);
    });
  },
};

// how many pairs of chromosomes some living beings have (for the line under the shuffle)
const LIFE4_PAIRS = {
  4: "A fruit fly",
  7: "A pea plant",
  12: "A rice plant",
  19: "A cat",
  20: "A mango tree",
  23: "A person",
};
SIMS["chromosome-shuffle"] = {
  title: "The shuffle: one from every pair",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 23,
      rodGeo = new T.CapsuleGeometry(0.5, 2, 6, 12),
      mats = [simMat(T, 0xb388eb, 0.5), simMat(T, 0x2dd4bf, 0.5)],
      pairs = Array.from({ length: MAX }, () => mats.map((mat) => new T.Mesh(rodGeo, mat))),
      picked = Array.from({ length: MAX }, () => new T.Mesh(rodGeo, mats[0])),
      cell = lifeMesh(
        T,
        new T.SphereGeometry(1, 32, 20),
        lifeMat(T, 0xffe9a8, 0.22, { depthWrite: false }),
        [0, -1.7, -0.3],
      ),
      count = S.label("", [0, 3.2, 0], 0.95),
      seen = new Set();
    let n = 3,
      rnd = simRandom(29),
      choice = [];
    scene.add(cell, ...pairs.flat(), ...picked);
    S.label("Pairs in the parent's cell", [0, 2.45, 0], 0.75);
    S.label("One egg or sperm cell", [0, -3.05, 0], 0.75);
    camera.position.set(0, 0, 10.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const gap = Math.min(1.5, 8.4 / n),
        r = gap * 0.2;
      pairs.forEach((pair, i) => {
        const x = (i - (n - 1) / 2) * gap,
          tall = 0.55 - (i / MAX) * 0.25; // the pairs are numbered from the longest to the shortest
        pair.forEach((rod, side) => {
          rod.visible = i < n;
          rod.position.set(x + (side ? r : -r) * 1.05, 1.2, 0);
          rod.scale.set(r, tall, r);
        });
        picked[i].visible = i < n;
        picked[i].material = mats[choice[i]];
        picked[i].position.set(x * 0.8, -1.7, 0);
        picked[i].scale.set(r, tall, r);
      });
      cell.scale.set(Math.max(1.4, (n * gap * 0.8) / 2 + 0.6), 1.15, 0.6);
      const ways = 2 ** n,
        who = LIFE4_PAIRS[n];
      count.userData.set(`${ways.toLocaleString("en-IN")} different mixes`);
      S.say(
        `${who ? `${who} has ${n} pairs. ` : ""}Each pair has one chromosome from the parent's mother (purple) and one from the father (green). An egg or sperm cell gets one from every pair, by chance. ${
          n <= 4
            ? `You have made ${seen.size} of the ${ways} mixes: press Shuffle to find them all.`
            : "Real cells also swap pieces between the two of a pair, so there are far more mixes still."
        }`,
      );
    };
    const shuffle = () => {
      choice = Array.from({ length: MAX }, () => (rnd() < 0.5 ? 0 : 1));
      seen.add(choice.slice(0, n).join(""));
      draw();
    };
    S.slider("Pairs", [1, MAX, 3, 1], "", (v) => {
      n = v;
      rnd = simRandom(29);
      seen.clear();
      shuffle();
    });
    S.buttons([["Shuffle", shuffle]]);
  },
};

SIMS["rusting-sea"] = {
  title: "The rusting sea",
  run(S) {
    const { T, scene, camera } = S,
      MOUNDS = 8,
      LAYERS = 10,
      waterMat = lifeMat(T, 0x4f9a6a, 0.5, { depthWrite: false }),
      skyMat = new T.MeshBasicMaterial({ color: 0xd9a066, transparent: true, opacity: 0.35, depthWrite: false }),
      green = new T.Color(0x4f9a6a),
      blue = new T.Color(0x2f7fc4),
      haze = new T.Color(0xd9a066),
      clear = new T.Color(0x8fd3ff),
      mounds = Array.from({ length: MOUNDS }, (_, i) => {
        const g = new T.Group(),
          x = -3.7 + i * 1.05;
        g.add(
          lifeMesh(T, new T.SphereGeometry(0.42, 16, 10, 0, 6.3, 0, 1.6), lifeMat(T, 0x8a7a66), [0, 0, 0], [1, 1.5, 1]),
          lifeMesh(
            T,
            new T.SphereGeometry(0.44, 16, 10, 0, 6.3, 0, 0.7),
            lifeMat(T, 0x2e9c5a),
            [0, 0.02, 0],
            [1, 1.5, 1],
          ),
        );
        g.position.set(x, -1.2, i % 2 ? 0.5 : -0.4);
        scene.add(g);
        return g;
      }),
      layers = Array.from({ length: LAYERS }, (_, i) =>
        simShape(T, new T.BoxGeometry(9, 0.11, 2.6), i % 2 ? 0x8e8a86 : 0xb23a2a, [0, -1.25 + i * 0.11, 0]),
      ),
      bubbles = bodyDots(S, 40, 0xffffff, 0.14),
      flakes = bodyDots(S, 40, 0xc8452e, 0.14),
      rnd = simRandom(8),
      seeds = Array.from({ length: 80 }, () => [rnd(), rnd(), rnd()]),
      ironName = S.label("", [-2, 1.1, 0], 0.95),
      airName = S.label("", [1.6, 2.75, 0], 0.95),
      v = new T.Vector3();
    let time = 0,
      microbes = 5,
      clock = 0,
      iron = 1,
      air = 0;
    scene.add(
      ...layers,
      lifeMesh(T, new T.BoxGeometry(9, 3.2, 2.6), waterMat, [0, 0.4, 0]),
      lifeMesh(T, new T.BoxGeometry(9, 1.2, 2.6), skyMat, [0, 2.6, 0]),
      simShape(T, new T.BoxGeometry(9, 0.6, 2.6), 0x5b5148, [0, -1.6, 0]),
    );
    S.label("Oxygen-making microbes", [0, -2.4, 0], 0.95);
    camera.position.set(0, 1.2, 10.6);
    S.orbit.target.set(0, 0.6, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const place = () => {
      // each bubble of oxygen rises from a mound. While iron is left in the water it turns into a flake of rust, which sinks
      const live = Math.round(microbes);
      let b = 0,
        f = 0;
      for (let i = 0; i < 40 && live; i++) {
        const [a, c, d] = seeds[i],
          mound = mounds[i % live].position,
          up = (a + clock * 0.2) % 1,
          rusts = d < iron,
          turn = 0.25 + c * 0.4, // where on the way up this bubble meets iron
          x = mound.x + (c - 0.5) * 0.5;
        if (!rusts) bubbles.put(b++, v.set(x, -0.8 + up * 3.4, mound.z));
        else if (up < turn) bubbles.put(b++, v.set(x, -0.8 + up * 2.6, mound.z));
        else
          flakes.put(
            f++,
            v.set(x + (up - turn) * 0.6, -0.8 + turn * 2.6 - ((up - turn) / (1 - turn)) * (turn * 2.6 + 0.3), mound.z),
          );
      }
      bubbles.show(time > 0 ? b : 0);
      flakes.show(time > 0 ? f : 0);
    };
    const draw = () => {
      const made = (time / 100) * microbes * 0.42; // oxygen made so far: more microbes and more time make more
      iron = simClamp(1 - made);
      air = simClamp(made - 1);
      const rust = 1 - iron;
      mounds.forEach((mound, i) => (mound.visible = i < microbes));
      layers.forEach((layer, i) => (layer.visible = i < Math.round(rust * LAYERS)));
      mounds.forEach((mound) => (mound.position.y = -1.3 + Math.round(rust * LAYERS) * 0.11));
      waterMat.color.copy(green).lerp(blue, rust);
      skyMat.color.copy(haze).lerp(clear, air);
      ironName.userData.set(iron > 0.05 ? "Iron in the sea" : "Iron used up");
      airName.userData.set(air > 0.05 ? "Oxygen in the air" : "Air: no oxygen yet");
      S.say(
        microbes === 0
          ? "No microbes, no oxygen. The young sea stays green with dissolved iron, the way salt stays dissolved."
          : iron > 0.05
            ? `Tiny microbes make oxygen from sunlight and water. Where the oxygen meets the iron, rust forms and sinks. Layer after layer it builds striped rock${rust > 0.3 ? ", like the iron ore of Kudremukh, Sandur and Bailadila" : ""}.`
            : "The iron is used up, so the oxygen now fills the sea and leaks into the air. For many older microbes oxygen was a poison; for others it opened new ways to live. The colours are chosen to help.",
      );
      place();
    };
    S.slider("Time", [0, 100, 30, 1], "", (val) => ((time = val), draw()));
    S.slider("Microbes", [0, MOUNDS, 5, 1], "", (val) => ((microbes = val), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

SIMS["dice-clock"] = {
  title: "The dice clock",
  run(S) {
    const { T, scene, camera } = S,
      SITES = 16,
      STEPS = 60,
      COLOURS = ["#e8663d", "#f2c94c", "#4fb0c6", "#8bc34a"],
      strip = (y) => {
        const sheet = simSheet(T, 8, 0.75, 640, true);
        sheet.mesh.position.set(0, y, 0);
        scene.add(sheet.mesh);
        return sheet;
      },
      lines = [strip(2.0), strip(-2.0)],
      old = strip(0),
      forks = [simArrow(S, 0xcfd8ea, 0.06), simArrow(S, 0xcfd8ea, 0.06)],
      score = S.label("", [0, 3.45, 0], 0.95);
    let time = 20,
      seed = 41,
      start = [],
      history = [];
    S.label("Shared ancestor, long ago", [0, 0.75, 0], 0.8);
    S.label("One line today", [0, 2.75, 0], 0.8);
    S.label("Sister line today", [0, -2.75, 0], 0.8);
    forks[0].set(-3.4, 0.5, 0, 0, 1.05, 0);
    forks[1].set(3.4, -0.5, 0, 0, -1.05, 0);
    camera.position.set(0, 0.2, 10.4);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const paint = (sheet, letters, other) => {
      const { g, W, H } = sheet,
        w = W / SITES;
      g.clearRect(0, 0, W, H);
      letters.forEach((letter, i) => {
        g.fillStyle = COLOURS[letter];
        g.fillRect(i * w + 3, 8, w - 6, H - 16);
        g.fillStyle = "#10182c";
        g.font = "700 30px sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText("ACGT"[letter], i * w + w / 2, H / 2 + 2);
        if (other && other[i] !== letter) {
          g.strokeStyle = "#fff";
          g.lineWidth = 5;
          g.strokeRect(i * w + 3, 8, w - 6, H - 16);
        }
      });
      sheet.done();
    };
    // roll the dice for every step of both lines once, so sliding back and forth through time tells the same story
    const roll = () => {
      const rnd = simRandom(seed * 7919);
      start = Array.from({ length: SITES }, () => Math.floor(rnd() * 4));
      history = [0, 1].map(() =>
        Array.from({ length: STEPS }, () =>
          rnd() < 0.12 ? [Math.floor(rnd() * SITES), 1 + Math.floor(rnd() * 3)] : null,
        ),
      );
    };
    const draw = () => {
      let changes = 0;
      const now = history.map((events) => {
        const letters = [...start];
        events.slice(0, time).forEach((e) => e && ((letters[e[0]] = (letters[e[0]] + e[1]) % 4), changes++));
        return letters;
      });
      paint(old, start);
      paint(lines[0], now[0], now[1]);
      paint(lines[1], now[1], now[0]);
      const differ = now[0].filter((letter, i) => letter !== now[1][i]).length;
      score.userData.set(`${differ} of ${SITES} letters differ`);
      S.say(
        time === 0
          ? "Two lines have just split from one ancestor. Their DNA letters are still the same. Slide time forward."
          : `Now and then, by chance, a letter is miscopied (white boxes show where the two lines differ). More time, more differences, so the count works like a clock. ${
              changes > differ
                ? `But ${changes} changes happened and only ${differ} show: some hit the same spot. That is why the answer comes as a range.`
                : "Roll again: chance gives a slightly different count each time, so the answer comes as a range."
            }`,
      );
    };
    roll();
    S.slider("Time since the split", [0, STEPS, 20, 1], "", (v) => ((time = v), draw()));
    S.buttons([["Roll again", () => ((seed += 7), roll(), draw())]]);
  },
};

SIMS["octopus-squeeze"] = {
  title: "An octopus through a hole",
  run(S) {
    const { T, scene, camera } = S,
      BEAK = 0.22, // half the width of the beak, the only hard part
      ball = new T.SphereGeometry(1, 18, 12),
      skin = lifeMat(T, 0xc65b4a),
      // the body as a chain of soft blobs along her length: [how far back from the arm tips, how wide, how far off the middle line (arms only), angle round the line]
      blobs = [],
      beak = lifeMesh(T, new T.ConeGeometry(BEAK, 0.34, 12), lifeMat(T, 0x2a1b14), [0, 0, 0]),
      eyes = [1, -1].map((side) => ({ side, mesh: lifeMesh(T, ball, lifeMat(T, 0xfff6d8), [0, 0, 0]) })),
      wallMat = lifeMat(T, 0x8fa3b8, 0.5, { side: T.DoubleSide, depthWrite: false }),
      wall = new T.Mesh(new T.BufferGeometry(), wallMat),
      ring = new T.Mesh(new T.TorusGeometry(BEAK, 0.025, 8, 24), new T.MeshBasicMaterial({ color: 0xffe14d })),
      verdict = S.label("", [0, 2.7, 0], 0.95);
    let hole = 0.5,
      push = 0.3;
    for (let arm = 0; arm < 8; arm++)
      for (let k = 0; k < 9; k++)
        blobs.push({
          back: k * 0.22,
          r: 0.08 + k * 0.009,
          off: 0.3 - (k > 6 ? (k - 6) * 0.06 : 0),
          a: (arm / 8) * Math.PI * 2,
        });
    [
      [2.1, 0.4],
      [2.45, 0.5],
      [2.9, 0.68],
      [3.3, 0.76],
      [3.7, 0.62],
    ].forEach(([back, r]) => blobs.push({ back, r, off: 0, a: 0 }));
    blobs.forEach((blob) => scene.add((blob.mesh = lifeMesh(T, ball, skin, [0, 0, 0]))));
    ring.rotation.y = wall.rotation.y = Math.PI / 2;
    scene.add(beak, wall, ring, eyes[0].mesh, eyes[1].mesh);
    beak.rotation.z = -Math.PI / 2;
    S.label("Yellow ring: beak", [0, -2.5, 0], 0.9);
    camera.position.set(2.2, 1.8, 9.9);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const fits = hole >= BEAK,
        // she starts on the left with her arm tips at the wall, and at 1 she is all the way through. The beak (2 back
        // from the arm tips) stops her when the hole is smaller than it
        reach = Math.min(push, fits ? 1 : 0.5) * 4.6 - 0.3,
        near = (x) => 1 - simEase(Math.abs(x), 0.15, 1.1), // 1 at the wall, 0 well away from it
        squeeze = (x, r) => simMix(1, Math.min(1, hole / r), near(x));
      simReshape(wall, new T.RingGeometry(hole, 3.2, 40));
      blobs.forEach(({ mesh, back, r, off, a }) => {
        const x = reach - back,
          // everything must fit through the hole together: arms close up to the middle line, and each blob thins and stretches
          bundle = simMix(1, Math.min(1, hole / (off + r)), near(x)),
          thin = off ? Math.max(0.35, bundle) : squeeze(x, r);
        mesh.position.set(x, Math.sin(a) * off * bundle, Math.cos(a) * off * bundle);
        mesh.scale.set(r / Math.max(thin, 0.5), r * thin, r * thin);
      });
      beak.position.set(reach - 2.0, 0, 0);
      eyes.forEach(({ side, mesh }) => {
        const x = reach - 2.45,
          s = squeeze(x, 0.5);
        mesh.position.set(x, 0.38 * s, side * 0.34 * s);
        mesh.scale.setScalar(0.11);
      });
      const stuck = !fits && push > 0.5;
      verdict.userData.set(
        stuck ? "Stopped at her beak" : push >= 0.99 ? "She is through!" : fits ? "She fits" : "Too small for her beak",
      );
      S.say(
        stuck
          ? "Her arms slip through, but her beak cannot: it is the one hard part of her body, and it will not squash. The yellow ring shows its size."
          : fits
            ? "An octopus has no bones. Her soft body thins and stretches to pass any hole wider than her beak (yellow ring), the one hard part she has."
            : "This hole is narrower than her beak (yellow ring). Push her through and see where she stops.",
      );
    };
    S.slider("Push her through", [0, 1, 0.3, 0.01], "", (v) => ((push = v), draw()));
    S.slider("Hole size", [0.12, 1.2, 0.5, 0.02], "", (v) => ((hole = v), draw()));
  },
};

SIMS["worm-water-skeleton"] = {
  title: "An earthworm's water skeleton",
  run(S) {
    const { T, scene, camera } = S,
      SEG = 8,
      LONG = 0.28, // a ring at rest: this long…
      WIDE = 0.5, // …and this wide (half-width). Each ring holds the same water whatever its shape
      rings = Array.from({ length: SEG }, (_, i) =>
        lifeMesh(T, new T.SphereGeometry(1, 20, 14), lifeMat(T, i === SEG - 1 ? 0xd9907f : 0xc9776a), [0, 0, 0]),
      ),
      bristles = rings.map(() => lifeMesh(T, new T.ConeGeometry(0.05, 0.22, 6), lifeMat(T, 0xf4e6d0), [0, 0, 0])),
      marks = Array.from({ length: 12 }, () => simShape(T, new T.BoxGeometry(0.3, 0.03, 0.12), 0x6b7f4d, [0, 0, 0])),
      head = S.label("Head", [0, 0.75, 0], 0.8),
      note = S.label("", [0, 2.1, 0], 1.15);
    let squeeze = 0,
      wave = 0,
      crawling = false,
      alone = false,
      travelled = 0,
      lens = new Array(SEG).fill(LONG);
    scene.add(...rings, ...bristles, ...marks, simShape(T, new T.BoxGeometry(11, 0.3, 3), 0x4a3a2a, [0, -0.78, 0]));
    camera.position.set(0, 1.1, 9.5);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const centres = (l) => {
      let x = 0;
      return l.map((len) => (x += len) - len / 2);
    };
    const draw = () => {
      const before = centres(lens),
        next = crawling
          ? lens.map((_, i) => 0.3 + 0.5 * (0.5 + 0.5 * Math.sin(wave * Math.PI * 4 - (SEG - 1 - i) * 0.8)))
          : lens.map(() => LONG / (1 - squeeze * 0.5) ** 2),
        after = centres(next),
        grip = next.indexOf(Math.min(...next)); // the fattest ring holds the soil; the rest of the body moves past it
      if (crawling) travelled += before[grip] - after[grip];
      lens = next;
      const mid = after[SEG - 1] / 2 + lens[SEG - 1] / 4;
      rings.forEach((ring, i) => {
        const r = WIDE * Math.sqrt(LONG / lens[i]), // same water in every shape: thinner means longer
          fat = crawling && lens[i] < 0.42;
        ring.position.set(after[i] - mid, r - 0.62, 0);
        ring.scale.set(lens[i] * 0.56, r, r);
        bristles[i].visible = fat;
        bristles[i].position.set(after[i] - mid, -0.6, 0.15);
        bristles[i].rotation.z = Math.PI;
      });
      marks.forEach((mark, i) =>
        mark.position.set(((((i * 0.9 - travelled) % 10.8) + 10.8) % 10.8) - 5.4, -0.62, i % 2 ? 0.9 : -0.9),
      );
      head.position.x = after[SEG - 1] - mid;
      note.userData.set(
        crawling
          ? "Thin rings reach, fat grip"
          : squeeze > 0.95
            ? "Half as wide, 4 times longer"
            : "Same water, new shape",
      );
      S.say(
        crawling
          ? "A wave of squeezing runs from head to tail. Thin rings reach forward; fat rings grip the soil with tiny bristles. So the earthworm moves ahead with no bones at all."
          : squeeze < 0.05
            ? "An earthworm has no bones. Each ring of her body is a bag of water wrapped in muscle. Here the long muscles pull, so every ring is short and fat."
            : "Ring muscles squeeze. Water cannot be squashed smaller, so each ring must get longer as it gets thinner. Water is her skeleton. Only eight rings are drawn: she has many more.",
      );
    };
    S.slider("Ring muscles squeeze", [0, 1, 0.4, 0.05], "", (v) => ((squeeze = v), (crawling = false), draw()));
    const crawl = S.slider("Crawl", [0, 1, 0, 0.01], "", (v) => ((wave = v), (crawling = v > 0 || alone), draw()));
    if (!S.calm) S.toggle("Crawl by herself", false, (on) => ((alone = on), on && ((crawling = true), draw())));
    S.frame((dt) => alone && crawl.set((wave + dt * 0.12) % 1));
  },
};

SIMS["compound-eye"] = {
  title: "A fly's eye view",
  run(S) {
    const { T, scene, camera } = S,
      W = 256,
      H = 192,
      src = document.createElement("canvas"),
      sheet = simSheet(T, 7.2, 5.4, 512, true),
      eye = lifeMesh(T, new T.BufferGeometry(), simMat(T, 0x8a3b2a, 0.35, { flatShading: true }), [-3.3, -2.3, 1.2]);
    let facets = 14,
      ours = false;
    src.width = W;
    src.height = H;
    // the garden a fly looks at: sky, grass, a hibiscus, a small yellow flower and a butterfly
    const g = src.getContext("2d", { willReadFrequently: true }),
      blob = (x, y, rx, ry, colour) => {
        g.fillStyle = colour;
        g.beginPath();
        g.ellipse(x, y, rx, ry, 0, 0, 7);
        g.fill();
      },
      sky = g.createLinearGradient(0, 0, 0, 130);
    sky.addColorStop(0, "#5aa7e6");
    sky.addColorStop(1, "#cfe9fb");
    g.fillStyle = sky;
    g.fillRect(0, 0, W, H);
    g.fillStyle = "#4c9a4a";
    g.fillRect(0, 128, W, 64);
    blob(215, 30, 16, 16, "#ffe680");
    g.fillStyle = "#2f6b2f";
    g.fillRect(96, 100, 6, 80);
    blob(125, 140, 22, 9, "#2f7d32");
    for (let k = 0; k < 5; k++) blob(99 + Math.cos(k * 1.257) * 30, 78 + Math.sin(k * 1.257) * 30, 24, 24, "#d81e2c");
    blob(99, 78, 11, 11, "#ffd23c");
    g.fillStyle = "#2f6b2f";
    g.fillRect(196, 132, 3, 44);
    blob(197, 128, 12, 12, "#f6c21c");
    blob(197, 128, 4, 4, "#7a4a12");
    blob(170, 62, 9, 12, "#f08a1c");
    blob(186, 62, 9, 12, "#f08a1c");
    blob(178, 62, 2, 9, "#2a1b14");
    const data = g.getImageData(0, 0, W, H).data;
    sheet.mesh.position.set(0.4, 0.4, 0);
    scene.add(sheet.mesh, eye);
    S.label("One eye", [-3.3, -3.25, 1.2], 0.7);
    camera.position.set(0, 0, 9.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    const draw = () => {
      const p = sheet.g,
        R = sheet.W / (facets * Math.sqrt(3)), // each facet is a six-sided window; `facets` of them fit across
        dx = R * Math.sqrt(3);
      p.clearRect(0, 0, sheet.W, sheet.H);
      if (ours) p.drawImage(src, 0, 0, sheet.W, sheet.H);
      else
        for (let row = 0, cy = 0; cy < sheet.H + R; row++, cy = row * R * 1.5)
          for (let cx = row % 2 ? dx / 2 : 0; cx < sheet.W + dx; cx += dx) {
            // one facet sees one patch of the world as a single dot of colour: the mix of what lies in front of it
            let red = 0,
              green = 0,
              blue = 0;
            for (let k = 0; k < 7; k++) {
              const sx = simClamp(Math.round((cx + (k ? Math.cos(k) * R * 0.6 : 0)) / 2), 0, W - 1),
                sy = simClamp(Math.round((cy + (k ? Math.sin(k) * R * 0.6 : 0)) / 2), 0, H - 1),
                at = (sy * W + sx) * 4;
              red += data[at];
              green += data[at + 1];
              blue += data[at + 2];
            }
            p.fillStyle = `rgb(${Math.round(red / 7)},${Math.round(green / 7)},${Math.round(blue / 7)})`;
            p.beginPath();
            for (let k = 0; k < 6; k++)
              p.lineTo(cx + Math.sin((k * Math.PI) / 3) * R, cy + Math.cos((k * Math.PI) / 3) * R);
            p.closePath();
            p.fill();
            p.strokeStyle = "rgba(10,14,30,.35)";
            p.lineWidth = 1;
            p.stroke();
          }
      sheet.done();
      simReshape(eye, new T.SphereGeometry(0.85, Math.round(facets / 2) + 2, Math.round(facets / 4) + 2));
      S.say(
        ours
          ? "This is the garden as a person's eye shows it: one lens, and a very fine picture. Switch back to the fly's view."
          : facets < 20
            ? "Each six-sided facet of the eye catches one dot of colour. With few facets the hibiscus is only a red smudge."
            : "More facets, finer picture. A housefly has thousands of facets in each eye. Her picture is still coarser than ours, but she notices movement very quickly. This is only a rough idea: nobody knows just how the world looks to a fly.",
      );
    };
    S.slider("Facets across", [6, 64, 14, 2], "", (v) => ((facets = v), draw()));
    S.toggle("A person's view", false, (on) => ((ours = on), draw()));
  },
};

// bodies to cut: how to say each one's result, and every how many degrees a cut gives matching halves (0: never)
const LIFE4_BODIES = [
  {
    name: "Starfish",
    every: 36,
    yes: "The halves match. A starfish can be cut five ways like this: her body is arranged round a middle, like a wheel. (A real one has a small sieve plate off to one side, so she is not quite perfect.)",
  },
  {
    name: "Jellyfish",
    every: 45,
    yes: "The halves match. This jellyfish matches in four ways: her body is arranged round a middle, with no left or right.",
  },
  {
    name: "Gecko",
    every: 180,
    yes: "The halves match: a left side and a right side. This is the only cut that works. Bodies like this have a head end that goes first.",
  },
  {
    name: "Snail",
    every: 0,
    yes: "",
  },
];
SIMS["cut-the-body"] = {
  title: "Cut the body: do the halves match?",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 20, 14),
      ghostMat = new T.MeshBasicMaterial({
        color: 0xffffff,
        transparent: true,
        opacity: 0.38,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      // each body is built twice: once in colour, once as a white ghost to flip over the cut
      build = (kind, mat) => {
        const g = new T.Group(),
          add = (geo, color, at, scale, turn = 0, into = g) => {
            const m = lifeMesh(T, geo, mat(color), at, scale);
            m.rotation.y = turn;
            into.add(m);
          };
        if (kind === 0) {
          add(ball, 0xe8663d, [0, 0.2, 0], [0.6, 0.24, 0.6]);
          for (let k = 0; k < 5; k++) {
            const arm = new T.Group();
            arm.rotation.y = (k * Math.PI * 2) / 5;
            add(ball, 0xe8663d, [1.15, 0.16, 0], [1.1, 0.17, 0.32], 0, arm);
            g.add(arm);
          }
        } else if (kind === 1) {
          add(new T.SphereGeometry(1.5, 28, 12, 0, 6.3, 0, 1.58), 0x9fd6f2, [0, 0, 0], [1, 0.55, 1]);
          for (let k = 0; k < 8; k++) {
            const a = (k * Math.PI) / 4;
            add(
              new T.CylinderGeometry(0.05, 0.03, 1.1, 6),
              0xdff3ff,
              [Math.cos(a) * 1.42, -0.55, -Math.sin(a) * 1.42],
              [1, 1, 1],
            );
            if (k % 2)
              add(
                new T.TorusGeometry(0.28, 0.07, 8, 18).rotateX(Math.PI / 2),
                0xd98ac9,
                [Math.cos(a) * 0.7, 0.72, -Math.sin(a) * 0.7],
                [1, 1, 1],
              );
          }
        } else if (kind === 2) {
          add(ball, 0x8fae5a, [0, 0.22, 0], [1.1, 0.22, 0.38]);
          add(ball, 0x8fae5a, [1.35, 0.24, 0], [0.42, 0.2, 0.34]);
          add(new T.ConeGeometry(0.26, 1.7, 12).rotateZ(Math.PI / 2), 0x8fae5a, [-1.8, 0.2, 0], [1, 0.7, 1]);
          for (const x of [0.7, -0.7])
            for (const side of [1, -1]) add(ball, 0x7a9a4a, [x, 0.12, side * 0.6], [0.13, 0.1, 0.42], side * 0.4);
        } else {
          add(ball, 0xc9b28a, [0, 0.14, 0], [1.4, 0.15, 0.42]);
          for (const side of [1, -1])
            add(new T.CylinderGeometry(0.035, 0.035, 0.5, 6), 0xc9b28a, [1.2, 0.4, side * 0.16], [1, 1, 1]);
          // the shell coils to one side
          for (let k = 2; k < 15; k++) {
            const a = k * 0.75,
              r = 0.11 + k * 0.016;
            add(
              ball,
              k % 2 ? 0xa86a3a : 0xc98a4a,
              [-0.25 + Math.cos(a) * k * 0.05, 0.45, 0.1 + Math.sin(a) * k * 0.05],
              [r, r, r],
            );
          }
        }
        return g;
      },
      colours = {},
      solid = (color) => (colours[color] ||= lifeMat(T, color, color === 0x9fd6f2 ? 0.75 : 1)),
      real = LIFE4_BODIES.map((_, i) => build(i, solid)),
      ghosts = LIFE4_BODIES.map((_, i) => build(i, () => ghostMat)),
      pivot = new T.Group(),
      flip = new T.Group(),
      unturn = new T.Group(),
      cut = simShape(T, new T.PlaneGeometry(7.4, 2.6), 0xffe14d, [0, 0.3, 0], {
        transparent: true,
        opacity: 0.3,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      verdict = S.label("", [0, 3.3, 0], 1.05);
    let kind = 0,
      angle = 0,
      chips = [];
    flip.scale.z = -1;
    unturn.add(...ghosts);
    unturn.scale.setScalar(1.03);
    flip.add(unturn);
    pivot.add(flip);
    scene.add(...real, pivot, cut);
    camera.position.set(0, 7.4, 5.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    const draw = () => {
      const { every, yes, name } = LIFE4_BODIES[kind],
        turn = (angle * Math.PI) / 180,
        off = every ? Math.min(angle % every, every - (angle % every)) : 99,
        match = off < 1.6;
      real.forEach((g, i) => (g.visible = ghosts[i].visible = i === kind));
      cut.rotation.y = pivot.rotation.y = turn;
      unturn.rotation.y = -turn;
      verdict.userData.set(match ? "The halves match" : "No match here");
      elfChosen(chips, kind);
      S.say(
        match
          ? yes
          : every
            ? `The white ghost is the ${name.toLowerCase()} flipped over the yellow cut. Here the ghost does not sit on her body, so the two halves are not alike. Turn the cut to find where they match.`
            : "A snail begins life with two matching sides, but her shell coils to one side. Turn the cut all the way round: the ghost never sits on her body.",
      );
    };
    chips = S.buttons(LIFE4_BODIES.map((b, i) => [b.name, () => ((kind = i), draw())]));
    S.slider("Turn the cut", [0, 180, 18, 3], "°", (v) => ((angle = v), draw()));
  },
};

SIMS["shark-electric"] = {
  title: "A shark's electric sense",
  run(S) {
    const { T, scene, camera } = S,
      FISH = [2.4, -0.4, 0],
      ball = new T.SphereGeometry(1, 24, 16),
      grey = lifeMat(T, 0x7d8fa3),
      shark = new T.Group(),
      sandMat = lifeMat(T, 0xd9c48f, 1, { transparent: true }),
      fish = lifeMesh(T, ball, lifeMat(T, 0x8a6f4a), FISH, [0.55, 0.1, 0.4]),
      wires = new T.Group(),
      pores = [-0.18, 0, 0.18].map((z) =>
        lifeMesh(T, ball, new T.MeshBasicMaterial({ color: 0xffe14d }), [1.72, -0.12, z], [0.06, 0.06, 0.06]),
      ),
      board = mechText(S, [0, 0, 0], 0.011, 1, true);
    let x = -3.2,
      seeThrough = false,
      battery = false;
    shark.add(
      lifeMesh(T, ball, grey, [0, 0, 0], [1.9, 0.42, 0.4]),
      lifeMesh(T, new T.ConeGeometry(0.3, 0.8, 4).rotateZ(-0.5), grey, [-0.1, 0.6, 0], [1, 1, 0.25]),
      lifeMesh(T, new T.ConeGeometry(0.42, 1.1, 4).rotateZ(0.9), grey, [-2.0, 0.35, 0], [1, 1, 0.2]),
      lifeMesh(T, new T.ConeGeometry(0.3, 0.7, 4).rotateZ(2.4), grey, [-1.95, -0.2, 0], [1, 1, 0.2]),
      lifeMesh(T, new T.ConeGeometry(0.28, 0.9, 4).rotateX(2.0), grey, [0.5, -0.25, 0.45], [1, 1, 1]),
      lifeMesh(T, new T.ConeGeometry(0.28, 0.9, 4).rotateX(-2.0), grey, [0.5, -0.25, -0.45], [1, 1, 1]),
      lifeMesh(T, ball, lifeMat(T, 0x10182c), [1.35, 0.12, 0.3], [0.06, 0.06, 0.04]),
      ...pores,
    );
    wires.add(
      simShape(T, new T.BoxGeometry(0.12, 0.12, 0.12), 0xe8663d, [FISH[0] - 0.3, FISH[1], 0]),
      simShape(T, new T.BoxGeometry(0.12, 0.12, 0.12), 0x4fb0c6, [FISH[0] + 0.3, FISH[1], 0]),
      simRod(T, [FISH[0] - 0.3, FISH[1], 0], [FISH[0] - 0.3, -1.1, 0], 0.025, simMat(T, 0x333a4a)),
      simRod(T, [FISH[0] + 0.3, FISH[1], 0], [FISH[0] + 0.3, -1.1, 0], 0.025, simMat(T, 0x333a4a)),
    );
    // the field round the hidden fish, drawn as loops that leave one end and come back to the other (far stronger than life)
    [0.9, 1.5, 2.3, 3.3].forEach((R, i) =>
      [0, 1].forEach((turned) => {
        const loop = simTube(
          T,
          Array.from({ length: 25 }, (_, k) => {
            const a = (k / 24) * Math.PI,
              out = R * Math.sin(a) ** 3;
            return [
              FISH[0] + R * Math.sin(a) ** 2 * Math.cos(a),
              FISH[1] + (turned ? 0.6 : 1) * out,
              turned ? 0.8 * out : 0,
            ];
          }),
          0.022,
          new T.MeshBasicMaterial({ color: 0x9be7ff, transparent: true, opacity: 0.85 - i * 0.2 }),
          48,
        );
        scene.add(loop);
      }),
    );
    scene.add(shark, fish, wires, lifeMesh(T, new T.BoxGeometry(11, 1.2, 4), sandMat, [0, -0.6, 0]));
    S.label("Sand", [-3.6, -0.75, 2], 0.8);
    const hidden = S.label("", [FISH[0], -1.6, 2], 0.8);
    camera.position.set(0, 2.2, 10.4);
    S.orbit.target.set(0, 0.6, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const snout = x + 1.75,
        far = Math.hypot(snout - FISH[0], 1.05 - FISH[1]),
        bars = simClamp(Math.round(8 * (1.5 / far) ** 3), 0, 8), // this kind of field fades with the cube of the distance
        feels = bars >= 3;
      shark.position.set(x, 1.05, 0);
      shark.rotation.z = feels ? -0.32 : 0;
      pores.forEach((pore) => pore.scale.setScalar(feels ? 0.09 : 0.04));
      sandMat.opacity = seeThrough ? 0.35 : 1;
      sandMat.depthWrite = !seeThrough;
      fish.visible = !battery;
      wires.visible = battery;
      hidden.userData.set(battery ? "Two buried wires" : "A flatfish, buried");
      board.set([`Signal at her snout: ${"▮".repeat(bars)}${"▯".repeat(8 - bars)}`]);
      S.say(
        feels
          ? battery
            ? "No fish, no smell, only two wires giving the same faint electricity, and she still turns to bite at the spot. Adrianus Kalmijn tried this in 1971. It showed that the sense is electric."
            : "Now the jelly-filled pores on her snout (yellow) feel the field. She turns to the exact spot, though she cannot see the fish under the sand."
          : `Every living body in sea water makes a faint electric field (blue loops). The shark is still too far to feel ${battery ? "the wires" : "this flatfish"}: twice as far away, the field is about eight times fainter. The loops are drawn far stronger than the real field.`,
      );
    };
    S.slider("Move the shark", [-3.4, 0.8, -3.2, 0.1], "", (v) => ((x = v), draw()));
    S.toggle("See under the sand", false, (on) => ((seeThrough = on), draw()));
    S.toggle("Swap the fish for wires", false, (on) => ((battery = on), draw()));
  },
};
