/* 3D scenes about air and about symmetry (lists: app/content/3d_sims/batch01.md "air.air-around-us" and batch07.md
   "patterns-symmetry.symmetry-in-nature", plus ideas from their lessons). Engine and the way a scene is written:
   12-sim-engine.js. Shared pieces: 12-sims-00-shared.js; name tags and the lifted view: life4Name and life4Lift
   (12-sims-life4.js). Every thing in a picture has a name tag, and the words under the picture are two short sentences. */

// the view for a scene: where the camera stands and looks, with the picture lifted into the top of the view so that the
// words panel does not cover it. Call it before making name tags with nxTag
const nxView = (S, pos, target, min, max) => {
  S.camera.position.set(...pos);
  S.orbit.target.set(...target);
  S.orbit.minDistance = min;
  S.orbit.maxDistance = max;
  life4Lift(S);
};
// a name tag sized for the lifted view (use it after nxView)
const nxTag = (S, text, at, h = 0.68) =>
  S.label(text, at, h * Math.max(1, text.length / 12.5) * (S.camera.position.distanceTo(S.orbit.target) / 10.5));
// a flat picture drawn in code, as a thing in the scene: gives { mesh, g, W, H, done } (see simSheet)
const nxPlane = (S, w, h, px, [x, y, z], opacity = 1) => {
  const sheet = simSheet(S.T, w, h, px, true);
  sheet.mesh.position.set(x, y, z);
  sheet.mesh.material.opacity = opacity;
  S.scene.add(sheet.mesh);
  return sheet;
};

/* ---------- The full glass of chana ---------- */
const NX_GRAINS = [
  { name: "Chana", r: 0.4, color: [0.11, 0.55, 0.52] },
  { name: "Moong", r: 0.27, color: [0.25, 0.5, 0.42] },
  { name: "Mustard", r: 0.17, color: [0.09, 0.6, 0.34] },
];
SIMS["chana-glass"] = {
  title: "The full glass of chana",
  run(S) {
    const { T, scene } = S,
      R = 1.9,
      H = 3.6,
      grains = new T.InstancedMesh(new T.SphereGeometry(1, 12, 8), simMat(T, 0xffffff, 0.6), 1600),
      airDots = new T.InstancedMesh(
        new T.SphereGeometry(0.07, 8, 6),
        new T.MeshBasicMaterial({ color: 0xcdeeff }),
        260,
      ),
      water = simShape(T, new T.CylinderGeometry(R - 0.04, R - 0.04, 1, 40), 0x2f86e0, [0, 0, 0], {
        transparent: true,
        opacity: 0.45,
      }),
      bubbles = new T.InstancedMesh(
        new T.SphereGeometry(0.11, 10, 8),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85 }),
        14,
      ),
      stream = simShape(T, new T.CylinderGeometry(0.07, 0.07, 1, 8), 0x5aa8f0, [0, 0, 0]),
      jug = simShape(T, new T.CylinderGeometry(0.5, 0.4, 0.9, 20), 0xc9962b, [0.2, H + 1.45, 0]),
      m = new T.Matrix4(),
      col = new T.Color(),
      rnd = simRandom(5),
      spots = [];
    let fill = 35,
      kind = 0,
      level = 0,
      pts = [],
      showAir = true;
    jug.rotation.z = 0.25;
    scene.add(
      grains,
      airDots,
      water,
      bubbles,
      stream,
      simShape(T, new T.CylinderGeometry(R, R, H, 40, 1, true), 0x9fd6ff, [0, H / 2, 0], {
        transparent: true,
        opacity: 0.16,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(R + 0.1, R + 0.1, 0.12, 40), 0x7fb8e0, [0, -0.06, 0]),
      simShape(T, new T.CylinderGeometry(7, 7, 0.1, 48), 0x24365c, [0, -0.17, 0]),
    );
    scene.add(jug);
    nxView(S, [0, 5.2, 10.6], [0, 2.9, 0], 6, 16);
    const tags = {
      glass: nxTag(S, "Glass", [R + 1.1, 0.9, 0]),
      grain: nxTag(S, "Chana", [R + 1.2, 2.1, 0]),
      water: nxTag(S, "Water", [-R - 1.1, 0.5, 0]),
      air: nxTag(S, "Air in gaps", [R + 1.5, 3.3, 0]),
      jug: nxTag(S, "Jug", [1.9, H + 2.2, 0]),
      bubbles: nxTag(S, "Bubbles", [-R - 1.4, H + 0.9, 0]),
    };
    const pack = () => {
      const g = NX_GRAINS[kind],
        d = g.r * 2.1,
        dz = d * 0.8165;
      pts = [];
      for (let layer = 0; g.r + layer * dz <= H - g.r + 0.01; layer++)
        for (let j = -12; j <= 12; j++)
          for (let i = -12; i <= 12; i++) {
            const x = (i + (j & 1 ? 0.5 : 0) + (layer & 1 ? 0.5 : 0)) * d,
              z = (j * 0.866 + (layer & 1 ? 0.2887 : 0)) * d;
            if (Math.hypot(x, z) <= R - g.r * 1.02)
              pts.push([x + (rnd() - 0.5) * g.r * 0.06, g.r + layer * dz, z + (rnd() - 0.5) * g.r * 0.06]);
          }
      pts.forEach(([x, y, z], i) => {
        grains.setMatrixAt(i, m.makeScale(g.r, g.r, g.r).setPosition(x, y, z));
        grains.setColorAt(i, col.setHSL(g.color[0], g.color[1], g.color[2] + (rnd() - 0.5) * 0.08));
      });
      grains.count = pts.length;
      grains.instanceMatrix.needsUpdate = grains.instanceColor.needsUpdate = true;
      // little pale dots in the gaps, to show where the air is
      spots.length = 0;
      for (let tries = 0; spots.length < 260 && tries < 6000; tries++) {
        const a = rnd() * 6.283,
          rr = Math.sqrt(rnd()) * (R - 0.15),
          p = [Math.cos(a) * rr, 0.1 + rnd() * (H - 0.2), Math.sin(a) * rr];
        if (pts.every((q) => Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) > g.r + 0.09)) spots.push(p);
      }
      tags.grain.userData.set(g.name);
    };
    const draw = () => {
      level = (fill / 100) * H;
      water.visible = fill > 0;
      water.scale.y = Math.max(level, 0.001);
      water.position.y = level / 2;
      spots.forEach(([x, y, z], i) =>
        airDots.setMatrixAt(i, m.makeScale(1, 1, 1).setPosition(x, y > level && showAir ? y : -50, z)),
      );
      airDots.count = spots.length;
      airDots.instanceMatrix.needsUpdate = true;
      const pouring = fill > 0 && fill < 100;
      stream.visible = jug.visible = tags.jug.visible = pouring;
      stream.scale.y = H + 1.0 - level;
      stream.position.set(-0.1, level + (H + 1.0 - level) / 2, 0);
      tags.water.position.y = Math.max(level, 0.5);
      tags.air.visible = showAir && fill < 100;
      tags.bubbles.visible = pouring;
      S.say(
        fill === 0
          ? "A glass full to the top with grain. Is it really full? Pour water in and see."
          : pouring
            ? "The water goes into the gaps and pushes the air out as bubbles. The grains stay where they are."
            : kind
              ? "Small grains: a lot more gaps, but they add up to about the same room for air."
              : "Every gap is full of water now: the air has gone out. Try the small grains too.",
      );
    };
    S.frame((dt, t) => {
      bubbles.visible = fill > 0 && fill < 100;
      for (let i = 0; i < 14; i++) {
        const k = S.calm ? i / 14 : (t * 0.35 + i / 14) % 1,
          a = i * 2.4,
          x = Math.cos(a) * (0.3 + (i % 5) * 0.28),
          z = Math.sin(a) * (0.3 + (i % 5) * 0.28);
        bubbles.setMatrixAt(i, m.makeTranslation(x, level + 0.1 + k * (H + 0.5 - level), z));
      }
      bubbles.instanceMatrix.needsUpdate = true;
    });
    pack();
    S.slider("Pour water", [0, 100, 35, 1], "%", (v) => ((fill = v), draw()));
    const sizes = S.buttons(NX_GRAINS.map((g, i) => [g.name, () => ((kind = i), elfChosen(sizes, i), pack(), draw())]));
    elfChosen(sizes, 0);
    S.toggle("Show the air", true, (on) => ((showAir = on), draw()));
    draw();
  },
};

