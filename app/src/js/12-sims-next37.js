/* 3D scenes about electricity and magnets: electricity makes magnets, magnets make electricity, and the Earth as a magnet
   (list: app/content/3d_sims/batch06.md). Engine and the way a scene is written: 12-sim-engine.js. Shared pieces:
   12-sims-00-shared.js, the magnet field engine (magPoles, magTrace, magDraw, magNeedles, magArrowheads in
   12-sims-magnets.js), life4Name and life4Lift (12-sims-life4.js), DEG (12-sims-seasons.js). Everything here that is not a
   scene starts with n37. Field lines and field arrows are a way of drawing a field, and the scenes say so. */

const N37_NORTH = 0xe5484d,
  N37_SOUTH = 0x3b6fd9,
  N37_COPPER = 0xd9822b,
  N37_IRON = 0x8a93a3,
  N37_FIELD = 0x7fd6ff,
  N37_PUSH = 0xffd23f,
  N37_FLOW = 0xff8a3d,
  N37_YOU = 0x6fd08c,
  N37_DARK = 0x2f3a4f;
// the view: from `at`, looking at the middle, with the picture lifted clear of the text panel
const n37View = (S, at = [0, 0, 10.5]) => {
  const far = Math.hypot(...at);
  S.camera.position.set(...at);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = far * 0.5;
  S.orbit.maxDistance = far * 1.7;
  life4Lift(S);
};
// a name tag of the size used in these scenes
const n37Tag = (S, text, at) => life4Name(S, text, at, 0.52);
// new words on a name tag, with the letters kept the same size (a tag is made for the words it starts with)
const n37Retag = (tag, text) => {
  tag.scale.multiplyScalar(Math.max(1, text.length / 12.5) / Math.max(1, tag.userData.text.length / 12.5));
  tag.userData.set(text);
};
// a plain colour that needs no light
const n37Flat = (T, color, opacity = 1) =>
  new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, depthWrite: opacity >= 1, side: T.DoubleSide });
// a shape put in the scene
const n37Add = (S, geo, mat, at = [0, 0, 0]) => {
  const mesh = simAt(new S.T.Mesh(geo, mat), ...at);
  S.scene.add(mesh);
  return mesh;
};
// a flat box of one plain colour, and a box that takes the light
const n37Box = (S, size, color, at, opacity) =>
  n37Add(S, new S.T.BoxGeometry(...size), n37Flat(S.T, color, opacity), at);
const n37Block = (S, size, color, at) => n37Add(S, new S.T.BoxGeometry(...size), simMat(S.T, color, 0.6), at);
const n37Disc = (S, r, color, at, opacity) =>
  n37Add(S, new S.T.CircleGeometry(r, 48), n37Flat(S.T, color, opacity), at);
const n37Ball = (S, r, color, at) => n37Add(S, new S.T.SphereGeometry(r, 20, 14), simMat(S.T, color, 0.5), at);
// a wire or rod between two points that stay where they are
const n37Line = (S, a, b, r, color) => {
  const rod = simRod(S.T, a, b, r, simMat(S.T, color, 0.45));
  S.scene.add(rod);
  return rod;
};
// a rod that turns about one of its ends (a switch arm, a meter needle): `len` long, lying to the right when not turned
const n37Arm = (S, len, r, color, at) => {
  const geo = new S.T.CylinderGeometry(r, r, len, 10);
  geo.rotateZ(-Math.PI / 2).translate(len / 2, 0, 0);
  return n37Add(S, geo, simMat(S.T, color, 0.45), at);
};
// one end of a magnet: a block, red for north and blue for south, with its name on the front. Gives the name tag
const n37Pole = (S, north, at, size) => {
  n37Block(S, size, north ? N37_NORTH : N37_SOUTH, at);
  return n37Tag(S, north ? "N pole" : "S pole", [at[0], at[1], at[2] + size[2] / 2 + 0.1]);
};
// a cell lying down, with its knob (the + end) to the right; turn the group to flip it
const n37Cell = (S, at) => {
  const { T } = S,
    g = new T.Group(),
    body = new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 0.7, 16), simMat(T, 0x3fa7a0, 0.5)),
    knob = new T.Mesh(new T.CylinderGeometry(0.08, 0.08, 0.14, 12), simMat(T, 0xe8c15a, 0.3));
  body.rotation.z = knob.rotation.z = Math.PI / 2;
  knob.position.x = 0.42;
  g.add(body, knob);
  S.scene.add(simAt(g, ...at));
  return g;
};
// one compass needle: gives turn(bx, by, bz), which points its red end along that arrow
const n37Needle = (S, at, size) => {
  const needle = magNeedles(S.T, [at], size);
  S.scene.add(needle.group);
  return (bx, by, bz = 0) => needle.aim(() => [bx, by, bz]);
};
// a lamp that can glow: gives glow(k), with k from 0 (dark) to 1 (full)
const n37Lamp = (S, r, at) => {
  const lamp = n37Add(S, new S.T.SphereGeometry(r, 20, 14), n37Flat(S.T, 0x3a3320), at),
    lit = new S.T.Color(0xfff2a8);
  return (k) => lamp.material.color.set(0x3a3320).lerp(lit, simClamp(k));
};
// buttons of which one is chosen; marks the chosen one
const n37Chips = (S, names, start, pick) => {
  const mark = (i) => chips.forEach((b, j) => b.setAttribute("aria-pressed", i === j)),
    chips = S.buttons(names.map((name, i) => [name, () => (mark(i), pick(i))]));
  mark(start);
};
// a loop of wire that turns about the line that runs towards the child. Side A (orange) starts on the right and side B
// (green) on the left; the two leads come forward to z = 1.7. Gives the group to turn
const N37_SIDE_A = 0xff8a3d,
  N37_SIDE_B = 0x6fd08c;
const n37Loop = (S, R, at) => {
  const { T } = S,
    g = new T.Group();
  [
    [[R, 0, -1], [R, 0, 1], N37_SIDE_A],
    [[-R, 0, -1], [-R, 0, 1], N37_SIDE_B],
    [[-R, 0, -1], [R, 0, -1], 0xc9b39a],
    [[R, 0, 1], [0.3, 0, 1], 0xc9b39a],
    [[-R, 0, 1], [-0.3, 0, 1], 0xc9b39a],
    [[0.3, 0, 1], [0.3, 0, 1.7], 0xc9b39a],
    [[-0.3, 0, 1], [-0.3, 0, 1.7], 0xc9b39a],
  ].forEach(([a, b, color]) => g.add(simRod(T, a, b, 0.07, simMat(T, color, 0.4))));
  S.scene.add(simAt(g, ...at));
  return g;
};
// a board with a graph on it: gives plot(curve, dot), where curve(k) is the height (−1 to 1) at k (0 to 1) across the
// board, and dot is the k where the marker sits
const n37Graph = (S, [w, h], at) => {
  const sheet = simSheet(S.T, w, h, 400, true),
    { g, W, H } = sheet;
  S.scene.add(simAt(sheet.mesh, ...at));
  return (curve, dot) => {
    const y = (k) => H / 2 - curve(k) * H * 0.42;
    g.clearRect(0, 0, W, H);
    g.fillStyle = "#141b2c";
    g.fillRect(0, 0, W, H);
    g.strokeStyle = "#8a93a3";
    g.lineWidth = 3;
    g.beginPath();
    g.moveTo(0, H / 2);
    g.lineTo(W, H / 2);
    g.stroke();
    g.strokeStyle = "#ffd23f";
    g.lineWidth = 7;
    g.beginPath();
    for (let i = 0; i <= 80; i++) g[i ? "lineTo" : "moveTo"]((i / 80) * W, y(i / 80));
    g.stroke();
    g.fillStyle = "#ffffff";
    g.beginPath();
    g.arc(dot * W, y(dot), 14, 0, 7);
    g.fill();
    sheet.done();
  };
};

/* ---------- electricity makes magnets ---------- */
SIMS["oersted-wire"] = {
  title: "A current turns the compasses",
  run(S) {
    const { T, scene } = S,
      spots = Array.from({ length: 8 }, () => [0, 0.15, 0]),
      needles = magNeedles(T, spots, 0.9),
      flow = simArrow(S, N37_FLOW, 0.08),
      ring = magDraw(
        T,
        [
          {
            pts: Array.from({ length: 48 }, (_, k) => [Math.cos((k * Math.PI) / 24), 0, -Math.sin((k * Math.PI) / 24)]),
            closed: true,
          },
        ],
        N37_FIELD,
        0.02,
        1.2,
      ),
      cell = n37Cell(S, [2.3, 0.25, 2.7]),
      flowTag = n37Tag(S, "Current up", [1.5, 2.6, 0]),
      ringTag = n37Tag(S, "Field (drawn)", [0, 0.6, 0]),
      needleTag = n37Tag(S, "Compass", [0, 0, 0]);
    let amps = 4,
      cm = 2,
      flip = false;
    scene.add(needles.group, ring);
    n37Add(S, new T.CylinderGeometry(4.1, 4.1, 0.1, 48), simMat(T, 0xf3ead6, 0.9), [0, -0.05, 0]);
    n37Line(S, [0, -1.2, 0], [0, 3.3, 0], 0.08, N37_COPPER);
    n37Tag(S, "Wire", [-0.8, 3.1, 0]);
    n37Tag(S, "Batteries", [2.3, 0.75, 2.7]);
    simArrow(S, 0x3d6fd0, 0.06).set(-3.4, 0.1, 1.0, 0, 0, -2.0);
    n37Tag(S, "North", [-3.4, 0.5, -1.4]);
    n37View(S, [0, 6.6, 8.2]);
    const draw = () => {
      const far = 0.9 + cm * 0.45,
        way = flip ? -1 : 1,
        wire = (20 * amps) / cm; // the wire's field in millionths of a tesla; the Earth's along the ground is about 40
      spots.forEach((p, k) => {
        p[0] = far * Math.cos((k / 8) * 2 * Math.PI + 0.39);
        p[2] = far * Math.sin((k / 8) * 2 * Math.PI + 0.39);
      });
      needles.aim((x, y, z) => {
        const r = Math.hypot(x, z);
        return [(way * wire * z) / r, 0, -40 - (way * wire * x) / r];
      });
      ring.visible = amps > 0;
      ring.scale.setScalar(far + 0.55);
      ring.position.y = 0.5;
      ring.rotation.x = flip ? Math.PI : 0;
      ringTag.position.set(-(far + 0.9) * 0.75, 0.9, (far + 0.9) * 0.7);
      ringTag.visible = amps > 0;
      needleTag.position.set(spots[6][0] + 1.0, 0.6, spots[6][2]);
      cell.rotation.y = flip ? Math.PI : 0;
      flow.set(0.4, flip ? 2.9 : 1.2, 0, 0, amps ? (flip ? -1.7 : 1.7) : 0, 0);
      n37Retag(flowTag, !amps ? "No current" : flip ? "Current down" : "Current up");
      S.say(
        !amps
          ? "No current: every needle points north, along the Earth's field."
          : wire < 25
            ? "This far out the wire's field is weaker than the Earth's, so the needles stay close to north."
            : flip
              ? "The battery's ends are swapped, so the ring of needles points in the opposite direction. 'Current' is drawn from + to −, by an old choice."
              : "The current makes a field that goes round the wire, so the needles try to make a ring. Nearer the wire the field is stronger.",
      );
    };
    S.slider("Current", [0, 5, 4, 0.5], " A", (v) => ((amps = v), draw()));
    S.slider("How far", [1, 6, 2, 0.5], " cm", (v) => ((cm = v), draw()));
    S.toggle("Swap battery ends", false, (on) => ((flip = on), draw()));
  },
};

SIMS["nail-electromagnet"] = {
  title: "A nail, a coil and some pins",
  run(S) {
    const { T, scene } = S,
      X = -2.4,
      nail = n37Add(S, new T.CylinderGeometry(0.13, 0.13, 2.05, 14), simMat(T, N37_IRON, 0.4), [X, 1.4, 0]),
      head = n37Add(S, new T.CylinderGeometry(0.3, 0.3, 0.08, 18), nail.material, [X, 2.45, 0]),
      tip = n37Add(S, new T.ConeGeometry(0.13, 0.3, 14), nail.material, [X, 0.22, 0]),
      rings = Array.from({ length: 12 }, (_, k) =>
        n37Add(S, new T.TorusGeometry(0.27, 0.05, 8, 20), simMat(T, N37_COPPER, 0.4), [X, 2.05 - k * 0.115, 0]),
      ),
      pins = Array.from({ length: 12 }, () =>
        n37Add(S, new T.CylinderGeometry(0.045, 0.045, 0.5, 8), simMat(T, 0xdfe6f0, 0.3)),
      ),
      cells = [0, 1, 2].map((i) => n37Cell(S, [-4.3, 1.9 - i * 0.5, 0])),
      arm = n37Arm(S, 0.55, 0.05, N37_COPPER, [-3.7, 0.5, 0]),
      patches = magArrowheads(T, 24, 0.42, N37_PUSH),
      angles = Array.from({ length: 24 }, simRandom(11)),
      turn = n37Needle(S, [X + 1.35, -0.75, 0], 0.8),
      nailTag = n37Tag(S, "Iron nail", [X + 1.2, 1.95, 0]),
      ends = [n37Tag(S, "S pole", [X + 0.95, 2.55, 0]), n37Tag(S, "N pole", [X + 0.95, 0.3, 0])],
      pinTag = n37Tag(S, "Pins up: 0", [X - 1.6, -0.9, 0]),
      insideTag = n37Tag(S, "Inside: nail", [2.85, 2.55, 0]),
      patchTag = n37Tag(S, "Arrow = patch", [2.85, -0.45, 0]);
    let coils = 20,
      stack = 1,
      on = true,
      iron = true,
      flip = false;
    tip.rotation.x = Math.PI;
    rings.forEach((r) => (r.rotation.x = Math.PI / 2));
    scene.add(patches.mesh);
    n37Box(S, [3.7, 2.7, 0.05], 0x1b2333, [2.85, 0.95, -0.2], 0.9);
    n37Box(S, [10, 0.2, 1], 0x4a5568, [0, -2.2, 0]);
    n37Line(S, [-4.0, 1.9, 0], [X - 0.27, 2.05, 0], 0.035, N37_COPPER);
    n37Line(S, [-4.0, 0.9, 0], [-3.7, 0.5, 0], 0.035, N37_COPPER);
    n37Line(S, [-3.15, 0.5, 0], [X - 0.27, 0.78, 0], 0.035, N37_COPPER);
    n37Tag(S, "Batteries", [-4.3, 2.6, 0]);
    n37Tag(S, "Switch", [-3.5, 0.05, 0]);
    n37Tag(S, "Coil", [X + 0.85, 1.35, 0]);
    n37Tag(S, "Compass", [X + 2.0, -1.3, 0]);
    n37View(S);
    const draw = () => {
      const push = on ? coils * stack : 0, // turns × cells
        lined = iron ? simClamp(push / 100) : 0,
        up = iron ? Math.round(lined * 12) : push >= 80 ? 1 : 0,
        way = flip ? -1 : 1;
      rings.forEach((r, k) => (r.visible = k < coils / 5));
      cells.forEach((c, i) => ((c.visible = i < stack), (c.rotation.z = (Math.PI / 2) * way)));
      arm.rotation.z = on ? 0 : 0.7;
      nail.material.color.set(iron ? N37_IRON : 0xe2b93b);
      head.visible = iron;
      pins.forEach((pin, k) => {
        const [c, row] = [k % 4, Math.floor(k / 4)];
        if (k < up) simAt(pin, X + (c - 1.5) * 0.24, -0.25 - row * 0.5, 0).rotation.z = (c - 1.5) * 0.25;
        else simAt(pin, X + (k - 5.5) * 0.36, -2.0, 0).rotation.z = Math.PI / 2 + ((k % 3) - 1) * 0.3;
      });
      angles.forEach((a, k) => {
        const turnTo = simMix((a - 0.5) * 2 * Math.PI, -way * (Math.PI / 2), lined);
        patches.put(
          k,
          [1.45 + (k % 6) * 0.56, 1.85 - Math.floor(k / 6) * 0.6, 0],
          [Math.cos(turnTo), Math.sin(turnTo), 0],
        );
      });
      patches.done();
      patches.mesh.visible = iron;
      ends.forEach((tag, i) => {
        tag.visible = push > 0;
        n37Retag(tag, (i === 1) === !flip ? "N pole" : "S pole");
      });
      if (push > 0) turn(way * 1.35, way * -0.95);
      else turn(-0.3, 1);
      n37Retag(nailTag, iron ? "Iron nail" : "Pencil");
      n37Retag(pinTag, `Pins up: ${up}`);
      n37Retag(insideTag, iron ? "Inside: nail" : "Inside: pencil");
      n37Retag(patchTag, !iron ? "No patches" : lined >= 1 ? "All lined up" : "Arrow = patch");
      S.say(
        !on
          ? "Switched off, the pins drop. The batteries, wire and nail are all still there: the magnet was the moving charge."
          : !coils
            ? "No turns of wire round the nail, so no magnet. Wind some on."
            : !iron
              ? "A coil on a pencil is a weak magnet. The iron nail's own tiny magnet patches are what make it strong."
              : lined >= 1
                ? "Every patch in the nail is lined up, so more turns or batteries add almost nothing. That is the ceiling."
                : "More turns or more batteries line up more patches in the nail, and more pins hang on. Each arrow stands for a patch of many atoms.",
      );
    };
    S.slider("Turns", [0, 60, 20, 10], "", (v) => ((coils = v), draw()));
    S.slider("Batteries", [1, 3, 1, 1], "", (v) => ((stack = v), draw()));
    S.toggle("Switch on", true, (v) => ((on = v), draw()));
    S.toggle("Iron nail", true, (v) => ((iron = v), draw()));
    S.toggle("Swap battery ends", false, (v) => ((flip = v), draw()));
  },
};