/* ---------- Climb the hill: a sealed bottle and a jar barometer ---------- */
// how much of the air at the bottom is still above you, 100 at the bottom (the real fall: about 1/8 for every kilometre,
// from the lesson sci.air.air-around-us L4)
const nxHillPush = (metres) => 100 * Math.exp(-metres / 8400);
SIMS["hill-bottle"] = {
  title: "Climb the hill with a sealed bottle",
  run(S) {
    const { T, scene } = S,
      HILL = 3.6,
      FOOT = 2.6,
      CX = -2.5,
      TOP = 4.4,
      COL = 2.9,
      rnd = simRandom(21),
      dots = new T.InstancedMesh(new T.SphereGeometry(0.075, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), 440),
      m = new T.Matrix4(),
      col = new T.Color(),
      heights = [],
      you = new T.Group(),
      bottle = new T.Mesh(
        new T.LatheGeometry(
          [
            [0.01, 0],
            [0.4, 0],
            [0.46, 0.2],
            [0.46, 0.8],
            [0.2, 1.05],
            [0.17, 1.25],
            [0.01, 1.25],
          ].map(([x, y]) => new T.Vector2(x, y)),
          20,
        ),
        simMat(T, 0x7fd8ff, 0.2, { transparent: true, opacity: 0.8 }),
      ),
      jar = simShape(T, new T.CylinderGeometry(0.42, 0.42, 0.7, 20, 1, true), 0xaad8f0, [1.05, 0.35, 0], {
        transparent: true,
        opacity: 0.5,
        side: T.DoubleSide,
      }),
      skin = simShape(T, new T.SphereGeometry(0.42, 16, 8, 0, 6.283, 0, 1.2), 0xf2a65a, [1.05, 0.7, 0]),
      pointer = new T.Group(),
      line = simShape(T, new T.BoxGeometry(1, 0.04, 0.04), 0xffe27a, [0, 0, 0]);
    let climb = 55,
      numbers = false;
    for (let i = 0; i < 440; i++) heights.push(-3.5 * Math.log(1 - rnd() * (1 - Math.exp(-TOP / 3.5))));
    pointer.add(simShape(T, new T.BoxGeometry(0.9, 0.05, 0.05), 0xffe27a, [0.4, 0, 0]));
    pointer.position.set(1.05, 0.72, 0);
    you.add(bottle, jar, skin, pointer);
    you.scale.setScalar(1.2);
    scene.add(
      dots,
      you,
      line,
      simShape(T, new T.ConeGeometry(FOOT, HILL, 48), 0x4f9d4f, [CX, HILL / 2, 0]),
      simShape(T, new T.CylinderGeometry(9, 9, 0.1, 48), 0x24365c, [0, -0.05, 0]),
    );
    nxView(S, [0, 3.8, 12.5], [0, 2.5, 0], 7, 20);
    const tags = {
      hill: nxTag(S, "Hill", [CX - 0.9, 0.8, 1.2]),
      bottle: nxTag(S, "Sealed bottle", [0, 0, 0]),
      jar: nxTag(S, "Jar gauge", [0, 0, 0]),
      air: nxTag(S, "Air above you", [COL + 0.9, TOP + 0.55, 0]),
      level: nxTag(S, "Your height", [COL, 0, 0]),
    };
    const draw = () => {
      const metres = climb * 25,
        push = nxHillPush(metres),
        y = (climb / 100) * 3.1,
        x = CX + FOOT * (1 - y / HILL) + 0.5,
        // a thin bottle swells by far less than its air does; the swell is drawn about four times too big to be seen
        swell = 1 + ((100 / push) ** (1 / 3) - 1) * 4,
        top = y + 1.0,
        reach = COL - 0.2 - (x + 1.6);
      you.position.set(x, y, 0.4);
      bottle.scale.set(swell, 0.9 + (swell - 1) * 0.5, swell);
      skin.scale.set(1, 0.3 + (100 - push) / 18, 1);
      pointer.rotation.z = ((100 - push) / 26) * 0.55;
      // the air bits: bright above you (the air that pushes down on you), dim below
      heights.forEach((h, i) => {
        dots.setMatrixAt(i, m.makeTranslation(COL + 2.2 * ((i * 0.618034) % 1), h, ((i * 0.37) % 1) * 1.2 - 0.6));
        dots.setColorAt(i, col.set(h > top ? 0xffffff : 0x3d5a78));
      });
      dots.instanceMatrix.needsUpdate = dots.instanceColor.needsUpdate = true;
      line.visible = reach > 0.1;
      line.scale.x = Math.max(reach, 0.01);
      line.position.set(x + 1.6 + reach / 2, top, 0);
      tags.bottle.position.set(x - 0.6, y + 2.0, 0.4);
      tags.jar.position.set(x + 1.3, y - 0.45, 0.8);
      tags.level.position.set(COL - 0.5, top + 0.5, 0);
      tags.level.userData.set(numbers ? `${Math.round(metres)} m up` : "Your height");
      tags.jar.userData.set(numbers ? `Push ${Math.round(push)} of 100` : "Jar gauge");
      S.say(
        climb < 4
          ? "At the foot of the hill, a tall pile of air above pushes on the bottle. It was sealed here."
          : "Higher up, less air is above, so it pushes less. The sealed bottle swells and the jar's skin bulges. Swell drawn bigger.",
      );
    };
    S.slider("Climb", [0, 100, 55, 1], "%", (v) => ((climb = v), draw()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
  },
};

/* ---------- Mirror butterfly ---------- */
// the left half of each thing, drawn on a W × H board: u across from the outside (0) to the middle line (1), v down from the
// top (0) to the bottom (1). `real` draws the other half of a living thing, which is only nearly the same
const NX_HALVES = [
  {
    name: "Butterfly",
    thing: "butterfly",
    // where the real other half differs: [across, down, name tag]
    diffs: [
      [0.45, 0.27, "Bigger spot"],
      [0.12, 0.4, "Little nick"],
    ],
    draw(g, W, H, real) {
      const P = (u, v) => [u * W, v * H],
        wing = (pts, color) => {
          g.beginPath();
          g.moveTo(...P(...pts[0]));
          pts.slice(1).forEach((q) => g.bezierCurveTo(...P(q[0], q[1]), ...P(q[2], q[3]), ...P(q[4], q[5])));
          g.closePath();
          g.fillStyle = color;
          g.fill();
          g.lineWidth = 6;
          g.strokeStyle = "#1a1020";
          g.stroke();
        };
      wing(
        [
          [1, 0.47],
          [0.85, 0.3, 0.55, 0.05, 0.2, 0.08],
          [0.02, 0.1, 0, 0.3, 0.12, 0.42],
          [0.3, 0.5, 0.7, 0.52, 1, 0.5],
        ],
        "#f08a24",
      );
      wing(
        [
          [1, 0.5],
          [0.7, 0.5, 0.3, 0.55, 0.22, 0.7],
          [0.15, 0.88, 0.4, 0.97, 0.62, 0.92],
          [0.82, 0.88, 0.95, 0.75, 1, 0.62],
        ],
        "#f5b030",
      );
      g.strokeStyle = "#1a1020";
      g.lineWidth = 3;
      for (const [a, b] of [
        [0.15, 0.17],
        [0.42, 0.3],
        [0.5, 0.58],
        [0.45, 0.8],
      ]) {
        g.beginPath();
        g.moveTo(...P(1, 0.5));
        g.lineTo(...P(a, b));
        g.stroke();
      }
      g.fillStyle = "#fff";
      for (const [u, v] of [
        [0.08, 0.28],
        [0.17, 0.14],
        [0.3, 0.1],
        [0.28, 0.78],
        [0.42, 0.9],
        [0.58, 0.9],
      ])
        if (!(real && u === 0.3 && v === 0.1)) g.beginPath(), g.arc(...P(u, v), 9, 0, 7), g.fill();
      for (const [r, c] of [
        [real ? 0.105 : 0.08, "#1a1020"],
        [real ? 0.085 : 0.062, "#3a6fd8"],
        [0.026, "#fff"],
      ]) {
        g.fillStyle = c;
        g.beginPath();
        g.arc(...P(0.45, 0.27), r * W, 0, 7);
        g.fill();
      }
      if (real) {
        g.globalCompositeOperation = "destination-out";
        g.beginPath();
        g.arc(...P(0.1, 0.4), 0.05 * W, 0, 7);
        g.fill();
        g.globalCompositeOperation = "source-over";
      }
    },
  },
  {
    name: "Leaf",
    thing: "leaf",
    diffs: [[0.2, 0.7, "A bite"]],
    draw(g, W, H, real) {
      const P = (u, v) => [u * W, v * H];
      g.beginPath();
      g.moveTo(...P(1, 0.02));
      g.bezierCurveTo(...P(0.7, 0.1), ...P(0.1, 0.3), ...P(0.1, 0.62));
      g.bezierCurveTo(...P(0.1, 0.85), ...P(0.6, 0.93), ...P(1, 0.98));
      g.closePath();
      g.fillStyle = "#4f9d4f";
      g.fill();
      g.strokeStyle = "#cfeab0";
      g.lineWidth = 4;
      for (let i = 0; i < 5; i++) {
        g.beginPath();
        g.moveTo(...P(1, 0.88 - i * 0.16));
        g.quadraticCurveTo(...P(0.6, 0.78 - i * 0.14), ...P(0.3 + i * 0.07, 0.62 - i * 0.1 + (i === 4 ? 0.1 : 0)));
        g.stroke();
      }
      g.lineWidth = 9;
      g.beginPath();
      g.moveTo(...P(1, 0.02));
      g.lineTo(...P(1, 0.98));
      g.stroke();
      if (real) {
        g.globalCompositeOperation = "destination-out";
        g.beginPath();
        g.arc(...P(0.14, 0.7), 0.075 * W, 0, 7);
        g.fill();
        g.globalCompositeOperation = "source-over";
      }
    },
  },
];
SIMS["mirror-butterfly"] = {
  title: "Half a butterfly and a mirror",
  run(S) {
    const { T, scene } = S,
      W = 3,
      D = 4,
      half = () => nxPlane(S, W, D, 384, [0, 0, 0]),
      left = half(),
      copy = half(),
      right = half(),
      mirror = simShape(T, new T.BoxGeometry(0.08, 1.6, D + 0.4), 0xd6efff, [0, 0.8, 0], {
        transparent: true,
        opacity: 0.55,
        metalness: 0.7,
        roughness: 0.1,
      }),
      body = new T.Group(),
      table = simShape(T, new T.CylinderGeometry(6, 6, 0.1, 48), 0x24365c, [0, -0.07, 0]);
    let item = NX_HALVES[0],
      mir = 0.84,
      compare = false;
    for (const sh of [left, copy, right]) sh.mesh.rotation.x = -Math.PI / 2;
    left.mesh.position.set(-W / 2, 0.01, 0);
    right.mesh.position.set(W / 2, 0.01, 0);
    copy.mesh.material.opacity = 0.8;
    body.add(
      simAt(simShape(T, new T.CylinderGeometry(0.13, 0.13, 2.3, 12), 0x2a1c30, [0, 0, 0]), 0, 0, 0.05),
      simShape(T, new T.SphereGeometry(0.2, 14, 10), 0x2a1c30, [0, 0, -1.3]),
      simRod(T, [0, 0, -1.4], [-0.5, 0, -2.1], 0.025, simMat(T, 0x2a1c30)),
      simRod(T, [0, 0, -1.4], [0.5, 0, -2.1], 0.025, simMat(T, 0x2a1c30)),
    );
    body.children[0].rotation.x = Math.PI / 2;
    body.position.y = 0.1;
    mirror.add(simShape(T, new T.BoxGeometry(0.22, 0.1, D + 0.5), 0xe8eef5, [0, 0.8, 0]));
    scene.add(mirror, table, body);
    nxView(S, [0.8, 7.6, 6.0], [0, 0, 0.3], 5, 12);
    const tags = {
      half: nxTag(S, "Half", [-W / 2, 0.3, D / 2 + 0.5]),
      mirror: nxTag(S, "Mirror", [0, 2.1, 0]),
      copy: nxTag(S, "Mirror picture", [0, 0.3, D / 2 + 0.5]),
      line: nxTag(S, "Middle line", [-1.9, 0.3, -D / 2 - 0.3]),
      real: nxTag(S, "Real other half", [W / 2, 0.3, D / 2 + 0.5]),
      diffs: [0, 1].map(() => nxTag(S, "", [0, 0.4, 0], 0.5)),
    };
    const draw = () => {
      left.g.clearRect(0, 0, left.W, left.H);
      copy.g.clearRect(0, 0, left.W, left.H);
      right.g.clearRect(0, 0, left.W, left.H);
      item.draw(left.g, left.W, left.H, false);
      item.draw(copy.g, left.W, left.H, false);
      right.g.translate(right.W, 0);
      right.g.scale(-1, 1);
      item.draw(right.g, right.W, right.H, true);
      right.g.setTransform(1, 0, 0, 1, 0, 0);
      left.done();
      copy.done();
      right.done();
      body.visible = item === NX_HALVES[0];
      tags.diffs.forEach((t, i) => {
        const d = item.diffs[i];
        t.visible = compare && !!d;
        if (d) {
          t.userData.set(d[2]);
          t.position.set((1 - d[0]) * W, 0.5, (d[1] - 0.5) * D);
        }
      });
    };
    const place = () => {
      mirror.visible = copy.mesh.visible = tags.mirror.visible = tags.copy.visible = !compare;
      right.mesh.visible = tags.real.visible = compare;
      mirror.position.x = mir;
      copy.mesh.scale.x = -1;
      copy.mesh.position.set(2 * mir + W / 2, 0.02, 0);
      tags.mirror.position.x = mir + 0.7;
      tags.copy.position.x = 2 * mir + W / 2;
      const gap = mir > 0.08;
      S.say(
        compare
          ? `A real ${item.thing} is only nearly the same on both sides, never exactly. Can you spot the differences?`
          : gap
            ? `The mirror is too far from the middle line, so its picture leaves a gap. Slide the mirror to the line.`
            : `Half a ${item.thing} and its picture in the mirror make a whole one. Now look at a real other half.`,
      );
    };
    const items = S.buttons(
      NX_HALVES.map((h, i) => [h.name, () => ((item = h), elfChosen(items, i), draw(), place())]),
    );
    elfChosen(items, 0);
    S.slider("Mirror place", [0, 100, 35, 1], "", (v) => ((mir = (v / 100) * 2.4), place()));
    S.toggle("Real other half", false, (on) => ((compare = on), draw(), place()));
    draw();
    place();
  },
};

/* ---------- Snowflake grower ---------- */
SIMS["snowflake-grower"] = {
  title: "Grow a snowflake",
  run(S) {
    const sheet = nxPlane(S, 6, 6, 512, [0, 0, 0]),
      { g } = sheet,
      U = 6 / 512;
    let cold = 14,
      wet = 0.7,
      size = 0.8,
      bumps = true;
    nxView(S, [0, 0.2, 9.2], [0, 0, 0], 6, 14);
    const tags = {
      arm: nxTag(S, "Arm", [0, 0, 0.1]),
      branch: nxTag(S, "Side branch", [0, 0, 0.1]),
      centre: nxTag(S, "Centre", [-1.1, 0, 0.1]),
      plate: nxTag(S, "Flat plate", [0, 0, 0.1]),
    };
    const draw = () => {
      const temp = -cold,
        branchy = Math.exp(-(((temp + 15) / 4.5) ** 2)),
        plate = Math.max(simSpan(temp, -6, -3), simSpan(temp, -18, -23)),
        L = 12 + 200 * simEase(size, 0, 1),
        rnd = simRandom(4);
      g.setTransform(1, 0, 0, 1, 0, 0);
      g.clearRect(0, 0, 512, 512);
      g.translate(256, 256);
      g.fillStyle = "rgba(18,36,78,.92)";
      g.beginPath();
      g.arc(0, 0, 250, 0, 7);
      g.fill();
      g.lineCap = g.lineJoin = "round";
      g.strokeStyle = "#e8f6ff";
      g.shadowColor = "#7fc8ff";
      g.shadowBlur = 10;
      if (plate > 0.02) {
        g.fillStyle = `rgba(190,225,255,${0.55 * plate})`;
        g.beginPath();
        for (let k = 0; k < 6; k++) g.lineTo(Math.cos(-1.5708 + k * 1.0472) * L, Math.sin(-1.5708 + k * 1.0472) * L);
        g.closePath();
        g.fill();
      }
      for (let k = 0; k < 6; k++) {
        g.save();
        g.rotate(-1.5708 + k * 1.0472);
        const wob = () => (bumps ? 1 + (rnd() - 0.5) * 0.3 : 1),
          len = L * (1 - plate * 0.15) * (bumps ? 1 + (rnd() - 0.5) * 0.05 : 1),
          n = Math.round(3 + 6 * wet);
        g.lineWidth = 5 + plate * 3;
        g.beginPath();
        g.moveTo(0, 0);
        g.lineTo(len, 0);
        g.stroke();
        for (let i = 0; i < n; i++) {
          const at = len * (0.22 + (0.7 * i) / n),
            bl = L * 0.4 * (1 - at / len + 0.15) * (0.2 + 0.8 * branchy) * (0.35 + 0.65 * wet) * wob();
          for (const side of [-1, 1]) {
            g.save();
            g.translate(at, 0);
            g.rotate(side * 1.0472);
            g.lineWidth = 3.5;
            g.beginPath();
            g.moveTo(0, 0);
            g.lineTo(bl, 0);
            if (branchy * wet > 0.4) {
              g.moveTo(bl * 0.5, 0);
              g.lineTo(bl * 0.5 + bl * 0.35 * Math.cos(1.0472), side * bl * 0.35 * Math.sin(1.0472));
              g.moveTo(bl * 0.5, 0);
              g.lineTo(bl * 0.5 + bl * 0.35 * Math.cos(1.0472), -side * bl * 0.35 * Math.sin(1.0472));
            }
            g.stroke();
            g.restore();
          }
        }
        g.restore();
      }
      sheet.done();
      tags.arm.position.set(-0.8, Math.max(L * 0.62 * U, 0.8), 0.1);
      tags.branch.position.set(1.15, L * 0.62 * U + 0.1, 0.1);
      tags.branch.visible = branchy > 0.15 && size > 0.3;
      tags.plate.position.set(1.3, -L * 0.55 * U, 0.1);
      tags.plate.visible = plate > 0.5;
      const kind =
        plate > 0.5
          ? "At this cold the ice grows as flat six-sided plates."
          : branchy > 0.5
            ? "At this cold the arms sprout many side branches."
            : "Here the arms grow thick and plain, with few branches.";
      S.say(
        `${kind} ${bumps ? "All six arms grow in the same air, so they nearly match." : "Here all six are exactly alike; a real snowflake never is."}`,
      );
    };
    S.slider("How cold", [2, 25, 14, 1], "° below 0", (v) => ((cold = v), draw()));
    S.slider("Wet air", [0, 100, 70, 5], "%", (v) => ((wet = v / 100), draw()));
    S.slider("Time to grow", [0, 100, 80, 2], "%", (v) => ((size = v / 100), draw()));
    S.toggle("Real air bumps", true, (on) => ((bumps = on), draw()));
  },
};

/* ---------- Bubble raft ---------- */
SIMS["bubble-raft"] = {
  title: "A raft of bubbles",
  run(S) {
    const R = 3,
      r = 0.42,
      REACH = r * 1.12, // the skin of a bubble reaches a little past its round shape when it is squeezed
      UNIT = 80,
      sheet = nxPlane(S, 7, 7, 560, [0, 0, 0]),
      { g } = sheet,
      rnd = simRandom(3),
      // the bubbles meet the tray's middle first: 37 places in rings of six, nearest the middle first
      all = Array.from({ length: 169 }, (_, k) => {
        const a = (k % 13) - 6,
          b = Math.floor(k / 13) - 6;
        return [(a + b / 2) * 2 * r, b * r * 1.732];
      })
        .sort((p, q) => Math.hypot(...p) - Math.hypot(...q) || Math.atan2(p[1], p[0]) - Math.atan2(q[1], q[0]))
        .slice(0, 37)
        .map(([x, y]) => [x + (rnd() - 0.5) * r * 0.3, y + (rnd() - 0.5) * r * 0.3]);
    let n = 24;
    nxView(S, [0, 0, 12.5], [0, 0, 0], 8, 16);
    nxTag(S, "Green: 6 walls", [5.1, 1.6, 0.1]);
    nxTag(S, "Orange: not 6", [5.1, 0.8, 0.1]);
    const alone = nxTag(S, "Blue: alone", [5.1, 0, 0.1]);
    nxTag(S, "Edge bubbles", [-5.1, -1.2, 0.1]);
    nxTag(S, "Tray", [-4.6, 1.6, 0.1]);
    // push the bubbles apart until they only touch, and keep them inside the tray
    const relax = (rounds) => {
      for (let k = 0; k < rounds; k++) {
        for (let i = 0; i < n; i++)
          for (let j = i + 1; j < n; j++) {
            const dx = all[j][0] - all[i][0],
              dy = all[j][1] - all[i][1],
              d = Math.hypot(dx, dy) || 0.001;
            if (d < 2 * r) {
              const push = ((2 * r - d) / d) * 0.5;
              all[i][0] -= dx * push * 0.5;
              all[i][1] -= dy * push * 0.5;
              all[j][0] += dx * push * 0.5;
              all[j][1] += dy * push * 0.5;
            }
          }
        for (let i = 0; i < n; i++) {
          const d = Math.hypot(...all[i]);
          if (d > R - r) (all[i][0] *= (R - r) / d), (all[i][1] *= (R - r) / d);
        }
      }
    };
    // the skin round bubble i: a round shape cut by the line half way to each neighbour. Gives its corners and how many
    // neighbours it shares a wall with
    const skin = (i) => {
      let poly = Array.from({ length: 28 }, (_, k) => ({
        x: all[i][0] + Math.cos((k * 6.283) / 28) * REACH,
        y: all[i][1] + Math.sin((k * 6.283) / 28) * REACH,
        wall: -1,
      }));
      for (let j = 0; j < n; j++) {
        const dx = all[j][0] - all[i][0],
          dy = all[j][1] - all[i][1],
          d = Math.hypot(dx, dy);
        if (j === i || d > 2 * REACH) continue;
        // keep what is nearer to i than to j
        const side = (p) => (p.x - (all[i][0] + dx / 2)) * dx + (p.y - (all[i][1] + dy / 2)) * dy,
          out = [];
        poly.forEach((p, k) => {
          const q = poly[(k + 1) % poly.length],
            a = side(p),
            b = side(q);
          if (a <= 0) out.push(p);
          if (a <= 0 !== b <= 0) {
            const t = a / (a - b);
            out.push({ x: p.x + (q.x - p.x) * t, y: p.y + (q.y - p.y) * t, wall: a <= 0 ? j : p.wall });
          }
        });
        poly = out;
      }
      return { poly, walls: new Set(poly.map((p) => p.wall).filter((w) => w >= 0)).size };
    };
    const draw = () => {
      g.setTransform(1, 0, 0, 1, 280, 280);
      g.clearRect(-280, -280, 560, 560);
      g.fillStyle = "#1c3a66";
      g.beginPath();
      g.arc(0, 0, (R + 0.25) * UNIT, 0, 7);
      g.fill();
      let six = 0,
        middle = 0,
        lonely = 0;
      for (let i = 0; i < n; i++) {
        const { poly, walls } = skin(i),
          inside = Math.hypot(...all[i]) < R - 2.4 * r;
        if (inside && walls > 0) middle++, walls === 6 && six++;
        if (!walls) lonely++;
        g.beginPath();
        poly.forEach((p, k) => g[k ? "lineTo" : "moveTo"](p.x * UNIT, -p.y * UNIT));
        g.closePath();
        g.fillStyle = walls === 6 ? "rgba(110,215,130,.8)" : walls ? "rgba(255,170,70,.8)" : "rgba(140,200,255,.65)";
        g.fill();
        g.strokeStyle = "#fff";
        g.lineWidth = 3;
        g.lineJoin = "round";
        g.stroke();
      }
      sheet.done();
      alone.visible = lonely > 0;
      S.say(
        n < 8
          ? "A few bubbles make a small cluster. Add more, and look at the middle ones."
          : middle
            ? `${six} of the ${middle} middle bubbles have 6 walls. Bubbles at the edge are lopsided.`
            : "The bubbles press on each other. Add more, and look at the middle ones.",
      );
    };
    relax(300);
    S.slider("Bubbles", [4, 37, 24, 1], "", (v) => {
      n = v;
      relax(80);
      draw();
    });
    S.buttons([
      [
        "Shake",
        () => {
          for (let i = 0; i < n; i++) (all[i][0] += (rnd() - 0.5) * 0.7), (all[i][1] += (rnd() - 0.5) * 0.7);
          relax(250);
          draw();
        },
      ],
    ]);
  },
};

/* ---------- Fit-back count ---------- */
// each shape by its corners [across, up], middle at the centre; `step` is the turn that the Turn button makes
const nxRegular = (n, r, first) =>
  Array.from({ length: n }, (_, k) => [r * Math.cos(first + (k * 6.2832) / n), r * Math.sin(first + (k * 6.2832) / n)]);
const NX_FITSHAPES = [
  { name: "Square", step: 90, v: nxRegular(4, 2.1, 0.7854) },
  { name: "Triangle", step: 120, v: nxRegular(3, 2.1, 1.5708) },
  { name: "Hexagon", step: 60, v: nxRegular(6, 1.95, 1.5708) },
  {
    name: "Rectangle",
    step: 180,
    v: [
      [1.9, 1.1],
      [-1.9, 1.1],
      [-1.9, -1.1],
      [1.9, -1.1],
    ],
  },
  {
    name: "Odd one",
    step: 120,
    v: [
      [-2.05, -0.72],
      [1.75, -0.72],
      [0.3, 1.44],
    ],
  },
];
// where a corner lands when the shape is flipped over (across becomes minus across) and then turned
const nxPose = (v, deg, flipped) => {
  const x = flipped ? -v[0] : v[0],
    a = (deg * Math.PI) / 180;
  return [x * Math.cos(a) - v[1] * Math.sin(a), x * Math.sin(a) + v[1] * Math.cos(a)];
};
// which way the shape sits in its outline, as a name, or null if it does not fit
const nxFitKey = (sh, deg, flipped) => {
  const into = sh.v.map((v) => {
    const p = nxPose(v, deg, flipped);
    return sh.v.findIndex((q) => Math.hypot(p[0] - q[0], p[1] - q[1]) < 0.17);
  });
  return into.every((i) => i >= 0) && new Set(into).size === into.length ? `${+flipped}:${into}` : null;
};
// a flat convex shape drawn as a fan from its middle, at height z
const nxFan = (T, v, z, color) => {
  const pts = [];
  v.forEach((p, i) => pts.push(0, 0, z, p[0], p[1], z, v[(i + 1) % v.length][0], v[(i + 1) % v.length][1], z));
  const geo = new T.BufferGeometry();
  geo.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
  return new T.Mesh(geo, new T.MeshBasicMaterial({ color, side: T.DoubleSide }));
};
SIMS["fit-back-count"] = {
  title: "How many ways does it fit back?",
  run(S) {
    const { T, scene } = S,
      turn = new T.Group(),
      flip = new T.Group(),
      frame = new T.Group(),
      CORNERS = [0xe8453c, 0x3c8de8, 0x4fbf5a, 0xf2c94c, 0xb388eb, 0xff8a3d],
      found = NX_FITSHAPES.map(() => new Set()),
      totals = NX_FITSHAPES.map((sh) => {
        const keys = new Set();
        for (const f of [false, true])
          for (const q of sh.v) {
            const a =
              (Math.atan2(q[1], q[0]) - Math.atan2(nxPose(sh.v[0], 0, f)[1], nxPose(sh.v[0], 0, f)[0])) *
              (180 / Math.PI);
            keys.add(nxFitKey(sh, a, f));
          }
        keys.delete(null);
        return keys.size;
      });
    let shape = NX_FITSHAPES[0],
      which = 0,
      deg = 40,
      flipped = false,
      flipAt = 0,
      answer = false,
      slider = null;
    turn.add(flip);
    scene.add(turn, frame);
    nxView(S, [0, 0.3, 10.8], [0, 0, 0], 7, 15);
    const tags = {
      found: nxTag(S, "Found 0", [0, 3.15, 0.5]),
      shape: nxTag(S, "Shape", [-3.3, -3.0, 0.5]),
      outline: nxTag(S, "Outline", [3.3, -3.0, 0.5]),
      corner: nxTag(S, "Corner dot", [0, 0, 0.5], 0.55),
    };
    const pick = (i) => {
      which = i;
      shape = NX_FITSHAPES[i];
      flip.clear();
      frame.clear();
      frame.add(
        nxFan(
          T,
          shape.v.map(([x, y]) => [x * 1.1, y * 1.1]),
          -0.3,
          0xffffff,
        ),
        nxFan(T, shape.v, -0.2, 0x0b1630),
      );
      flip.add(nxFan(T, shape.v, 0.02, 0xf2c94c), nxFan(T, shape.v, -0.02, 0x4fb0c6));
      shape.v.forEach((p, k) => flip.add(simShape(T, new T.SphereGeometry(0.2, 14, 10), CORNERS[k], [p[0], p[1], 0])));
      tags.corner.userData.set(`Corner dot`);
    };
    const draw = () => {
      const key = nxFitKey(shape, deg, flipped),
        isNew = key && !found[which].has(key);
      if (isNew) found[which].add(key);
      turn.rotation.z = (deg * Math.PI) / 180;
      frame.children[0].material.color.set(key ? 0x7dffb0 : 0xffffff);
      const n = found[which].size,
        c = nxPose(shape.v[0], deg, flipped),
        len = Math.hypot(...c);
      tags.found.userData.set(answer ? `Found ${n} of ${totals[which]}` : `Found ${n}`);
      tags.corner.position.set(c[0] * (1 + 1.05 / len), c[1] * (1 + 1.05 / len), 0.5);
      S.say(
        key
          ? isNew
            ? `It fits! That is a new way: ${n} found. Turn or flip it to find more.`
            : "It fits, but you found this way already. Look for a new one."
          : "It does not fit the outline. Turn it, or flip it over, until the corners match.",
      );
      return key;
    };
    S.frame((dt) => {
      const goal = flipped ? 1 : 0;
      flipAt = S.calm ? goal : flipAt + Math.sign(goal - flipAt) * Math.min(Math.abs(goal - flipAt), dt * 3);
      flip.rotation.y = flipAt * Math.PI;
    });
    pick(0);
    const shapes = S.buttons(
      NX_FITSHAPES.map((sh, i) => [
        sh.name,
        () => {
          pick(i);
          elfChosen(shapes, i);
          flipped = false;
          slider.set(40);
        },
      ]),
    );
    elfChosen(shapes, 0);
    slider = S.slider("Turn", [0, 360, 40, 1], "°", (v) => ((deg = v), draw()));
    S.buttons([
      ["Turn a step", () => slider.set((Math.round((deg + shape.step) / shape.step) * shape.step) % 360)],
      ["Flip over", () => ((flipped = !flipped), draw())],
    ]);
    S.toggle("Show the answer", false, (on) => ((answer = on), draw()));
  },
};

/* ---------- The pushed strip ---------- */
SIMS["pushed-strip"] = {
  title: "A strip pushed from both ends",
  run(S) {
    const { T, scene } = S,
      L = 6, // length of the strip
      N = 24,
      mat = simMat(T, 0xf08a24, 0.5),
      strip = new T.Mesh(
        simPipe(
          T,
          [
            [-1, 0, 0],
            [1, 0, 0],
          ],
          0.1,
          4,
        ),
        mat,
      ),
      ghost = new T.Mesh(
        simPipe(
          T,
          [
            [-1, 0, 0],
            [1, 0, 0],
          ],
          0.1,
          4,
        ),
        simMat(T, 0xf08a24, 0.5, { transparent: true, opacity: 0.3 }),
      ),
      wall = simShape(T, new T.BoxGeometry(0.6, 1.6, 1), 0x8895ab, [-L / 2 - 0.3, 0, 0]),
      hand = simShape(T, new T.BoxGeometry(0.6, 1.6, 1), 0x8895ab, [L / 2 + 0.3, 0, 0]),
      arrow = simArrow(S, 0xffe27a, 0.09);
    let push = 70,
      nudge = 0.3;
    scene.add(strip, ghost, wall, hand);
    nxView(S, [0, 0.8, 12.5], [0, 0, 0], 8, 18);
    const tags = {
      wall: nxTag(S, "Wall", [-L / 2 - 0.3, -1.3, 0]),
      hand: nxTag(S, "Push", [L / 2 + 0.6, 1.3, 0]),
      strip: nxTag(S, "Strip", [-1.8, 0, 0]),
      bend: nxTag(S, "Bends up", [0, 0, 0]),
      other: nxTag(S, "Or this way", [0, 0, 0]),
    };
    // the strip is a half wave between the wall and the pushed end, bent by A (the middle's height)
    const shapeOf = (A) => {
      const chord = L - (Math.PI * Math.PI * A * A) / (4 * L);
      return {
        chord,
        pts: Array.from({ length: N + 1 }, (_, i) => [-L / 2 + (chord * i) / N, A * Math.sin((Math.PI * i) / N), 0]),
      };
    };
    const draw = () => {
      const side = nudge >= 0 ? 1 : -1,
        A =
          push < 50
            ? nudge * 0.05 * (1 / (1 - (0.9 * push) / 50))
            : side * (Math.abs(nudge) * 0.5 + 1.9 * Math.sqrt((push - 50) / 50)),
        { chord, pts } = shapeOf(A),
        twin = shapeOf(-A);
      simReshape(strip, simPipe(T, pts, 0.1, N));
      simReshape(ghost, simPipe(T, twin.pts, 0.1, N));
      ghost.visible = tags.other.visible = push >= 50 && Math.abs(A) > 0.6;
      hand.position.x = -L / 2 + chord + 0.3;
      arrow.set(-L / 2 + chord + 1.7 + (0.3 + push / 60), 0, 0, -(0.3 + push / 60), 0, 0);
      tags.hand.position.x = -L / 2 + chord + 1.8;
      tags.strip.position.set(-1.8, shapeOf(A).pts[Math.round(N * 0.2)][1] + (A >= 0 ? -0.7 : 0.7), 0);
      tags.bend.visible = Math.abs(A) > 0.3;
      tags.bend.userData.set(A > 0 ? "Bends up" : "Bends down");
      tags.bend.position.set(0, A + (A > 0 ? 0.7 : -0.7), 0);
      tags.other.position.set(0, -A + (A > 0 ? -0.7 : 0.7), 0);
      S.say(
        push < 50
          ? "Pushed gently, the strip stays nearly straight. Push harder to find where it gives way."
          : "Past a limit, it bends: up or down, both just as likely. A tiny nudge decides which way.",
      );
    };
    S.slider("Push", [0, 100, 70, 1], "", (v) => ((push = v), draw()));
    const nudger = S.slider("Tiny nudge", [-1, 1, 0.3, 0.1], "", (v) => ((nudge = v), draw()));
    S.buttons([
      ["Nudge up", () => nudger.set(0.3)],
      ["Nudge down", () => nudger.set(-0.3)],
    ]);
  },
};

/* ---------- Cut across a fruit ---------- */
// each fruit lies along the across axis, `size(t)` is how wide it is at t (0 at one end, 1 at the other), `shape(a)` how
// far out its skin reaches at angle a, `parts` how many matching parts the cut shows (real fruits vary a little)
const NX_FRUITS = [
  {
    name: "Okra",
    parts: 5,
    long: 4.4,
    colour: 0x6fae3c,
    size: (t) => 0.62 * (1 - 0.8 * t ** 1.5) + 0.06,
    shape: (a) => 1 + 0.2 * Math.cos(5 * a),
    skin: "#6fae3c",
    flesh: "#cfe6a0",
    seed: "#3d6b2a",
    say: "Okra: 5 ridges and 5 rooms with seeds. Some kinds have more ridges.",
  },
  {
    name: "Lemon",
    parts: 10,
    long: 3.2,
    colour: 0xf0d83a,
    size: (t) => 1.05 * Math.sin(Math.PI * (0.06 + 0.88 * t)) ** 0.6,
    shape: () => 1,
    skin: "#f0d83a",
    flesh: "#fbf0a0",
    seed: "#fff7d0",
    say: "Lemon: about 10 juicy parts round the middle. Some lemons have 8 or 11.",
  },
  {
    name: "Starfruit",
    parts: 5,
    long: 3.8,
    colour: 0xd6d84a,
    size: (t) => 0.8 * Math.sqrt(Math.max(0, 1 - (2 * t - 1) ** 4)) + 0.08,
    shape: (a) => 0.72 + 0.5 * (0.5 + 0.5 * Math.cos(5 * a)) ** 1.5,
    skin: "#d6d84a",
    flesh: "#f3ee9a",
    seed: "#8a6b2a",
    say: "Starfruit (kamrakh): 5 ridges, so a slice is a star with 5 points.",
  },
  {
    name: "Cucumber",
    parts: 3,
    long: 4.2,
    colour: 0x4f8f3a,
    size: (t) => 0.55 * Math.sqrt(Math.max(0, 1 - (2 * t - 1) ** 6)) + 0.06,
    shape: () => 1,
    skin: "#4f8f3a",
    flesh: "#d9efc0",
    seed: "#fffbe0",
    say: "Cucumber: 3 seed rooms, spaced evenly round the middle.",
  },
];
// angles where a fruit's parts begin, a little uneven as real ones are
const nxPartAngles = (k) => {
  const rnd = simRandom(9);
  return Array.from({ length: k }, (_, j) => ((j + (rnd() - 0.5) * 0.14) * 2 * Math.PI) / k - Math.PI / 2);
};
SIMS["cut-across-fruit"] = {
  title: "Cut across a fruit",
  run(S) {
    const { T, scene } = S,
      SEG = 40,
      SIDES = 64,
      fruit = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x6fae3c, 0.5)),
      blade = simShape(T, new T.BoxGeometry(0.05, 2.6, 2.6), 0xff6b6b, [0, 0.4, 0], {
        transparent: true,
        opacity: 0.4,
      }),
      disc = nxPlane(S, 3.6, 3.6, 360, [3.0, 0.45, 0.2]);
    let item = NX_FRUITS[0],
      cut = 0.4,
      counts = false,
      folds = false;
    fruit.position.set(-2.4, 0.45, 0);
    scene.add(fruit, blade);
    nxView(S, [0, 1.6, 12.5], [-0.2, 0, 0], 8, 18);
    const tags = {
      fruit: nxTag(S, "Okra", [-2.4, 2.0, 0]),
      cut: nxTag(S, "Cut here", [0, -1.3, 0]),
      slice: nxTag(S, "Slice", [3.0, 2.7, 0.3]),
      seeds: nxTag(S, "Seeds", [0, 0, 0.5]),
      parts: nxTag(S, "5 parts", [3.0, -1.7, 0.3]),
    };
    const shapeIt = () => {
      const pos = [],
        idx = [];
      for (let i = 0; i <= SEG; i++)
        for (let j = 0; j <= SIDES; j++) {
          const a = (j * 2 * Math.PI) / SIDES,
            r = item.size(i / SEG) * item.shape(a);
          pos.push(-item.long / 2 + (item.long * i) / SEG - 0.0, r * Math.cos(a), r * Math.sin(a));
          if (i < SEG && j < SIDES) {
            const k = i * (SIDES + 1) + j;
            idx.push(k, k + 1, k + SIDES + 1, k + 1, k + SIDES + 2, k + SIDES + 1);
          }
        }
      const geo = new T.BufferGeometry();
      geo.setAttribute("position", new T.Float32BufferAttribute(pos, 3));
      geo.setIndex(idx);
      geo.computeVertexNormals();
      simReshape(fruit, geo);
      fruit.material.color.set(item.colour);
      fruit.material.side = T.DoubleSide;
    };
    // the slice, drawn with the same skin shape at the place where the cut is
    const slice = () => {
      const { g, W } = disc,
        k = item.parts,
        cuts = nxPartAngles(k),
        big = Math.max(...Array.from({ length: 21 }, (_, i) => item.size(i / 20))),
        R = ((W / 2) * 0.85 * item.size(cut)) / big,
        edge = (a, shrink) => item.shape(a) * R * shrink,
        ring = (shrink, color) => {
          g.beginPath();
          for (let s = 0; s <= 72; s++) {
            const a = (s * 2 * Math.PI) / 72;
            g[s ? "lineTo" : "moveTo"](Math.cos(a) * edge(a, shrink), Math.sin(a) * edge(a, shrink));
          }
          g.closePath();
          g.fillStyle = color;
          g.fill();
        };
      g.setTransform(1, 0, 0, 1, W / 2, W / 2);
      g.clearRect(-W / 2, -W / 2, W, W);
      ring(1, item.skin);
      ring(item.name === "Lemon" ? 0.94 : 0.9, item.name === "Lemon" ? "#fffbe8" : item.flesh);
      if (item.name === "Lemon") ring(0.88, item.flesh);
      g.strokeStyle = item.name === "Lemon" ? "#fffbe8" : "#7a8a50";
      g.lineWidth = 3;
      cuts.forEach((a) => {
        g.beginPath();
        g.moveTo(Math.cos(a) * R * 0.12, Math.sin(a) * R * 0.12);
        g.lineTo(
          Math.cos(a) * edge(a, item.name === "Lemon" ? 0.88 : 0.78),
          Math.sin(a) * edge(a, item.name === "Lemon" ? 0.88 : 0.78),
        );
        g.stroke();
      });
      g.fillStyle = item.seed;
      cuts.forEach((a, j) => {
        const mid = (a + cuts[(j + 1) % k] + (j + 1 === k ? 2 * Math.PI : 0)) / 2;
        const seeds = item.name === "Lemon" ? 1 : 3;
        for (let s = 0; s < seeds; s++) {
          g.beginPath();
          g.arc(Math.cos(mid) * R * (0.3 + 0.16 * s), Math.sin(mid) * R * (0.3 + 0.16 * s), R * 0.045, 0, 7);
          g.fill();
        }
      });
      if (folds) {
        g.strokeStyle = "#fff";
        g.lineWidth = 3;
        g.setLineDash([10, 8]);
        for (let j = 0; j < k; j++) {
          const a = (j * Math.PI) / k - Math.PI / 2;
          g.beginPath();
          g.moveTo(Math.cos(a) * R * 1.12, Math.sin(a) * R * 1.12);
          g.lineTo(-Math.cos(a) * R * 1.12, -Math.sin(a) * R * 1.12);
          g.stroke();
        }
        g.setLineDash([]);
      }
      if (counts) {
        g.fillStyle = "#1a1020";
        g.font = `bold ${Math.round(R * 0.2)}px sans-serif`;
        g.textAlign = g.textBaseline = "center";
        cuts.forEach((a, j) => {
          const mid = (a + cuts[(j + 1) % k] + (j + 1 === k ? 2 * Math.PI : 0)) / 2;
          g.fillText(j + 1, Math.cos(mid) * R * 0.62, Math.sin(mid) * R * 0.62);
        });
      }
      disc.done();
      const j = Math.round(k / 4),
        seedAngle = (cuts[j] + cuts[(j + 1) % k] + (j + 1 === k ? 2 * Math.PI : 0)) / 2;
      tags.seeds.position.set(
        3.0 + (Math.cos(seedAngle) * R * 0.46 * 3.6) / W + 0.3,
        0.45 - (Math.sin(seedAngle) * R * 0.46 * 3.6) / W,
        0.3,
      );
    };
    const draw = () => {
      const x = -2.4 - item.long / 2 + item.long * cut;
      blade.position.x = x;
      tags.cut.position.x = x;
      tags.fruit.userData.set(item.name);
      tags.parts.userData.set(`${item.parts} parts`);
      tags.parts.visible = counts;
      slice();
      S.say(`${item.say} ${folds ? "Dashed lines show where it folds onto itself." : "Real ones match only nearly."}`);
    };
    shapeIt();
    const items = S.buttons(
      NX_FRUITS.map((f, i) => [f.name, () => ((item = f), elfChosen(items, i), shapeIt(), draw())]),
    );
    elfChosen(items, 0);
    S.slider("Cut here", [6, 94, 40, 1], "%", (v) => ((cut = v / 100), draw()));
    S.toggle("Count", false, (on) => ((counts = on), draw()));
    S.toggle("Fold lines", false, (on) => ((folds = on), draw()));
  },
};