SIMS["jumping-foil"] = {
  title: "The foil that jumps sideways",
  run(S) {
    const { T, scene } = S,
      strip = n37Add(S, new T.BufferGeometry(), simMat(T, 0xdfe6f0, 0.3, { metalness: 0.5 })),
      magnet = new T.Group(),
      halves = [0, 1, 2, 3].map((i) => {
        const half = new T.Mesh(new T.BoxGeometry(1.8, 0.3, 1.5), simMat(T, N37_NORTH, 0.6));
        half.position.y = -1.0 - i * 0.31;
        magnet.add(half);
        return half;
      }),
      field = [-0.6, 0, 0.6].map(() => simArrow(S, N37_FIELD, 0.045)),
      flow = simArrow(S, N37_FLOW, 0.07),
      push = simArrow(S, N37_PUSH, 0.09),
      cell = n37Cell(S, [-1.6, -0.9, 2.4]),
      poleTag = n37Tag(S, "N pole", [0, 0, 0]),
      flowTag = n37Tag(S, "Current", [0, 0, 0]),
      pushTag = n37Tag(S, "Push", [0, 0, 0]);
    let amps = 2,
      tilt = 0,
      flipCell = false,
      flipMagnet = false,
      two = false;
    scene.add(simAt(magnet, 0, 0.6, 0));
    [-2.4, 2.4].forEach((z) => n37Line(S, [0, -0.9, z], [0, 0.6, z], 0.05, N37_DARK));
    n37Tag(S, "Foil strip", [-1.3, 0.1, 2.5]);
    n37Tag(S, "Field (drawn)", [-1.9, 1.6, 0]);
    n37Tag(S, "Batteries", [-1.6, -1.35, 2.4]);
    n37View(S, [2.4, 3.6, 6.4]);
    const draw = () => {
      const [cos, sin] = [Math.cos(tilt * DEG), Math.sin(tilt * DEG)],
        north = flipMagnet ? -1 : 1, // +1: the north face looks at the strip, so the field at the strip points away from it
        along = flipCell ? -1 : 1, // +1: the current runs towards the child
        force = -along * amps * north * cos * (two ? 2 : 1), // current × field, across both
        bow = simClamp(force * 0.25, -1.4, 1.4),
        arrow = simClamp(force * 0.45, -2, 2);
      simReshape(
        strip,
        simPipe(
          T,
          [
            [0, 0.6, -2.4],
            [bow * 0.8, 0.6, -1.2],
            [bow, 0.6, 0],
            [bow * 0.8, 0.6, 1.2],
            [0, 0.6, 2.4],
          ],
          0.06,
          24,
        ),
      );
      magnet.rotation.x = tilt * DEG;
      halves.forEach((half, i) => {
        half.visible = two || i < 2;
        half.material.color.set((i % 2 === 0) === !flipMagnet ? N37_NORTH : N37_SOUTH);
      });
      field.forEach((a, k) =>
        a.set((k - 1) * 0.6, 0.6 - north * cos * 0.75, -north * sin * 0.75, 0, north * cos * 1.6, north * sin * 1.6),
      );
      poleTag.position.set(1.5, 0.6 - cos * 0.85 - sin * 0.3, -sin * 0.85);
      n37Retag(poleTag, flipMagnet ? "S pole" : "N pole");
      cell.rotation.y = flipCell ? Math.PI : 0;
      flow.set(bow, 1.0, -along, 0, 0, amps ? along * 2 : 0);
      flowTag.position.set(bow + 1.1, 1.35, -1.5);
      n37Retag(flowTag, amps ? "Current" : "No current");
      push.set(bow, 0.6, 0, arrow, 0, 0);
      pushTag.position.set(bow + arrow + Math.sign(arrow || 1) * 0.6, 0.6, 0.5);
      n37Retag(pushTag, Math.abs(arrow) > 0.06 ? "Push" : "No push");
      S.say(
        !amps
          ? "No current, no push. Foil is not pulled by a magnet, so the magnet alone does nothing to the strip."
          : cos < 0.1
            ? "The magnet is at the end now, so its field runs along the strip, and the push is gone. Only a field across the current pushes."
            : flipCell && flipMagnet
              ? "Both are flipped, and the strip jumps the first way again. The push is across the current and across the field."
              : "The strip jumps sideways: not towards the magnet, and not along the current. Swap the batteries' ends or flip the magnet and it jumps the other way.",
      );
    };
    S.slider("Current", [0, 3, 2, 0.25], " A", (v) => ((amps = v), draw()));
    S.slider("Turn magnet", [0, 90, 0, 5], "°", (v) => ((tilt = v), draw()));
    S.toggle("Swap battery ends", false, (v) => ((flipCell = v), draw()));
    S.toggle("Flip magnet", false, (v) => ((flipMagnet = v), draw()));
    S.toggle("2 magnets", false, (v) => ((two = v), draw()));
  },
};

SIMS["split-ring-motor"] = {
  title: "A loop that keeps turning: the motor",
  run(S) {
    const { T } = S,
      R = 1.6,
      Y = 0.1,
      loop = n37Loop(S, R, [0, Y, 0]),
      pushes = [simArrow(S, N37_PUSH, 0.08), simArrow(S, N37_PUSH, 0.08)],
      pushTags = [n37Tag(S, "Push", [0, 0, 0]), n37Tag(S, "Push", [0, 0, 0])],
      sideTags = [n37Tag(S, "A: to you", [0, 0, 0]), n37Tag(S, "B: away", [0, 0, 0])],
      ringTag = n37Tag(S, "Split ring", [-1.6, -0.7, 1.7]);
    let amps = 2,
      turned = 20 * DEG,
      speed = 0,
      swap = true,
      go = !S.calm;
    [N37_SIDE_A, N37_SIDE_B].forEach((color, i) => {
      const half = new T.Mesh(new T.TorusGeometry(0.3, 0.09, 8, 16, Math.PI * 0.85), simMat(T, color, 0.4));
      half.position.z = 1.7;
      half.rotation.z = i * Math.PI - Math.PI * 0.425;
      loop.add(half);
    });
    n37Pole(S, true, [-3.7, Y, 0], [1, 2.2, 2]);
    n37Pole(S, false, [3.7, Y, 0], [1, 2.2, 2]);
    simArrow(S, N37_FIELD, 0.05).set(-4.1, 1.6, 0, 1.9, 0, 0);
    n37Tag(S, "Field (drawn)", [-3.2, 2.0, 0]);
    [-1, 1].forEach((side) => {
      n37Block(S, [0.2, 0.42, 0.3], N37_DARK, [side * 0.52, Y, 1.7]);
      n37Line(S, [side * 0.62, Y, 1.7], [side * 0.62, -1.9, 1.7], 0.035, N37_COPPER);
    });
    n37Cell(S, [0, -1.9, 1.7]);
    n37Tag(S, "Brush", [1.5, -0.7, 1.7]);
    n37Tag(S, "Battery", [0, -2.4, 1.7]);
    n37View(S, [1.4, 1.4, 10.3]);
    // +1 when the current in side A comes towards the child. With the split ring, side A is fed from whichever brush it
    // is next to, so the current in it swaps as the loop passes upright
    const feed = () => (swap ? Math.sign(Math.cos(turned)) || 1 : 1);
    const draw = () => {
      const [cos, sin] = [Math.cos(turned), Math.sin(turned)],
        way = feed();
      loop.rotation.z = turned;
      [1, -1].forEach((side, i) => {
        const [x, y] = [side * R * cos, Y + side * R * sin],
          up = side * way * amps * 0.35; // current towards the child, in a field to the right, is pushed up
        pushes[i].set(x, y, 0, 0, up, 0);
        pushTags[i].visible = amps > 0;
        pushTags[i].position.set(x, y + up + Math.sign(up || 1) * 0.3, 0);
        sideTags[i].position.set(x + side * cos * 0.2, y - Math.sign(up || 1) * 0.4, 1.1);
        n37Retag(sideTags[i], `${"AB"[i]}: ${!amps ? "no current" : side * way > 0 ? "to you" : "away"}`);
      });
      n37Retag(ringTag, swap ? "Split ring" : "No swap");
      S.say(
        !amps
          ? "No current, no push. A motor turns only while charge flows through the loop."
          : swap
            ? "The pushes on the two sides turn the loop. As it passes upright the split ring swaps the current, so the turning goes on the same way."
            : "Without the swap, the same pushes turn the loop back once it passes upright. It rocks and stops standing up.",
      );
    };
    S.slider("Current", [0, 3, 2, 0.25], " A", (v) => ((amps = v), draw()));
    S.slider("Loop angle", [0, 360, 20, 5], "°", (v) => ((turned = v * DEG), (speed = 0), draw()));
    S.toggle("Swap current", true, (v) => ((swap = v), draw()));
    if (!S.calm) S.toggle("Go", true, (v) => ((go = v), (speed = 0)));
    S.frame((dt) => {
      if (!go) return;
      speed += (4 * amps * feed() * Math.cos(turned) - 1.2 * speed) * dt;
      turned += speed * dt;
      draw();
    });
  },
};