/* ---------- Warm air in a balloon ---------- */
SIMS["balloon-bottle"] = {
  title: "A balloon on a bottle in warm or cold water",
  run(S) {
    const { T, scene } = S,
      BITS = 70,
      rnd = simRandom(17),
      bits = new T.InstancedMesh(new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), BITS),
      m = new T.Matrix4(),
      col = new T.Color(),
      // places for the bits: in the bottle, and in a ball of the balloon's size (stretched later)
      inBottle = Array.from({ length: BITS }, () => {
        const a = rnd() * 6.283,
          d = Math.sqrt(rnd()) * 0.7;
        return [Math.cos(a) * d, 0.35 + rnd() * 2.1, Math.sin(a) * d];
      }),
      inBalloon = Array.from({ length: BITS }, () => {
        const v = [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1];
        return Math.hypot(...v) > 1 ? [0, 0, 0] : v;
      }),
      balloon = simShape(T, new T.SphereGeometry(1, 28, 20), 0xe8453c, [0, 3.6, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      water = simShape(T, new T.CylinderGeometry(2.3, 2.3, 1.1, 40), 0x3a8fe0, [0, 0.45, 0], {
        transparent: true,
        opacity: 0.6,
      });
    let temp = 55,
      showBits = true,
      balloonR = 0.4,
      inBalloonN = 0;
    scene.add(
      bits,
      balloon,
      water,
      simShape(T, new T.CylinderGeometry(2.4, 2.4, 1.2, 40, 1, true), 0xcfe6ff, [0, 0.5, 0], {
        transparent: true,
        opacity: 0.3,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(0.95, 0.95, 2.6, 28, 1, true), 0xcfe6ff, [0, 1.5, 0], {
        transparent: true,
        opacity: 0.35,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(0.34, 0.34, 0.8, 20, 1, true), 0xcfe6ff, [0, 3.2, 0], {
        transparent: true,
        opacity: 0.35,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(7, 7, 0.1, 48), 0x24365c, [0, -0.15, 0]),
    );
    nxView(S, [0, 3.4, 12], [0, 2.6, 0], 7, 18);
    const tags = {
      balloon: nxTag(S, "Balloon", [-2.7, 4.0, 0]),
      bottle: nxTag(S, "Bottle", [-2.7, 2.0, 0]),
      bits: nxTag(S, "Air bits", [2.5, 2.2, 0]),
      water: nxTag(S, "Water", [-3.3, 0.5, 0]),
    };
    const draw = () => {
      const air = 5 * ((273 + temp) / 293), // how much room the air takes, 5 at 20 °C (bottle and balloon together)
        extra = Math.max(0.1, air - 4.7);
      balloonR = Math.cbrt((3 * extra) / (4 * Math.PI)) * 1.6;
      inBalloonN = Math.round((BITS * extra) / air);
      balloon.scale.set(balloonR, balloonR * (0.8 + 0.2 * simSpan(temp, 5, 40)), balloonR);
      balloon.position.y = 3.5 + balloonR * balloon.scale.y * 0.75;
      water.material.color.set(0x3a8fe0).lerp(new T.Color(0xe8453c), simSpan(temp, 5, 90));
      tags.balloon.position.set(-2.4, balloon.position.y + 0.2, 0);
      tags.bits.visible = showBits;
      tags.water.userData.set(`Water ${temp} °C`);
      S.say(
        temp < 25
          ? "In cold water the air in the bottle shrinks, and the balloon sags. Air bits are drawn far too big."
          : "Warm water warms the air. Its bits move faster and take more room, so the balloon grows. Bits drawn far too big.",
      );
    };
    S.frame((dt, t) => {
      const jig = S.calm ? 0 : 0.05 * Math.sqrt((273 + temp) / 293);
      for (let i = 0; i < BITS; i++) {
        const p = i < BITS - inBalloonN ? inBottle[i] : inBalloon[i],
          big = i < BITS - inBalloonN ? 1 : balloonR * 0.75,
          cy = i < BITS - inBalloonN ? 0 : balloon.position.y;
        bits.setMatrixAt(
          i,
          m.makeTranslation(
            p[0] * big + Math.sin(t * 7 + i) * jig * 3,
            (i < BITS - inBalloonN ? p[1] : cy + (p[1] * big * balloon.scale.y) / balloonR) +
              Math.cos(t * 6 + i * 2) * jig * 3,
            p[2] * big + Math.sin(t * 5 + i * 3) * jig * 3,
          ),
        );
        bits.setColorAt(i, col.set(showBits ? 0xfff2c0 : 0x000000));
      }
      bits.visible = showBits;
      bits.instanceMatrix.needsUpdate = bits.instanceColor.needsUpdate = true;
    });
    S.slider("Water", [5, 90, 55, 1], " °C", (v) => ((temp = v), draw()));
    S.toggle("Air bits", true, (on) => ((showBits = on), draw()));
  },
};

/* ---------- A bottle that squashes itself ---------- */
SIMS["bottle-squash"] = {
  title: "The bottle that squashes itself",
  run(S) {
    const { T, scene } = S,
      profile = [
        [0.01, 0],
        [0.85, 0],
        [0.95, 0.15],
        [0.95, 1.9],
        [0.8, 2.25],
        [0.3, 2.6],
        [0.3, 2.9],
        [0.01, 2.9],
      ],
      geo = new T.LatheGeometry(
        profile.map(([x, y]) => new T.Vector2(x, y)),
        36,
      ),
      home = geo.attributes.position.array.slice(),
      bottle = new T.Mesh(geo, simMat(T, 0xffb08a, 0.3, { transparent: true, opacity: 0.85, side: T.DoubleSide })),
      outside = Array.from({ length: 6 }, () => simArrow(S, 0x4fb0e8, 0.07)),
      inside = Array.from({ length: 6 }, () => simArrow(S, 0xff8a3d, 0.07));
    // the arrows inside show through the bottle
    inside.forEach((ar) =>
      ar.g.traverse(
        (o) => o.material && ((o.material.depthTest = false), (o.material.transparent = true), (o.renderOrder = 5)),
      ),
    );
    let cool = 30;
    scene.add(bottle, simShape(T, new T.CylinderGeometry(7, 7, 0.1, 48), 0x24365c, [0, -0.05, 0]));
    nxView(S, [0, 3.0, 8.6], [0, 1.5, 0], 6, 14);
    const tags = {
      bottle: nxTag(S, "Bottle", [-2.7, 2.6, 0]),
      out: nxTag(S, "Air outside", [2.8, 2.3, 0]),
      inn: nxTag(S, "Air inside", [0, -0.6, 0.3]),
      cap: nxTag(S, "Cap on", [1.9, 3.5, 0]),
    };
    const draw = () => {
      const tempC = 70 - (60 * cool) / 100,
        push = (100 * (273 + tempC)) / 343, // sealed when hot: the same push inside as outside; less as it cools
        dent = (100 - push) / 17.5,
        a = geo.attributes.position.array;
      for (let i = 0; i < a.length; i += 3) {
        const x = home[i],
          z = home[i + 2],
          y = home[i + 1],
          ang = Math.atan2(z, x),
          k = 1 - dent * 0.6 * (0.5 + 0.5 * Math.cos(3 * ang + y * 2.2)) * Math.sin(Math.PI * Math.min(1, y / 2.5));
        a[i] = x * k;
        a[i + 2] = z * k;
      }
      geo.attributes.position.needsUpdate = true;
      geo.computeVertexNormals();
      bottle.material.color.setHSL(0.06 + 0.5 * (cool / 100), 0.9 - cool / 300, 0.78);
      outside.forEach((ar, i) => {
        const side = i % 2 ? 1 : -1;
        ar.set(side * 2.5, 0.6 + Math.floor(i / 2) * 0.7, 0, -side * 1.3, 0, 0);
      });
      inside.forEach((ar, i) => {
        const side = i % 2 ? 1 : -1;
        ar.set(side * 0.1, 0.6 + Math.floor(i / 2) * 0.7, 0, side * 1.0 * (push / 100), 0, 0);
      });
      tags.inn.userData.set(`Air inside ${Math.round(tempC)} °C`);
      S.say(
        cool < 4
          ? "The bottle was sealed full of hot air, so inside and outside push the same. It keeps its shape."
          : "The air inside cools and pushes less. The air outside pushes just the same, and squashes the bottle. Nothing sucks it in.",
      );
    };
    S.slider("Cool the air", [0, 100, 30, 1], "%", (v) => ((cool = v), draw()));
  },
};

/* ---------- A straw with a hole ---------- */
SIMS["straw-hole"] = {
  title: "Why a straw with a hole does not work",
  run(S) {
    const { T, scene } = S,
      R = 1.3,
      LEVEL = 1.9,
      TOP = 4.6,
      HOLE = 3.7,
      juice = simShape(T, new T.CylinderGeometry(R - 0.04, R - 0.04, 1, 36), 0xf28a1e, [0, 0, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      inStraw = simShape(T, new T.CylinderGeometry(0.15, 0.15, 1, 12), 0xf28a1e, [0.3, 0, 0]),
      pushes = [-0.7, 0, 0.7].map(() => simArrow(S, 0x4fb0e8, 0.08)),
      strawPush = simArrow(S, 0x4fb0e8, 0.06),
      holePush = simArrow(S, 0x4fb0e8, 0.06),
      holeMark = simShape(T, new T.SphereGeometry(0.17, 12, 8), 0x111111, [0.43, HOLE, 0]);
    let sip = 50,
      hole = false;
    scene.add(
      juice,
      inStraw,
      holeMark,
      simShape(T, new T.CylinderGeometry(0.22, 0.22, TOP, 14, 1, true), 0xcfe6ff, [0.3, TOP / 2 + 0.1, 0], {
        transparent: true,
        opacity: 0.35,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(R, R, 2.6, 36, 1, true), 0xcfe6ff, [0, 1.3, 0], {
        transparent: true,
        opacity: 0.25,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(R, R, 0.1, 36), 0xcfe6ff, [0, 0, 0]),
      simShape(T, new T.CylinderGeometry(7, 7, 0.1, 48), 0x24365c, [0, -0.1, 0]),
    );
    nxView(S, [0, 3.2, 10.5], [0, 2.2, 0], 6, 16);
    const tags = {
      juice: nxTag(S, "Juice", [-2.7, 1.1, 0]),
      glass: nxTag(S, "Glass", [2.6, 1.0, 0]),
      straw: nxTag(S, "Straw", [2.2, 2.9, 0]),
      mouth: nxTag(S, "Your mouth", [0.3, TOP + 0.8, 0]),
      hole: nxTag(S, "Hole", [1.7, HOLE, 0]),
      push: nxTag(S, "Air pushes", [-2.9, LEVEL + 1.5, 0]),
    };
    const draw = () => {
      // air in the straw is pushed on less while you sip, unless a hole lets the outside air in
      const rise = hole ? 0 : (sip / 100) * (TOP - 0.3 - LEVEL),
        top = LEVEL + rise,
        less = hole ? 1 : 1 - (sip / 100) * 0.85;
      juice.scale.y = LEVEL;
      juice.position.y = LEVEL / 2;
      inStraw.scale.y = Math.max(top, 0.01);
      inStraw.position.set(0.3, top / 2, 0);
      pushes.forEach((a, i) => a.set((i - 1) * 0.7 - 0.1, LEVEL + 1.35, 0, 0, -1.2, 0));
      strawPush.set(0.3, top + 1.2, 0, 0, -(0.2 + 1.0 * less) * (top + 1.2 < TOP ? 1 : 0.8), 0);
      strawPush.g.visible = !hole && top + 0.9 < TOP;
      holePush.set(1.5, HOLE, 0, -0.9, 0, 0);
      holePush.g.visible = hole;
      holeMark.visible = tags.hole.visible = hole;
      tags.straw.position.y = 2.9;
      S.say(
        hole
          ? "Air pushes in at the hole, so the air in the straw pushes as much as outside. The juice stays down."
          : sip < 4
            ? "Sip to see the juice climb. Air pushes on the juice in the glass all the time."
            : "You sip, so the air in the straw pushes less. The air outside pushes the juice up the straw. Nothing pulls.",
      );
    };
    S.slider("Sip", [0, 100, 50, 1], "%", (v) => ((sip = v), draw()));
    S.toggle("Hole in the straw", false, (on) => ((hole = on), draw()));
  },
};

/* ---------- Border patterns: four moves ---------- */
const NX_MOVES = [
  { name: "Slide", say: "Slide: each flag is the one before, moved along. It never turns or flips." },
  { name: "Mirror", say: "Mirror: each flag is the mirror picture of the one before. It points the other way." },
  { name: "Turn", say: "Turn: each flag is the one before, turned half way round. It is upside down and backwards." },
  { name: "Glide", say: "Glide: flip it over the line and slide along. Footprints on a path do this." },
];
SIMS["border-moves"] = {
  title: "Four moves that make a border pattern",
  run(S) {
    const { T, scene } = S,
      D = 1.95,
      copies = [],
      guides = new T.Group(),
      motif = simSheet(T, 1.8, 1.8, 256, true),
      slides = Array.from({ length: 5 }, () => simArrow(S, 0xffe27a, 0.05));
    let move = 0,
      count = 4;
    // the flag: a pole, a flag that points right and a base, so that it can not be mistaken for its mirror or its turn
    const g = motif.g;
    g.fillStyle = "#e8453c";
    g.beginPath();
    g.moveTo(80, 40);
    g.lineTo(215, 90);
    g.lineTo(80, 140);
    g.closePath();
    g.fill();
    g.strokeStyle = "#f5f0e6";
    g.lineWidth = 12;
    g.lineCap = "round";
    g.beginPath();
    g.moveTo(80, 30);
    g.lineTo(80, 215);
    g.stroke();
    g.fillStyle = "#f2c94c";
    g.beginPath();
    g.arc(80, 215, 20, 0, 7);
    g.fill();
    motif.done();
    for (let i = 0; i < 5; i++) {
      const c = new T.Mesh(motif.mesh.geometry, motif.mesh.material);
      copies.push(c);
      scene.add(c);
    }
    scene.add(guides);
    nxView(S, [0, 0.4, 11.5], [0, 0, 0], 7, 16);
    const tags = {
      start: nxTag(S, "Start", [0, 1.6, 0]),
      copy: nxTag(S, "Copy", [D, 1.6, 0]),
      guide: nxTag(S, "Mirror line", [0, -1.95, 0]),
    };
    const draw = () => {
      const x0 = (-(count - 1) * D) / 2,
        line = (x, y, w, h) => {
          const b = simShape(T, new T.BoxGeometry(w, h, 0.02), 0xffffff, [x, y, -0.05], {
            transparent: true,
            opacity: 0.55,
          });
          guides.add(b);
        };
      copies.forEach((c, i) => {
        c.visible = i < count;
        c.position.set(x0 + i * D, 0, 0);
        c.scale.set(move === 1 && i % 2 ? -1 : 1, move === 3 && i % 2 ? -1 : 1, 1);
        c.rotation.z = move === 2 && i % 2 ? Math.PI : 0;
      });
      guides.clear();
      if (move === 1) for (let i = 1; i < count; i++) line(x0 + (i - 0.5) * D, 0, 0.04, 2.3);
      if (move === 3) line(0, 0, count * D, 0.04);
      if (move === 2)
        for (let i = 1; i < count; i++)
          guides.add(simShape(T, new T.TorusGeometry(0.12, 0.035, 8, 16), 0xffffff, [x0 + (i - 0.5) * D, 0, 0.05]));
      slides.forEach((a, i) =>
        move === 0 && i < count - 1 ? a.set(x0 + i * D + 0.6, -1.2, 0, D - 1.2, 0, 0) : a.set(0, 0, 0, 0, 0, 0),
      );
      tags.start.position.x = x0;
      tags.copy.position.x = x0 + D;
      tags.copy.visible = count > 1;
      tags.guide.userData.set(["Slide arrow", "Mirror line", "Turn point", "Glide line"][move]);
      tags.guide.position.x = x0 + D * 0.5;
      S.say(NX_MOVES[move].say);
    };
    const moves = S.buttons(NX_MOVES.map((mv, i) => [mv.name, () => ((move = i), elfChosen(moves, i), draw())]));
    elfChosen(moves, 0);
    S.slider("Copies", [1, 5, 4, 1], "", (v) => ((count = v), draw()));
  },
};