SIMS["two-wires-push-pull"] = {
  title: "Two wires that push and pull",
  run(S) {
    const { T, scene } = S,
      strips = [0, 1].map(() => n37Add(S, new T.BufferGeometry(), simMat(T, 0xdfe6f0, 0.3, { metalness: 0.5 }))),
      flows = [simArrow(S, N37_FLOW, 0.06), simArrow(S, N37_FLOW, 0.06)],
      pushes = [simArrow(S, N37_PUSH, 0.08), simArrow(S, N37_PUSH, 0.08)],
      ring = magDraw(
        T,
        [
          {
            pts: Array.from({ length: 48 }, (_, k) => [Math.cos((k * Math.PI) / 24), 0, -Math.sin((k * Math.PI) / 24)]),
            closed: true,
          },
        ],
        N37_FIELD,
        0.02,
        1.3,
      ),
      names = [n37Tag(S, "Wire 1", [0, 2.75, 0]), n37Tag(S, "Wire 2", [0, 2.75, 0])],
      ringTag = n37Tag(S, "Wire 1's field", [0, 0, 0]),
      pushTag = n37Tag(S, "Push", [0, 0, 0]),
      flowTag = n37Tag(S, "Current", [0, 0, 0]);
    let amps = 3,
      cm = 2,
      flip = false;
    scene.add(ring);
    n37Block(S, [7, 0.25, 0.5], N37_DARK, [0, 2.35, 0]);
    n37Tag(S, "Push drawn big", [3.2, -0.2, 0]);
    n37View(S, [0, 3, 10]);
    const draw = () => {
      const gap = cm * 0.75,
        pull = flip ? -1 : 1, // +1: the two currents run the same way, and the wires pull together
        bend = Math.min((amps * amps * 0.06) / cm, gap / 2 - 0.1, 0.9) * pull;
      [-1, 1].forEach((side, i) => {
        const x = (side * gap) / 2,
          way = i && flip ? -1 : 1;
        simReshape(
          strips[i],
          simPipe(
            T,
            [
              [x, 2.3, 0],
              [x - side * bend * 0.8, 1.2, 0],
              [x - side * bend, 0.1, 0],
              [x - side * bend * 0.8, -1.0, 0],
              [x, -2.0, 0],
            ],
            0.05,
            24,
          ),
        );
        flows[i].set(x + side * 0.45, way > 0 ? 0.9 : 2.0, 0, 0, amps ? way * 1.1 : 0, 0);
        pushes[i].set(x - side * bend, 0.1, 0.1, -side * pull * amps * amps * 0.12, 0, 0);
        names[i].position.x = x + side * 0.7;
      });
      ring.visible = ringTag.visible = amps > 0;
      simAt(ring, -gap / 2, -1.2, 0).scale.setScalar(gap);
      ringTag.position.set(-gap / 2 - 1.2, -1.75, gap);
      pushTag.position.set(0, 0.6, 0.2);
      n37Retag(pushTag, !amps ? "No push" : flip ? "Pushed apart" : "Pulled closer");
      flowTag.position.set(gap / 2 + 1.5, 1.45, 0);
      n37Retag(flowTag, amps ? "Current" : "No current");
      S.say(
        !amps
          ? "No current, no field, no push. The wires hang straight."
          : flip
            ? "The currents run opposite ways, so the wires push each other apart. Each wire sits in the other's field."
            : "The currents run the same way, so the wires pull together. Each wire sits in the other's field, and the two pushes are equal.",
      );
    };
    S.slider("Current", [0, 5, 3, 0.5], " A", (v) => ((amps = v), draw()));
    S.slider("Gap", [1, 4, 2, 0.25], " cm", (v) => ((cm = v), draw()));
    S.toggle("Flip wire 2", false, (v) => ((flip = v), draw()));
  },
};

SIMS["speaker-cone"] = {
  title: "How a loudspeaker shakes the air",
  run(S) {
    const { T, scene } = S,
      [COLS, ROWS] = [26, 7],
      air = new T.InstancedMesh(new T.SphereGeometry(0.06, 8, 6), n37Flat(T, 0xbfe3ff), COLS * ROWS),
      m = new T.Matrix4(),
      cone = new T.Group(),
      coilTag = n37Tag(S, "Coil: pushed out", [-2.6, -1.0, 0]),
      coneTag = n37Tag(S, "Cone", [-1.4, 2.5, 0]);
    let loud = 2,
      pitch = 2,
      step = 0.15,
      clock = 0;
    air.frustumCulled = false;
    scene.add(air, cone);
    // the magnet, cut through: a ring round an iron middle, with a narrow gap that the coil sits in
    n37Box(S, [0.4, 2.6, 0.3], N37_IRON, [-4.5, 0.6, 0]);
    n37Box(S, [1.1, 0.7, 0.3], N37_NORTH, [-3.75, 1.55, 0]);
    n37Box(S, [1.1, 0.7, 0.3], N37_NORTH, [-3.75, -0.35, 0]);
    n37Box(S, [1.5, 0.6, 0.3], N37_IRON, [-3.55, 0.6, 0]);
    [0.42, -0.42].forEach((y) => {
      for (let k = 0; k < 4; k++)
        cone.add(
          simAt(new T.Mesh(new T.CircleGeometry(0.07, 12), n37Flat(T, N37_COPPER)), -3.35 + k * 0.18, 0.6 + y, 0.2),
        );
      cone.add(simRod(T, [-2.75, 0.6 + y, 0], [-1.1, 0.6 + y * 4.2, 0], 0.05, n37Flat(T, 0xf3ead6)));
    });
    cone.add(simRod(T, [-2.75, 1.02, 0], [-2.75, 0.18, 0], 0.05, n37Flat(T, 0xf3ead6)));
    n37Tag(S, "Ring magnet", [-3.9, 2.5, 0]);
    n37Tag(S, "Air", [2.6, 2.5, 0]);
    n37Tag(S, "Slowed down", [2.6, -1.9, 0]);
    n37View(S);
    const draw = () => {
      const phase = (clock + step) * 2 * Math.PI,
        out = Math.sin(phase) * loud * 0.09;
      cone.position.x = out;
      for (let i = 0; i < COLS * ROWS; i++) {
        const x = -0.7 + (i % COLS) * 0.22,
          shake = Math.sin(phase - (x + 0.7) * pitch * 1.3) * loud * 0.09;
        air.setMatrixAt(i, m.makeTranslation(x + shake, -1.2 + Math.floor(i / COLS) * 0.55, 0));
      }
      air.instanceMatrix.needsUpdate = true;
      coilTag.position.x = -2.6 + out;
      coneTag.position.x = -1.4 + out;
      n37Retag(coilTag, out >= 0 ? "Coil: pushed out" : "Coil: pulled in");
      S.say(
        loud < 1
          ? "A small current moves the coil and cone only a little: a soft sound."
          : pitch > 3
            ? "The current swaps faster, so the cone shakes faster and the squeezes of air sit closer together: a higher note."
            : "The current runs one way, then the other, so the magnet pushes the coil out, then in. The cone shakes the air, and the squeezes travel away as sound.",
      );
    };
    S.slider("Loud", [0.5, 3, 2, 0.25], "", (v) => ((loud = v), draw()));
    S.slider("Pitch", [1, 4, 2, 0.25], "", (v) => ((pitch = v), draw()));
    S.slider("Time", [0, 1, 0.15, 0.025], "", (v) => ((step = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt * 0.35 * pitch;
      draw();
    });
  },
};

/* ---------- magnets make electricity ---------- */
SIMS["loop-generator"] = {
  title: "Turn a loop, make a current",
  run(S) {
    const [CX, CY, R] = [-2.6, 0.4, 1.2],
      loop = n37Loop(S, R, [CX, CY, 0]),
      plot = n37Graph(S, [4.0, 2.3], [2.9, 1.35, 0]),
      glow = n37Lamp(S, 0.42, [2.9, -1.2, 0]),
      link = n37Line(S, [0.3, -1.2, 0], [1.1, -1.2, 0], 0.04, N37_COPPER),
      yours = simArrow(S, N37_YOU, 0.07),
      back = simArrow(S, N37_PUSH, 0.08),
      yoursTag = n37Tag(S, "Your push", [0, 0, 0]),
      backTag = n37Tag(S, "Push back", [0, 0, 0]),
      lampTag = n37Tag(S, "Lamp", [2.9, -1.95, 0]);
    let fast = 2,
      turned = 30 * DEG,
      joined = true;
    loop.add(simRod(S.T, [0, 0, 1.7], [0, 0, 2.3], 0.06, simMat(S.T, N37_DARK)));
    n37Pole(S, true, [CX - 1.85, CY, 0], [0.5, 1.8, 1]);
    n37Pole(S, false, [CX + 1.85, CY, 0], [0.5, 1.8, 1]);
    simArrow(S, N37_FIELD, 0.05).set(CX - 1.5, 1.85, 0, 3, 0, 0);
    n37Tag(S, "Field (drawn)", [CX, 2.3, 0]);
    n37Line(S, [CX, -1.2, 0], [0.3, -1.2, 0], 0.04, N37_COPPER);
    n37Line(S, [1.1, -1.2, 0], [2.5, -1.2, 0], 0.04, N37_COPPER);
    n37Tag(S, "Volts", [1.5, 2.25, 0.1]);
    n37Tag(S, "One way", [4.1, 2.25, 0.1]);
    n37Tag(S, "Other way", [4.0, 0.45, 0.1]);
    n37Tag(S, "One full turn", [2.9, -0.1, 0]);
    n37View(S, [0, 0.6, 10.45]);
    const draw = () => {
      const [cos, sin] = [Math.cos(turned), Math.sin(turned)],
        volts = fast * cos, // most when the loop lies flat: its sides then cut straight across the field
        amps = joined ? volts : 0,
        once = (turned / (2 * Math.PI)) % 1;
      loop.rotation.z = turned;
      plot((k) => (fast / 3) * Math.cos(k * 2 * Math.PI), once);
      glow(Math.abs(amps) / 2.2);
      link.visible = joined;
      yours.set(CX + R * cos, CY + R * sin, 0.3, -sin * fast * 0.4, cos * fast * 0.4, 0);
      yoursTag.visible = fast > 0;
      yoursTag.position.set(CX + R * cos - sin * (fast * 0.4 + 0.5), CY + R * sin + cos * (fast * 0.4 + 0.5), 0.6);
      back.set(CX - R * cos, CY - R * sin, 0.3, -sin * amps * cos * 0.4, cos * amps * cos * 0.4, 0);
      backTag.visible = Math.abs(amps * cos) > 0.25;
      backTag.position.set(
        CX - R * cos - sin * (amps * cos * 0.4 + 0.5),
        CY - R * sin + cos * (amps * cos * 0.4 + 0.5),
        0.6,
      );
      n37Retag(lampTag, joined ? "Lamp" : "Gap: lamp off");
      S.say(
        !fast
          ? "The loop is still, so no current flows, however strong the magnets. Only a changing field pushes charge."
          : joined
            ? "The current lights the lamp, and it also pushes back on the loop. The work of your hand is handed on as light: none is made."
            : "Turning gives a push one way, then the other. With the gap open no current flows, so the loop turns easily.",
      );
    };
    S.slider("Turning", [0, 3, 2, 0.25], "", (v) => ((fast = v), draw()));
    S.slider("Loop angle", [0, 360, 30, 5], "°", (v) => ((turned = v * DEG), draw()));
    S.toggle("Join lamp", true, (v) => ((joined = v), draw()));
    S.frame((dt) => {
      if (S.calm || !fast) return;
      turned += fast * dt * 0.9;
      draw();
    });
  },
};

SIMS["magnet-slow-fall"] = {
  title: "The magnet that falls slowly",
  run(S) {
    const { T, scene } = S,
      [TOP, LONG, PLASTIC, COPPER] = [2.1, 4.0, -3.2, 1.0],
      walls = [-1, 1].map((side) => n37Box(S, [1, LONG, 0.3], N37_COPPER, [COPPER + side * 0.5, TOP - LONG / 2, 0])),
      magnets = [PLASTIC, COPPER].map((x) => {
        const g = new T.Group();
        g.add(
          simAt(new T.Mesh(new T.BoxGeometry(0.5, 0.2, 0.3), n37Flat(T, N37_NORTH)), 0, 0.1, 0),
          simAt(new T.Mesh(new T.BoxGeometry(0.5, 0.2, 0.3), n37Flat(T, N37_SOUTH)), 0, -0.1, 0),
        );
        scene.add(simAt(g, x, 0, 0.1));
        return g;
      }),
      swirls = [0, 1].map((i) => {
        const swirl = magDraw(
          T,
          [
            {
              pts: Array.from({ length: 40 }, (_, k) => [
                0.62 * Math.cos((k * Math.PI) / 20),
                0.16 * Math.sin((k * Math.PI) / 20),
                0,
              ]),
              closed: true,
            },
          ],
          N37_FLOW,
          0.025,
          1.4,
        );
        swirl.rotation.y = i * Math.PI;
        scene.add(simAt(swirl, COPPER, 0, 0.4));
        return swirl;
      }),
      weight = simArrow(S, 0xe8ecf5, 0.06),
      back = simArrow(S, N37_PUSH, 0.08),
      weightTag = n37Tag(S, "Weight", [0, 0, 0]),
      backTag = n37Tag(S, "Push back", [0, 0, 0]),
      swirlTag = n37Tag(S, "Swirl (drawn)", [0, 0, 0]),
      freeTag = n37Tag(S, "Free fall", [0, 0, 0]),
      timeTag = n37Tag(S, "Time 0 s", [-1.1, 2.6, 0]),
      magnetTag = n37Tag(S, "Magnet", [0, 0, 0]);
    let secs = 0.2,
      wall = 2,
      dropping = false,
      own = false;
    n37Box(S, [0.9, LONG, 0.3], 0xffffff, [PLASTIC, TOP - LONG / 2, 0], 0.25);
    n37Box(S, [0.72, LONG, 0.2], 0xffffff, [COPPER, TOP - LONG / 2, -0.1], 0.1);
    n37Box(S, [10, 0.2, 1], 0x4a5568, [0, -2.45, 0]);
    n37Tag(S, "Plastic pipe", [PLASTIC, 2.6, 0]);
    n37Tag(S, "Copper pipe", [COPPER, 2.6, 0]);
    n37View(S);
    // the pipes are 30 centimetres long. In copper the magnet soon falls at a steady slow speed, slower in a thick wall
    const place = (metres) => Math.max(TOP - 0.7 - (metres / 0.3) * (LONG - 0.7), -2.15);
    const draw = () => {
      const steady = 0.2 / wall,
        fallen = steady * secs,
        inside = fallen < 0.3,
        thick = 0.06 + wall * 0.05,
        y = place(fallen),
        yFree = place(4.9 * secs * secs);
      walls.forEach((w, i) => ((w.scale.x = thick), (w.position.x = COPPER + (i ? 1 : -1) * (0.36 + thick / 2))));
      magnets[0].position.y = yFree;
      magnets[1].position.y = y;
      swirls.forEach((swirl, i) => ((swirl.visible = inside), (swirl.position.y = y + (i ? -0.45 : 0.45))));
      weight.set(COPPER - 1.1, y + 0.4, 0, 0, inside ? -0.8 : 0, 0);
      back.set(COPPER + 1.1, y - 0.4, 0, 0, inside ? 0.78 : 0, 0);
      weightTag.visible = backTag.visible = swirlTag.visible = inside;
      weightTag.position.set(COPPER - 1.75, y - 0.65, 0);
      backTag.position.set(COPPER + 2.25, y - 0.2, 0);
      swirlTag.position.set(COPPER + 2.3, y + 0.55, 0);
      freeTag.position.set(PLASTIC - 1.2, Math.min(yFree, 2.0), 0);
      magnetTag.position.set(PLASTIC + 1.2, Math.min(yFree, 2.0), 0);
      n37Retag(freeTag, 4.9 * secs * secs < 0.3 ? "Free fall" : "Out: 0.25 s");
      n37Retag(timeTag, `Time ${secs.toFixed(2)} s`);
      S.say(
        inside
          ? "In plastic the magnet drops freely. In copper its moving field makes currents swirl in the metal, and their field pushes back on the magnet."
          : `Out of the copper after ${(0.3 / steady).toFixed(1)} seconds; the plastic took a quarter of a second. Copper is not magnetic: a still magnet would feel nothing.`,
      );
    };
    const time = S.slider("Time", [0, 6, 0.2, 0.05], " s", (v) => {
      secs = v;
      if (!own) dropping = false;
      draw();
    });
    S.slider("Wall", [1, 4, 2, 0.5], " mm", (v) => ((wall = v), draw()));
    if (!S.calm) S.buttons([["Drop", () => ((dropping = true), time.set(0))]]);
    S.frame((dt) => {
      if (!dropping) return;
      own = true;
      time.set(Math.min(secs + dt, 6));
      own = false;
      dropping = secs < 6 && 0.2 * secs < 0.4 * wall;
    });
  },
};

SIMS["faraday-ring"] = {
  title: "Two coils on an iron ring",
  run(S) {
    const { T } = S,
      [CX, CY, R] = [-0.3, 0.6, 1.45],
      ring = n37Add(S, new T.TorusGeometry(R, 0.27, 14, 48), n37Flat(T, N37_IRON), [CX, CY, 0]),
      turn = (deg, color) => {
        const bar = n37Box(S, [0.72, 0.075, 0.6], color, [
          CX + R * Math.cos(deg * DEG),
          CY + R * Math.sin(deg * DEG),
          0,
        ]);
        bar.rotation.z = deg * DEG;
        return bar;
      },
      second = Array.from({ length: 8 }, (_, k) => turn(-42 + k * 12, 0x6fd08c)),
      arm = n37Arm(S, 0.7, 0.05, N37_COPPER, [-4.1, -0.5, 0]),
      needle = n37Arm(S, 0.7, 0.04, N37_NORTH, [3.7, 0.3, 0.1]),
      fieldTag = n37Tag(S, "Field in ring", [CX, 2.5, 0]),
      kickTag = n37Tag(S, "Still", [3.7, -0.65, 0]),
      ironNow = new T.Color();
    let amps = 2,
      on = true,
      was = 2,
      turns = 20,
      kick = 0,
      hold = 0,
      ready = false;
    for (let k = 0; k < 6; k++) turn(150 + k * 12, N37_COPPER);
    n37Cell(S, [-4.1, 0.6, 0]).rotation.z = Math.PI / 2;
    n37Line(S, [-4.1, 1.05, 0], [-4.1, 1.7, 0], 0.035, N37_COPPER);
    n37Line(S, [-4.1, 1.7, 0], [-1.75, 1.3, 0], 0.035, N37_COPPER);
    n37Line(S, [-4.1, 0.2, 0], [-4.1, -0.5, 0], 0.035, N37_COPPER);
    n37Line(S, [-3.4, -0.5, 0], [-1.75, -0.1, 0], 0.035, N37_COPPER);
    n37Disc(S, 0.8, 0xf3f5fa, [3.7, 0.6, 0]);
    n37Line(S, [1.2, 1.2, 0], [3.2, 1.2, 0], 0.035, 0x6fd08c);
    n37Line(S, [1.2, 0, 0], [3.2, 0, 0], 0.035, 0x6fd08c);
    n37Tag(S, "Battery", [-4.5, 2.1, 0]);
    n37Tag(S, "Switch", [-3.4, -1.0, 0]);
    n37Tag(S, "Coil 1", [-2.9, 0.6, 0]);
    n37Tag(S, "Iron ring", [CX, CY, 0]);
    n37Tag(S, "Coil 2", [2.05, 0.6, 0]);
    n37Tag(S, "Meter", [3.7, 1.75, 0]);
    n37View(S);
    const draw = () => {
      const now = on ? amps : 0;
      if (ready && now !== was) {
        kick = simClamp(((now - was) * turns) / 40, -1, 1);
        hold = 1.2;
      }
      was = now;
      ring.material.color.copy(ironNow.set(N37_IRON).lerp(new T.Color(N37_FIELD), now / 3.5));
      second.forEach((bar, k) => (bar.visible = k < turns / 5));
      arm.rotation.z = on ? 0 : 0.6;
      needle.rotation.z = Math.PI / 2 - kick * 1.1 * (S.calm ? 1 : simEase(hold, 0, 0.7));
      n37Retag(fieldTag, now ? "Field in ring" : "No field");
      n37Retag(kickTag, kick ? "Kick!" : "Still");
      S.say(
        kick
          ? "The field in the ring is changing, so a current jumps in coil 2, though no wire joins the two coils."
          : now
            ? "Steady current, steady field, and the meter is still. Only a changing field makes a current. Faraday and Henry both found this, about 1831."
            : "No current in coil 1. Switch on, or slide the current, and watch the meter at the moment the field changes.",
      );
    };
    S.slider("Current", [0, 3, 2, 0.25], " A", (v) => ((amps = v), draw()));
    S.slider("Coil 2 turns", [5, 40, 20, 5], "", (v) => ((turns = v), draw()));
    S.toggle("Switch on", true, (v) => ((on = v), draw()));
    ready = true;
    S.frame((dt) => {
      if (hold <= 0) return;
      hold -= dt;
      if (hold <= 0) kick = 0;
      draw();
    });
  },
};

SIMS["two-motors-one-wire"] = {
  title: "One motor turns another",
  run(S) {
    const { T, scene } = S,
      wheels = [-2.8, 2.8].map((x) => {
        const g = new T.Group();
        n37Disc(S, 1.15, 0x3a4458, [x, 0.4, -0.1]);
        g.add(
          new T.Mesh(new T.CircleGeometry(0.85, 40), n37Flat(T, 0xcfd6e4)),
          simAt(new T.Mesh(new T.BoxGeometry(1.5, 0.16, 0.05), n37Flat(T, N37_DARK)), 0, 0, 0.05),
          simAt(new T.Mesh(new T.CircleGeometry(0.14, 16), n37Flat(T, N37_NORTH)), 0.6, 0, 0.1),
        );
        scene.add(simAt(g, x, 0.4, 0));
        return g;
      }),
      straight = [0.8, 0].map((y) => n37Line(S, [-1.7, y, 0], [1.7, y, 0], 0.04, N37_COPPER)),
      crossed = [0.8, 0].map((y) => n37Line(S, [-1.7, y, 0], [1.7, 0.8 - y, y / 4], 0.04, N37_COPPER)),
      grip = n37Box(S, [0.35, 0.7, 0.2], N37_YOU, [3.75, 0.4, 0.2]),
      you = simArrow(S, N37_YOU, 0.07),
      back = simArrow(S, N37_PUSH, 0.08),
      flow = simArrow(S, N37_FLOW, 0.07),
      spin = simArrow(S, 0xe8ecf5, 0.06),
      flowTag = n37Tag(S, "Current", [0, 1.7, 0]),
      spinTag = n37Tag(S, "Turns too", [2.8, 2.35, 0]);
    let fast = 2,
      held = false,
      swap = false,
      other = 0;
    n37Tag(S, "You turn", [-4.2, 2.35, 0]);
    n37Tag(S, "Push back", [-1.5, 2.35, 0]);
    n37Tag(S, "Motor A", [-2.8, -1.15, 0]);
    n37Tag(S, "Motor B", [2.8, -1.15, 0]);
    n37Tag(S, "Wires", [0, -0.45, 0]);
    n37View(S);
    const draw = () => {
      const amps = held ? fast : fast * 0.2; // a held motor makes no push of its own against the current, so more flows
      other = held ? 0 : fast * 0.8 * (swap ? -1 : 1);
      straight.forEach((w) => (w.visible = !swap));
      crossed.forEach((w) => (w.visible = swap));
      grip.visible = held;
      you.set(-2.95, 1.95, 0, -(fast ? 0.5 + fast * 0.3 : 0), 0, 0);
      back.set(-2.65, 1.95, 0, amps * 0.55, 0, 0);
      flow.set(-0.7, 1.25, 0, amps ? 0.5 + amps * 0.35 : 0, 0, 0);
      spin.set(2.8 + Math.sign(other) * 0.5, 1.9, 0, -other * 0.5, 0, 0);
      n37Retag(flowTag, !amps ? "No current" : held ? "Big current" : "Small current");
      n37Retag(spinTag, held ? "Held still" : !fast ? "Still" : swap ? "Other way" : "Turns too");
      S.say(
        !fast
          ? "Nothing turns, so no current flows and motor B stays still."
          : held
            ? "With B held, far more current flows, and it pushes back hard on A. The current you make is paid for by your hand."
            : "Turning A makes a current, and the current turns B. A is working as a generator and B as a motor: one machine, run two ways.",
      );
    };
    S.slider("Turn A", [0, 3, 2, 0.25], "", (v) => ((fast = v), draw()));
    S.toggle("Hold B", false, (v) => ((held = v), draw()));
    S.toggle("Swap wires", false, (v) => ((swap = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      wheels[0].rotation.z += fast * dt * 1.5;
      wheels[1].rotation.z += other * dt * 1.5;
    });
  },
};

// where each power station's turning comes from: the name on the buttons, the first step of the chain, what pushes the
// turbine, and its colour
const N37_SOURCES = [
  ["Water", "Sun lifts water", "Falling water", 0x4fb0e6],
  ["Wind", "Sun stirs air", "Wind", 0xbfe3ff],
  ["Coal", "Old sunlight", "Coal's steam", 0xff8a3d],
];
SIMS["turbine-to-lamp"] = {
  title: "From the turbine to the lamps",
  run(S) {
    const { T, scene } = S,
      wheel = new T.Group(),
      source = simArrow(S, 0xffffff, 0.1),
      back = simArrow(S, N37_PUSH, 0.08),
      glows = Array.from({ length: 6 }, (_, k) =>
        n37Lamp(S, 0.15, [3.55 + (k % 3) * 0.45, 0.5 - Math.floor(k / 3) * 0.45, 0.2]),
      ),
      chainTag = n37Tag(S, N37_SOURCES[0][1], [-3.6, 2.55, 0]),
      sourceTag = n37Tag(S, N37_SOURCES[0][2], [-4.0, 0.0, 0]),
      speedTag = n37Tag(S, "Speed: right", [-0.7, -1.0, 0]),
      lampTag = n37Tag(S, "Lamps on: 3", [4.0, -0.85, 0]);
    let lamps = 3,
      flow = 4,
      from = 0,
      spin = 1;
    wheel.add(new T.Mesh(new T.CircleGeometry(0.3, 24), n37Flat(T, 0xdfe6f0)));
    for (let k = 0; k < 6; k++) {
      const blade = new T.Mesh(new T.BoxGeometry(0.75, 0.2, 0.05), n37Flat(T, 0xdfe6f0));
      blade.geometry.translate(0.5, 0, 0);
      blade.rotation.z = (k * Math.PI) / 3;
      wheel.add(blade);
    }
    scene.add(simAt(wheel, -2.6, 0.6, 0));
    n37Line(S, [-2.6, 0.6, -0.2], [-1.2, 0.6, -0.2], 0.07, N37_IRON);
    n37Box(S, [1.2, 1.2, 0.3], 0x4f5d75, [-0.7, 0.6, 0]);
    [-0.3, 0, 0.3].forEach((x) => n37Box(S, [0.12, 1.2, 0.32], N37_COPPER, [-0.7 + x, 0.6, 0.02]));
    [1.0, 2.3].forEach((x) => {
      n37Line(S, [x, -0.7, 0], [x, 1.7, 0], 0.06, 0x8a6a4a);
      n37Line(S, [x - 0.3, 1.5, 0], [x + 0.3, 1.5, 0], 0.05, 0x8a6a4a);
    });
    [
      [-0.1, 1.1, 1.0, 1.5],
      [1.0, 1.5, 2.3, 1.5],
      [2.3, 1.5, 3.3, 0.85],
    ].forEach(([x1, y1, x2, y2]) => n37Line(S, [x1, y1, 0], [x2, y2, 0], 0.025, 0xdfe6f0));
    n37Box(S, [1.7, 1.3, 0.2], 0xc98f5a, [4.0, 0.25, 0]);
    n37Add(S, new T.CircleGeometry(1.15, 3), n37Flat(T, 0x9a4a3a), [4.0, 1.25, 0]).rotation.z = Math.PI / 2;
    n37Tag(S, "Turbine", [-2.6, -0.95, 0]);
    n37Tag(S, "Generator", [-0.7, -0.4, 0]);
    n37Tag(S, "Wires", [1.65, 2.1, 0]);
    n37Tag(S, "Push back", [-1.1, 1.75, 0]);
    n37View(S);
    const draw = () => {
      const [, first, pusher, color] = N37_SOURCES[from],
        need = 1 + lamps;
      spin = simClamp(flow / need, 0, 1.3);
      source.g.children.forEach((part) => part.material.color.set(color));
      source.set(-4.9, 0.6, 0, 0.5 + flow * 0.12, 0, 0);
      back.set(-2.3, 1.65, 0, -(0.2 + lamps * 0.17), 0, 0);
      glows.forEach((glow, k) => glow(k < lamps ? spin * spin * 0.9 : 0));
      n37Retag(chainTag, first);
      n37Retag(sourceTag, pusher);
      n37Retag(speedTag, spin < 0.93 ? "Too slow" : spin > 1.07 ? "Too fast" : "Speed: right");
      n37Retag(lampTag, `Lamps on: ${lamps}`);
      S.say(
        spin < 0.93
          ? "Too little push for this many lamps: the shaft slows and every lamp dims. The station must let more through."
          : spin > 1.07
            ? "More push than the lamps take, so the shaft speeds up. The station must ease off."
            : "Each lamp switched on makes the generator harder to turn, so the station pushes more. The energy is handed along the chain, never made.",
      );
    };
    n37Chips(
      S,
      N37_SOURCES.map(([name]) => name),
      0,
      (i) => ((from = i), draw()),
    );
    S.slider("Lamps on", [0, 6, 3, 1], "", (v) => ((lamps = v), draw()));
    S.slider("Push", [1, 7, 4, 0.5], "", (v) => ((flow = v), draw()));
    S.frame((dt) => {
      if (!S.calm) wheel.rotation.z -= spin * dt * 3;
    });
  },
};

SIMS["spark-rings-bell"] = {
  title: "A spark rings a bell through a wall",
  run(S) {
    const { T, scene } = S,
      [FROM, WALL] = [-4.3, -1.6],
      waves = Array.from({ length: 9 }, () =>
        n37Add(S, new T.RingGeometry(0.975, 1, 40, 1, -0.85, 1.7), n37Flat(T, N37_FIELD), [FROM, 0.5, 0]),
      ),
      wall = n37Box(S, [0.5, 3.6, 0.4], 0xa8553a, [WALL, 0.3, 0]),
      catcher = new T.Group(),
      bell = new T.Mesh(new T.SphereGeometry(0.32, 18, 12, 0, 7, 0, 1.7), simMat(T, 0xe8c15a, 0.3)),
      wallTag = n37Tag(S, "Brick wall", [WALL, 2.5, 0]),
      bellTag = n37Tag(S, "Bell: rings", [0, -1.0, 0]);
    let metres = 14,
      step = 0.2,
      clock = 0,
      metal = false;
    catcher.add(
      new T.Mesh(new T.BoxGeometry(0.6, 0.6, 0.3), simMat(T, N37_DARK)),
      simRod(T, [0, 0.3, 0], [0, 1.3, 0], 0.03, simMat(T, 0xdfe6f0, 0.3)),
      simAt(bell, 0.75, 0.15, 0),
    );
    scene.add(catcher);
    n37Block(S, [0.6, 0.6, 0.3], N37_DARK, [FROM - 0.2, 0.5, 0]);
    [0.12, -0.12].forEach((y) => n37Ball(S, 0.07, 0xdfe6f0, [FROM + 0.2, 0.5 + y, 0]));
    n37Ball(S, 0.09, N37_PUSH, [FROM + 0.2, 0.5, 0.1]);
    n37Tag(S, "Spark", [FROM, 1.25, 0]);
    n37Tag(S, "Bose, 1895", [FROM + 0.35, -0.3, 0]);
    n37Tag(S, "Radio waves", [-3.2, -1.4, 0]);
    n37Tag(S, "Waves drawn big", [1.6, -2.2, 0]);
    n37View(S);
    const draw = () => {
      const x = -0.6 + ((metres - 5) / 18) * 4.6,
        reach = metal ? WALL - FROM : 9.6,
        rings = !metal;
      waves.forEach((wave, k) => {
        const r = ((k + ((clock + step) % 1)) / 9) * 9.6;
        wave.scale.setScalar(Math.max(r, 0.01));
        wave.visible = r < reach && r > 0.4;
        wave.material.opacity = simClamp(1.6 / (r + 0.6), 0.12, 1);
        wave.material.transparent = true;
      });
      wall.material.color.set(metal ? 0xb8c2d2 : 0xa8553a);
      wall.scale.x = metal ? 0.25 : 1;
      simAt(catcher, x, 0.5, 0);
      bell.rotation.z = rings && !S.calm ? Math.sin(clock * 40) * 0.25 : 0;
      bellTag.position.x = x + 0.4;
      n37Retag(wallTag, metal ? "Metal sheet" : "Brick wall");
      n37Retag(bellTag, rings ? "Bell: rings" : "Bell: silent");
      S.say(
        metal
          ? "Metal throws the waves back, so the bell is silent. Brick lets them through."
          : metres > 21
            ? "Kolkata, 1895: Jagadish Chandra Bose sent waves like these through walls to ring a bell about 23 metres away."
            : "The spark shakes electric charge, and the shaking spreads as a radio wave: changing fields that make each other. The wave crosses the brick and rings the bell.",
      );
    };
    S.slider("How far", [5, 23, 14, 1], " m", (v) => ((metres = v), draw()));
    S.slider("Time", [0, 1, 0.2, 0.025], "", (v) => ((step = v), draw()));
    S.toggle("Metal sheet", false, (v) => ((metal = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt * 0.25;
      draw();
    });
  },
};

/* ---------- the Earth as a magnet ---------- */
SIMS["compass-fooled"] = {
  title: "What fools a compass?",
  run(S) {
    const { T, scene } = S,
      spots = [];
    for (let i = 0; i < 15; i++) if (i !== 7) spots.push([-3.6 + (i % 5) * 1.8, 1.9 - Math.floor(i / 5) * 1.7, 0.1]);
    const small = magNeedles(T, spots, 0.55),
      turn = n37Needle(S, [0, 0.2, 0.15], 1.5),
      steel = n37Box(S, [0.7, 1.5, 0.2], N37_IRON, [0, 0.2, 0.1]),
      bar = new T.Group(),
      ends = [-0.3, 0.3].map((x) => {
        const end = new T.Mesh(new T.BoxGeometry(0.6, 0.36, 0.2), n37Flat(T, N37_NORTH));
        bar.add(simAt(end, x, 0, 0));
        return end;
      }),
      parts = [0x3d6fd0, 0xe8ecf5, N37_NORTH].map((color) => simArrow(S, color, 0.05)),
      total = simArrow(S, N37_PUSH, 0.07),
      steelTag = n37Tag(S, "Steel almirah", [0, 1.3, 0.3]),
      barTag = n37Tag(S, "Magnet", [0, -0.35, 0.3]),
      offTag = n37Tag(S, "Points north", [0, -1.45, 0.3]);
    let steelFar = 2,
      barFar = 6,
      flip = false;
    scene.add(small.group, simAt(bar, 0, 0.2, 0.1));
    n37Box(S, [9.8, 5.3, 0.1], 0xe9dcc0, [0, 0.2, -0.1]);
    n37Add(S, new T.RingGeometry(0.85, 0.95, 40), n37Flat(T, N37_DARK), [0, 0.2, 0.05]);
    simArrow(S, 0x3d6fd0, 0.06).set(4.5, 1.3, 0.1, 0, 1.0, 0);
    n37Tag(S, "North", [4.3, 1.0, 0.3]);
    n37Tag(S, "From above", [-3.9, 2.65, 0.3]);
    n37Tag(S, "Yellow: total", [3.3, -2.0, 0.3]);
    n37Tag(S, "Compass", [0, 1.45, 0.3]);
    n37View(S);
    const draw = () => {
      const [hasSteel, hasBar] = [steelFar < 5.9, barFar < 5.9],
        north = flip ? -1 : 1, // +1: the magnet's north end faces the compass
        poles = magPoles([
          [barFar - 0.6, 0.2, 0, 60 * north],
          [barFar + 0.6, 0.2, 0, -60 * north],
        ]),
        // each field at a spot: the Earth's, the steel's (its top end pulls a needle's north end towards it), the magnet's
        fields = (x, y) => {
          const [dx, dy] = [-steelFar - x, 0.2 - y],
            d = Math.hypot(dx, dy) + 0.3,
            pull = hasSteel ? 60 / (d * d * d) : 0,
            [mx, my] = hasBar ? poles(x, y, 0) : [0, 0];
          return [
            [0, 40],
            [dx * pull, dy * pull],
            [mx, my],
          ];
        },
        sum = (x, y) => fields(x, y).reduce(([ax, ay], [bx, by]) => [ax + bx, ay + by]),
        here = fields(0, 0.2),
        [tx, ty] = sum(0, 0.2),
        off = Math.round(Math.atan2(tx, ty) / DEG);
      small.aim((x, y) => [...sum(x, y), 0]);
      turn(tx, ty);
      steel.visible = steelTag.visible = hasSteel;
      steel.position.x = steelTag.position.x = -steelFar - 0.35;
      bar.visible = barTag.visible = hasBar;
      bar.position.x = barTag.position.x = barFar;
      ends.forEach((end, i) => end.material.color.set((i === 0) === !flip ? N37_NORTH : N37_SOUTH));
      // the three fields laid head to tail, and the total from the start of the first to the tip of the last
      let [x, y] = [0, 0.2];
      here.forEach(([bx, by], i) => {
        parts[i].set(x, y, 0.3, bx * 0.03, by * 0.03, 0);
        x += bx * 0.03;
        y += by * 0.03;
      });
      total.set(0.12, 0.2, 0.35, tx * 0.03, ty * 0.03, 0);
      n37Retag(offTag, !off ? "Points north" : `Off ${Math.abs(off)}° ${off > 0 ? "east" : "west"}`);
      S.say(
        Math.abs(off) > 1
          ? "The needle follows the total of every field at its spot: the Earth's (blue), the steel's (white) and the magnet's (red). Iron's part is drawn only roughly."
          : hasSteel && hasBar
            ? "Back to north, yet the steel and the magnet are still here: their pulls cancel. The needle shows only the total."
            : "Nothing else is near, so the needle shows the Earth's field alone.",
      );
    };
    S.slider("Steel away", [1.75, 6, 2, 0.25], "", (v) => ((steelFar = v), draw()));
    S.slider("Magnet away", [2, 6, 6, 0.25], "", (v) => ((barFar = v), draw()));
    S.toggle("Flip magnet", false, (v) => ((flip = v), draw()));
  },
};

SIMS["ship-compass-errors"] = {
  title: "A ship's compass and its errors",
  run(S) {
    const { T, scene } = S,
      [CX, CY] = [-2.5, 0.3],
      ship = new T.Group(),
      fix = simAt(new T.Group(), -0.25, -0.5, 0.1),
      turn = n37Needle(S, [CX, CY, 0.3], 1.1),
      plot = n37Graph(S, [4.0, 2.4], [2.8, 1.2, 0]),
      shipTag = n37Tag(S, "Steel", [0, 0, 0]),
      errorTag = n37Tag(S, "Error: none", [CX, -2.25, 0.3]);
    let heading = 40,
      load = 2,
      fixed = false;
    ship.add(
      new T.Mesh(new T.BoxGeometry(0.9, 1.9, 0.05), n37Flat(T, 0xf3ead6)),
      simAt(new T.Mesh(new T.CircleGeometry(0.52, 3), n37Flat(T, 0xf3ead6)), 0, 1.2, 0),
      simAt(new T.Mesh(new T.BoxGeometry(0.3, 0.45, 0.1), n37Flat(T, N37_IRON)), 0.25, 0.55, 0.1),
      fix,
    );
    ship.children[1].rotation.z = Math.PI / 2;
    fix.add(
      simAt(new T.Mesh(new T.BoxGeometry(0.16, 0.2, 0.1), n37Flat(T, N37_NORTH)), 0, 0.1, 0),
      simAt(new T.Mesh(new T.BoxGeometry(0.16, 0.2, 0.1), n37Flat(T, N37_SOUTH)), 0, -0.1, 0),
    );
    scene.add(simAt(ship, CX, CY, 0));
    n37Disc(S, 2.3, 0x2a6f97, [CX, CY, -0.1]);
    simArrow(S, 0x3d6fd0, 0.06).set(CX - 2.0, 1.6, 0.1, 0, 0.9, 0);
    n37Tag(S, "North", [CX - 1.9, 1.3, 0.3]);
    n37Tag(S, "Ship", [CX + 1.9, -1.6, 0.3]);
    n37Tag(S, "Needle", [CX - 1.0, CY - 0.45, 0.3]);
    n37Tag(S, "Error", [1.4, 2.15, 0.1]);
    n37Tag(S, "East", [4.3, 2.15, 0.1]);
    n37Tag(S, "West", [4.3, 0.3, 0.1]);
    n37Tag(S, "Heading 0°–360°", [2.8, -0.35, 0]);
    n37View(S);
    // the steel turns with the ship; its pull on the needle points from the compass towards the steel
    const error = (deg) => {
      const pull = fixed ? 0 : load * 7,
        a = Math.atan2(0.25, 0.55) + deg * DEG; // the way to the steel, clockwise from north
      return Math.atan2(pull * Math.sin(a), 40 + pull * Math.cos(a)) / DEG;
    };
    const draw = () => {
      const off = error(heading),
        way = Math.atan2(0.25, 0.55) + heading * DEG;
      ship.rotation.z = -heading * DEG;
      fix.visible = fixed;
      turn(Math.sin(off * DEG), Math.cos(off * DEG));
      shipTag.visible = load > 0;
      shipTag.position.set(CX + Math.sin(way) * 1.25, CY + Math.cos(way) * 1.25, 0.3);
      plot((k) => error(k * 360) / 35, heading / 360);
      n37Retag(
        errorTag,
        Math.abs(off) < 0.5 ? "Error: none" : `Error: ${Math.abs(off).toFixed(0)}° ${off > 0 ? "east" : "west"}`,
      );
      S.say(
        fixed
          ? "A small magnet set against the steel cancels its pull at every heading. Ships' compasses are corrected like this."
          : !load
            ? "No steel on board: the needle shows north at every heading."
            : "The steel turns with the ship, but the Earth's field does not. So the error changes with the heading: east, none, west, none.",
      );
    };
    S.slider("Heading", [0, 360, 40, 5], "°", (v) => ((heading = v), draw()));
    S.slider("Steel", [0, 3, 2, 0.5], "", (v) => ((load = v), draw()));
    S.toggle("Fix magnet", false, (v) => ((fixed = v), draw()));
  },
};

SIMS["churning-core"] = {
  title: "The churning iron that makes the field",
  run(S) {
    const { T, scene } = S,
      [CY, R] = [0.05, 2.0],
      dipole = magPoles([
        [0, -0.25, 0, 1],
        [0, 0.25, 0, -1],
      ]),
      lines = [2.3, 2.9, 3.7, 4.7].flatMap((x) =>
        [x, -x].map((start) =>
          magTrace(dipole, [start, 0, 0], 0.06, (px, py) => Math.hypot(px, py) < 1.12 || Math.abs(px) > 5.4),
        ),
      ),
      field = magDraw(T, lines, N37_FIELD, 0.022, 1.5),
      flows = magArrowheads(T, 8, 0.34, 0x7a2e1c),
      turn = n37Needle(S, [R * Math.cos(40 * DEG), CY + R * Math.sin(40 * DEG), 0.3], 0.75),
      pole = n37Ball(S, 0.1, N37_PUSH, [0, 0, 0.3]),
      poleTag = n37Tag(S, "Magnet pole", [0, 0, 0.3]),
      stateTag = n37Tag(S, "Field as today", [-3.6, -1.95, 0.3]),
      fieldTag = n37Tag(S, "Field (drawn)", [3.7, -1.9, 0.3]);
    let years = 2,
      churn = 1,
      clock = 0;
    field.traverse((part) => part.material && (part.material.transparent = true));
    scene.add(simAt(field, 0, CY, 0.2), flows.mesh);
    n37Disc(S, R, 0x9a5a3c, [0, CY, 0]);
    n37Disc(S, R * 0.546, 0xffa133, [0, CY, 0.05]);
    n37Disc(S, R * 0.191, 0xfff0b0, [0, CY, 0.1]);
    n37Tag(S, "North Pole", [1.3, CY + R + 0.3, 0.3]);
    n37Tag(S, "Rock", [-1.5, CY, 0.3]);
    n37Tag(S, "Liquid iron", [0, CY - 0.72, 0.3]);
    n37Tag(S, "Solid iron", [0, CY + 0.05, 0.3]);
    n37Tag(S, "Compass", [2.75, CY + 1.65, 0.3]);
    n37View(S);
    const draw = () => {
      const flipping = simSpan(years, 9, 13),
        lean = (11 * Math.sin(years * 0.9) + 5 * Math.sin(years * 2.3 + 1)) * DEG + Math.PI * simEase(years, 9, 13),
        strong = churn * (1 - 0.85 * Math.sin(Math.PI * flipping)),
        [cos, sin] = [Math.cos(lean), Math.sin(lean)],
        // the field at the compass: the spot turned back into the magnet's own frame, and the answer turned forward again
        [sx, sy] = [R * Math.cos(40 * DEG), R * Math.sin(40 * DEG)],
        [bx, by] = dipole(sx * cos + sy * sin, -sx * sin + sy * cos, 0);
      field.rotation.z = lean;
      field.visible = fieldTag.visible = strong > 0.02;
      field.traverse((part) => part.material && (part.material.opacity = simClamp(strong * 1.1)));
      if (strong > 0.02) turn(bx * cos - by * sin, bx * sin + by * cos);
      simAt(pole, -sin * R, CY + cos * R, 0.3);
      poleTag.position.set(-sin * (R + 0.35) - 1.3, CY + cos * (R + 0.35), 0.3);
      pole.visible = poleTag.visible = strong > 0.02;
      for (let k = 0; k < 8; k++) {
        const a = (k / 8) * 2 * Math.PI + 0.3,
          rising = k % 2 ? 1 : -1, // hot iron rises, cooler iron sinks, turn about
          r = R * (0.23 + 0.28 * (((((clock + k * 0.37) * rising) % 1) + 1) % 1));
        flows.put(k, [r * Math.cos(a), CY + r * Math.sin(a), 0.2], [rising * Math.cos(a), rising * Math.sin(a), 0]);
      }
      flows.done();
      flows.mesh.visible = churn > 0.02;
      n37Retag(
        stateTag,
        !churn
          ? "No field"
          : flipping > 0 && flipping < 1
            ? "Flip under way"
            : flipping
              ? "Field flipped"
              : "Field as today",
      );
      S.say(
        !churn
          ? "With no churning, the field would fade away over thousands of years. The moving liquid iron is what keeps it up."
          : flipping > 0 && flipping < 1
            ? "The field grows weak and tangled, then settles the other way round, and compasses point south. This is a sketch: science still argues about how flips happen."
            : "Hot liquid iron rises, cools and sinks. Its churning drives electric currents, and they make the Earth's field. Layers are to scale; the flows are a sketch.",
      );
    };
    S.slider("Thousand years", [0, 20, 2, 0.25], "", (v) => ((years = v), draw()));
    S.slider("Churning", [0, 1, 1, 0.05], "", (v) => ((churn = v), draw()));
    S.frame((dt) => {
      if (S.calm || !churn) return;
      clock += dt * 0.25;
      draw();
    });
  },
};
