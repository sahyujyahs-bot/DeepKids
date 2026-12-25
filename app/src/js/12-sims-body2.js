/* 3D scenes about bones, teeth, how a body is built, organs, animals, microbes and parasites (list: app/content/3d_sims/batch01.md,
   batch02.md, batch07.md). Engine and the way a scene is written: 12-sim-engine.js. Helpers from 12-sims-life.js (lifeMat, lifeMesh)
   and 12-sims-body.js (simRandom, bodyTube) are used. Every body is drawn facing the child, so its left side is on the right. */

// a flat piece cut from a ring (or a pie when r0 is 0) between two angles, then pushed up the y line for `len`.
// The angles are measured so that the front (towards the child) is at -90°; a full circle (a0 = a1 - 2π) has no cut.
function body2Sector(T, r0, r1, a0, a1, len) {
  const sh = new T.Shape(),
    full = Math.abs(a1 - a0) >= Math.PI * 2 - 0.001,
    pt = (r, a) => [r * Math.cos(a), r * Math.sin(a)];
  if (full) {
    sh.absarc(0, 0, r1, 0, Math.PI * 2, false);
    if (r0 > 0) {
      const hole = new T.Shape();
      hole.absarc(0, 0, r0, 0, Math.PI * 2, true);
      sh.holes.push(hole);
    }
  } else {
    sh.moveTo(...pt(r1, a0));
    sh.absarc(0, 0, r1, a0, a1, false);
    if (r0 > 0) {
      sh.lineTo(...pt(r0, a1));
      sh.absarc(0, 0, r0, a1, a0, true);
    } else sh.lineTo(0, 0);
    sh.closePath();
  }
  const g = new T.ExtrudeGeometry(sh, { depth: len, bevelEnabled: false, curveSegments: 20 });
  g.rotateX(-Math.PI / 2);
  return g;
}

// makes the name tags that labelledViewer drew (small, for a close view) bigger, and lifts the view clear of the text panel
function body2Names(S, k) {
  life4Lift(S);
  S.scene.children
    .filter((o) => o.userData.set)
    .forEach((tag) => {
      tag.scale.multiplyScalar(k);
      tag.userData.tw *= k;
    });
}

SIMS["bone-inside"] = {
  title: "Inside a bone",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(7),
      N = 8, // pieces the shaft is drawn in, so that it can bend
      L = 0.55,
      R = 0.5, // the shaft's outside radius
      WALL = 0.16,
      CUT = [-Math.PI / 4, (5 * Math.PI) / 4], // the cut-away front is the part of the circle left out
      mats = {
        bone: lifeMat(T, 0xf1e8d2, 1, { side: T.DoubleSide }),
        sponge: lifeMat(T, 0xe6d2b0),
        marrow: lifeMat(T, 0xe9b94f),
      },
      whole = [],
      cut = [],
      look = {
        normal: [0xf1e8d2, 1],
        vinegar: [0xe3cdc4, 0.82],
        bake: [0xcfcac2, 1],
      };
    S.ambient.intensity = 1.3;
    camera.position.set(0.5, 1, 7.8);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    const bone = new T.Group(),
      segs = [];
    bone.rotation.z = -Math.PI / 2; // laid on its side: the picture is wider than tall
    scene.add(bone);
    for (let i = 0; i < N; i++) {
      const g = new T.Group(),
        a = new T.Mesh(body2Sector(T, R - WALL, R, 0, Math.PI * 2, L), mats.bone),
        b = new T.Mesh(body2Sector(T, R - WALL, R, CUT[0], CUT[1], L), mats.bone),
        m = new T.Mesh(body2Sector(T, 0, R - WALL - 0.01, CUT[0], CUT[1], L), mats.marrow);
      whole.push(a);
      cut.push(b, m);
      g.add(a, b, m);
      bone.add(g);
      segs.push(g);
    }
    // the two ends: a thin shell of hard bone filled with spongy struts; the top end carries the ball that fits the hip
    const strutGeo = new T.CylinderGeometry(0.022, 0.022, 1, 5),
      end = (host, [x, y, z], [rx, ry, rz]) => {
        const shell = new T.Group(),
          n = 70,
          struts = new T.InstancedMesh(strutGeo, mats.sponge, n),
          m = new T.Matrix4(),
          up = new T.Vector3(0, 1, 0),
          q = new T.Quaternion();
        shell.position.set(x, y, z);
        const full = new T.Mesh(new T.SphereGeometry(1, 24, 16), mats.bone),
          open = new T.Mesh(new T.SphereGeometry(1, 24, 16, (3 * Math.PI) / 4, (3 * Math.PI) / 2), mats.bone);
        for (const s of [full, open]) s.scale.set(rx, ry, rz);
        whole.push(full);
        cut.push(open, struts);
        for (let i = 0; i < n; i++) {
          const unit = () => {
              let v;
              do v = new T.Vector3(rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1);
              while (v.length() > 0.85);
              return v;
            },
            a = unit(),
            b = a.clone().add(new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).multiplyScalar(0.9));
          if (b.length() > 0.88) b.setLength(0.88);
          const size = new T.Vector3(rx, ry, rz);
          a.multiply(size);
          b.multiply(size);
          const d = b.clone().sub(a);
          q.setFromUnitVectors(up, d.clone().normalize());
          m.compose(a.clone().add(b).multiplyScalar(0.5), q, new T.Vector3(1, d.length(), 1));
          struts.setMatrixAt(i, m);
        }
        shell.add(full, open, struts);
        host.add(shell);
        return shell;
      };
    end(segs[0], [0, -0.45, 0], [0.9, 0.75, 0.8]);
    end(segs[N - 1], [0, L + 0.4, 0], [0.82, 0.7, 0.75]);
    end(segs[N - 1], [0.85, L + 0.95, 0], [0.55, 0.55, 0.55]);
    // the push on the middle, an arrow
    const arrow = new T.ArrowHelper(new T.Vector3(0, -1, 0), new T.Vector3(0, 1.8, 0.9), 1, 0xff7a59, 0.5, 0.35);
    scene.add(arrow);
    const tags = [
      life4Name(S, "Hard outer bone", [-1.9, 1.05, 0.7]),
      life4Name(S, "Marrow", [-1.6, -0.85, 0.7]),
      life4Name(S, "Spongy struts", [-3.1, 1.5, 0.9]),
      life4Name(S, "Ball end", [3.3, -1.9, 0.9]),
    ];
    const pushTag = life4Name(S, "Push", [0.9, 2.4, 0.9]),
      crack = life4Name(S, "Snap!", [0.5, -1.2, 0.9]);
    // level 2: a slice of bone with its cells; level 3: the two materials. Both are drawn far too big.
    const slice = new T.Group(),
      stuff = new T.Group(),
      block = lifeMesh(T, new T.BoxGeometry(4, 3.2, 1.6), mats.bone, [0, 0, 0]);
    slice.add(block);
    const cellMat = (c) => lifeMat(T, c, 1, { roughness: 0.5 }),
      sensor = cellMat(0xf2a03d);
    const centres = [
      [-1.3, 0.5],
      [-0.5, -0.9],
      [0.1, 0.1],
      [0.9, -0.8],
      [1.3, 0.6],
    ];
    centres.forEach(([x, y], i) => {
      slice.add(
        lifeMesh(T, new T.SphereGeometry(0.3, 14, 10), lifeMat(T, 0x8c7a58), [x, y, 0.8], [1.15, 0.8, 0.3]),
        lifeMesh(T, new T.SphereGeometry(0.17, 14, 10), sensor, [x, y, 0.88], [1, 1, 0.6]),
      );
      const [x2, y2] = centres[(i + 1) % centres.length];
      if (i < centres.length - 1) {
        const d = Math.hypot(x2 - x, y2 - y),
          r = lifeMesh(T, new T.CylinderGeometry(0.025, 0.025, d, 6), sensor, [(x + x2) / 2, (y + y2) / 2, 0.86]);
        r.rotation.z = Math.atan2(x2 - x, y2 - y) * -1;
        slice.add(r);
      }
    });
    // builders on the top face, laying new bone under themselves; a dissolver sitting in a pit
    slice.add(lifeMesh(T, new T.BoxGeometry(2.1, 0.14, 1.4), lifeMat(T, 0xfff6dc), [-0.85, 1.67, 0]));
    for (let i = 0; i < 5; i++)
      slice.add(
        lifeMesh(T, new T.SphereGeometry(0.22, 14, 10), cellMat(0xf08aa8), [-1.7 + i * 0.42, 1.9, 0.25], [1, 0.9, 1.3]),
      );
    slice.add(
      lifeMesh(T, new T.SphereGeometry(0.55, 18, 12), lifeMat(T, 0x5b4a3c), [1.35, 1.55, 0.1], [1, 0.5, 1.2]),
      lifeMesh(T, new T.SphereGeometry(0.7, 20, 14), cellMat(0x9a6fd0), [1.35, 2.15, 0.1], [1.15, 0.8, 1.1]),
    );
    const KS = 0.7, // the slice is drawn this big, and its names sit at the same places on it
      onSlice = (text, [x, y, z]) => life4Name(S, text, [x * KS, y * KS - 1, z * KS]),
      tag2 = [
        onSlice("Builder cells", [-0.6, 2.8, 1]),
        onSlice("Dissolver cell", [1.3, 3.65, 1]),
        onSlice("Sensor cells", [0, -1.3, 1.5]),
        onSlice("New bone", [-3, 1.7, 1]),
        onSlice("Old bone", [0.2, 0.75, 1.1]),
      ];
    slice.position.y = -1;
    slice.scale.setScalar(KS);
    // rope strands of protein and tiny crystals of mineral
    const ropes = new T.Group(),
      crystals = new T.InstancedMesh(new T.BoxGeometry(0.2, 0.07, 0.07), lifeMat(T, 0xf6f3ec), 300),
      rm = lifeMat(T, 0xc98f55),
      m4 = new T.Matrix4(),
      e = new T.Euler();
    for (let r = 0; r < 7; r++) {
      const y = -1.5 + r * 0.5,
        pts = [];
      for (let k = 0; k <= 12; k++)
        pts.push(new T.Vector3(-2.3 + k * 0.38, y + Math.sin(k * 0.7 + r) * 0.12, rnd() * 0.9 - 0.45));
      for (const ph of [0, Math.PI]) {
        const strand = pts.map(
          (p, k) => new T.Vector3(p.x, p.y + Math.sin(k * 1.3 + ph) * 0.09, p.z + Math.cos(k * 1.3 + ph) * 0.09),
        );
        ropes.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(strand), 48, 0.075, 6), rm));
      }
      for (let c = 0; c < 43; c++) {
        const p = pts[Math.floor(rnd() * 13)];
        e.set(rnd() * 3, rnd() * 3, rnd() * 3);
        m4.compose(
          new T.Vector3(p.x + rnd() * 0.3 - 0.15, p.y + rnd() * 0.36 - 0.18, p.z + rnd() * 0.5 - 0.25),
          new T.Quaternion().setFromEuler(e),
          new T.Vector3(1, 1, 1),
        );
        crystals.setMatrixAt(r * 43 + c, m4);
      }
    }
    stuff.add(ropes, crystals);
    stuff.scale.setScalar(0.9);
    stuff.position.y = -0.4;
    const tag3 = [life4Name(S, "Protein rope", [-1.2, 1.3, 0.7]), life4Name(S, "Mineral crystals", [1, -1.9, 0.7])];
    scene.add(slice, stuff);

    let mode = "normal",
      push = 0,
      zoom = 1,
      open = true;
    const say = () => {
      if (zoom === 2)
        return S.say(
          "A slice of bone, far too big, with only a few cells. Builders add bone, a dissolver clears old bone, sensors feel pushes.",
        );
      if (zoom === 3)
        return S.say(
          mode === "vinegar"
            ? "Vinegar dissolved the mineral. Only protein rope is left, so the bone bends."
            : mode === "bake"
              ? "Baking burnt the protein rope away. Only mineral is left: hard, but it cracks."
              : "Bone is stretchy protein rope plus hard mineral crystals. Far too small to see, not to scale.",
        );
      S.say(
        mode === "vinegar"
          ? "Soaked in vinegar, the mineral is gone and the bone bends like rubber." +
              (push ? "" : " Really it takes days.")
          : mode === "bake"
            ? push > 6
              ? "Baked bone lost its protein. It does not bend: it snaps."
              : "Baked: the protein is gone, only hard mineral is left. Push harder."
            : push
              ? "Normal bone hardly bends: mineral makes it hard, protein makes it tough."
              : "A thigh bone, cut open: hard tube, spongy ends, soft marrow. Push it!",
      );
    };
    const draw = () => {
      const snapped = mode === "bake" && push > 6,
        bend = mode === "vinegar" ? push * 0.1 : mode === "bake" ? (snapped ? 0 : push * 0.003) : push * 0.008, // radians in all
        [c, o] = look[mode];
      mats.bone.color.setHex(c);
      mats.bone.opacity = o;
      mats.bone.transparent = o < 1;
      mats.bone.needsUpdate = true;
      let a = 0,
        x = 0,
        y = -N * L * 0.5;
      segs.forEach((g, i) => {
        if (snapped && i === N / 2) (a += 0.3), (x += 0.12), (y += 0.1);
        a += bend / N;
        g.position.set(x, y, 0);
        g.rotation.z = -a;
        x += Math.sin(a) * L;
        y += Math.cos(a) * L;
      });
      whole.forEach((m) => (m.visible = !open));
      cut.forEach((m) => (m.visible = open));
      arrow.visible = push > 0 && zoom === 1;
      const len = 0.4 + push * 0.12;
      arrow.setLength(len, 0.5, 0.35);
      arrow.position.set(0, 0.8 + len, 0.9);
      crack.visible = snapped && zoom === 1;
      pushTag.visible = push > 0 && zoom === 1;
      pushTag.position.y = 0.8 + len + 0.55;
      bone.visible = zoom === 1;
      tags.forEach((t) => (t.visible = zoom === 1 && open));
      slice.visible = zoom === 2;
      tag2.forEach((t) => (t.visible = zoom === 2));
      stuff.visible = zoom === 3;
      tag3.forEach((t) => (t.visible = zoom === 3));
      ropes.visible = mode !== "bake";
      crystals.visible = mode !== "vinegar";
      tag3[0].visible = zoom === 3 && mode !== "bake";
      tag3[1].visible = zoom === 3 && mode !== "vinegar";
      say();
    };
    S.slider("Push", [0, 10, 0, 1], "", (v) => ((push = v), draw()));
    S.slider("Zoom in", [1, 3, 1, 1], "", (v) => ((zoom = v), draw()));
    S.buttons([
      ["Normal", () => ((mode = "normal"), draw())],
      ["Vinegar", () => ((mode = "vinegar"), draw())],
      ["Baked", () => ((mode = "bake"), draw())],
    ]);
    S.toggle("Cut open", true, (on) => ((open = on), draw()));
    life4Lift(S);
  },
};

// the tooth drawn as a spin of a side outline (radius, height), 0 height at the gum line: enamel and root outside, dentine,
// the pulp room and its canal, the jaw socket and the gum
const TOOTH = {
  crown: [
    [0, 2.05],
    [0.35, 2.0],
    [0.6, 1.85],
    [0.78, 1.4],
    [0.82, 0.8],
    [0.74, 0.2],
    [0.62, 0],
  ],
  root: [
    [0.62, 0],
    [0.58, -0.4],
    [0.5, -1.2],
    [0.36, -2.0],
    [0.2, -2.5],
    [0, -2.62],
  ],
  dentine: [
    [0, 1.8],
    [0.3, 1.75],
    [0.5, 1.62],
    [0.64, 1.3],
    [0.68, 0.8],
    [0.62, 0.2],
    [0.56, 0],
    [0.54, -0.4],
    [0.47, -1.2],
    [0.34, -2.0],
    [0.18, -2.5],
    [0, -2.58],
  ],
  pulp: [
    [0, 1.3],
    [0.25, 1.22],
    [0.38, 0.9],
    [0.38, 0.3],
    [0.3, -0.1],
    [0.12, -0.6],
    [0.07, -1.6],
    [0.05, -2.4],
    [0, -2.5],
  ],
  socket: [
    [0.72, -0.15],
    [0.68, -0.4],
    [0.6, -1.2],
    [0.46, -2.0],
    [0.3, -2.5],
    [0.1, -2.74],
    [0, -2.76],
  ],
  gum: [
    [0.62, -0.15],
    [0.62, 0],
    [0.74, 0.2],
    [0.77, 0.32],
    [0.9, 0.36],
    [1.2, 0.22],
    [1.7, 0.05],
    [1.7, -0.15],
  ],
};
TOOTH.jaw = [...TOOTH.socket, [0, -3], [1.35, -3], [1.35, -0.15]];
// a flat picture of an outline (the points of its right half, closed along the middle line, or a ring piece) drawn on
// both sides of the middle line: the cut face
function toothFace(T, pts, mat, z) {
  const g = new T.Group();
  for (const k of [1, -1]) {
    const m = new T.Mesh(
      new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x * k, y))), {
        depth: 0.003,
        bevelEnabled: false,
      }),
      mat,
    );
    m.position.z = z;
    g.add(m);
  }
  return g;
}
// the same outline spun round the middle line; back is the half away from the child, front the half towards the child
function toothSpin(T, pts, mat) {
  const v = pts.map(([x, y]) => new T.Vector2(x, y)),
    half = (a) => new T.Mesh(new T.LatheGeometry(v, 28, a, Math.PI), mat);
  return { back: half(Math.PI / 2), front: half(-Math.PI / 2) };
}

SIMS["tooth-cutaway"] = {
  title: "Inside a tooth",
  run(S) {
    const { T, scene, camera } = S,
      mat = (c, extra) => lifeMat(T, c, 1, { side: T.DoubleSide, roughness: 0.5, ...extra }),
      m = {
        enamel: mat(0xf6f3ea, { roughness: 0.25 }),
        root: mat(0xd8bf8c),
        dentine: mat(0xf0cf72),
        pulp: mat(0xe0576f),
        jaw: mat(0xe8dcc4),
        gum: mat(0xe98d93),
        fibres: mat(0xd05f68),
        line: new T.LineBasicMaterial({ color: 0x8b2a3a }),
      },
      front = new T.Group(),
      all = new T.Group(),
      parts = {};
    S.ambient.intensity = 1.25;
    camera.position.set(1.6, 2, 10.9);
    S.orbit.target.set(1.6, 0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(all);
    all.add(front);
    const add = (id, ...objs) => (parts[id] = (parts[id] || []).concat(objs));
    // spun outsides: back half stays, front half slides away
    const spin = (id, pts, mt) => {
      const h = toothSpin(T, pts, mt);
      all.add(h.back);
      front.add(h.front);
      add(id, h.back, h.front);
    };
    const crownFull = [...TOOTH.crown],
      rootFull = [...TOOTH.root];
    spin("enamel", crownFull, m.enamel);
    spin("root", rootFull, m.root);
    spin("dentine", TOOTH.dentine, m.dentine);
    spin("pulp", TOOTH.pulp, m.pulp);
    spin("jaw", TOOTH.jaw, m.jaw);
    spin("gum", TOOTH.gum, m.gum);
    // the cut face on the middle line
    const face = (id, pts, mt, z) => {
      const g = toothFace(T, pts, mt, z);
      all.add(g);
      add(id, ...g.children);
    };
    face("jaw", TOOTH.jaw, m.jaw, 0);
    face("gum", TOOTH.gum, m.gum, 0.004);
    const rootEdge = TOOTH.root.filter((p) => p[1] <= -0.15 || true),
      ligament = [...TOOTH.socket, ...rootEdge.slice().reverse().slice(1), [0.61, -0.15]];
    face("fibres", ligament, m.fibres, 0.004);
    face("enamel", [...TOOTH.crown, [0, 0]], m.enamel, 0.007);
    face("root", [...TOOTH.root], m.root, 0.007);
    face("dentine", TOOTH.dentine, m.dentine, 0.012);
    face("pulp", TOOTH.pulp, m.pulp, 0.018);
    // the fibres that hold the root: short lines across the gap to the socket wall
    const at = (pts, y) => {
        const k = pts.findIndex((p, i) => i && p[1] <= y && pts[i - 1][1] >= y),
          [a, b] = [pts[k - 1], pts[k]];
        return a[0] + ((b[0] - a[0]) * (a[1] - y)) / (a[1] - b[1]);
      },
      segs = [];
    for (let y = -0.45; y > -2.4; y -= 0.27)
      for (const side of [1, -1])
        segs.push(side * at(TOOTH.root, y), y, 0.026, side * at(TOOTH.socket, y - 0.14), y - 0.14, 0.026);
    const lg = new T.BufferGeometry();
    lg.setAttribute("position", new T.Float32BufferAttribute(segs, 3));
    const lines = new T.LineSegments(lg, m.line);
    all.add(lines);
    add("fibres", lines);
    // the dentine up close: a patch drawn far bigger than the tooth, with tubes running from the pulp side to the enamel side
    const patch = new T.Group();
    patch.position.set(0.5, -0.3, 0);
    patch.add(
      lifeMesh(T, new T.BoxGeometry(1.2, 3.4, 1), m.pulp, [-2.8, 0, 0]),
      lifeMesh(T, new T.BoxGeometry(4.2, 3.4, 1), m.dentine, [-0.1, 0, 0]),
      lifeMesh(T, new T.BoxGeometry(1.5, 3.4, 1), m.enamel, [2.75, 0, 0]),
    );
    const tube = lifeMat(T, 0x7a4f1d),
      thread = lifeMat(T, 0xf08a3c);
    for (let i = 0; i < 12; i++) {
      const y = -1.5 + i * 0.27;
      patch.add(lifeMesh(T, Object.assign(new T.CylinderGeometry(0.045, 0.045, 4.2, 6), {}), tube, [-0.1, y, 0.52]));
      patch.children.at(-1).rotation.z = Math.PI / 2;
      const th = lifeMesh(T, new T.CylinderGeometry(0.02, 0.02, 2.2, 5), thread, [-1.1, y, 0.54]);
      th.rotation.z = Math.PI / 2;
      patch.add(th);
    }
    scene.add(patch);
    const ptags = [
      S.label("Pulp side", [-2.3, 1.9, 0.8], 0.45),
      S.label("Dentine", [0.4, 1.9, 0.8], 0.45),
      S.label("Enamel side", [3.1, 1.9, 0.8], 0.45),
      S.label("Dentine tubes", [2.4, -2.5, 0.8], 0.45),
      S.label("Living thread", [-1.6, -2.5, 0.8], 0.45),
    ];
    const defs = [
      [
        "enamel",
        "Enamel",
        [-2.1, 1.6, 0.6],
        "The hardest part of your body. It has no living cells, so it cannot grow back.",
      ],
      [
        "dentine",
        "Dentine",
        [-2.1, 0.8, 0.6],
        "Yellow and a little softer, with tiny tubes holding threads of living cells.",
      ],
      ["pulp", "Pulp", [-2.1, 0, 0.6], "The soft middle, with blood and nerves, also inside the root canal."],
      ["root", "Root coat", [-2.1, -0.8, 0.6], "A thin bone-like coat on the root. The holding fibres grow into it."],
      [
        "fibres",
        "Fibres",
        [-2.1, -1.6, 0.6],
        "Thousands of tiny fibres hold the tooth like a hammock, not stuck like a nail.",
      ],
      ["gum", "Gum", [1.4, 0.9, 0.6], "Firm pink skin that wraps round the neck of the tooth."],
      [
        "jaw",
        "Jaw bone",
        [-2.1, -2.4, 0.6],
        "Living bone with a socket for the root. Teeth are not bones: bone has living cells all through.",
      ],
    ].map(([id, name, at, job]) => ({ id, name, at, job, objs: parts[id] }));
    const ZOOM_SAY =
      "Dentine far bigger than in life: tiny tubes run from pulp to enamel, holding threads of living cells.";
    let slide = 0.9,
      zoomed = false,
      view = null;
    const place = () => {
      front.position.x = slide * 3.4;
      patch.visible = zoomed;
      ptags.forEach((t) => (t.visible = zoomed));
      all.visible = !zoomed;
    };
    S.slider("Slide front away", [0, 1, 0.9, 0.05], "", (v) => ((slide = v), place()));
    S.toggle("Zoom into dentine", false, (on) => {
      zoomed = on;
      place();
      if (view) view.only(on ? [] : defs.map((d) => d.id));
      if (on) S.say(ZOOM_SAY);
    });
    view = labelledViewer(S, defs, () =>
      zoomed
        ? ZOOM_SAY
        : "A tooth cut in half, with one root to keep it simple. Slide the front half away, then tap a layer.",
    );
    body2Names(S, 1.5);
  },
};

// a thick curved strip seen end-on and pushed back for `depth`: set(outerPoints, innerPoints) moves it (n + 1 points each)
function body2Ribbon(T, mat, n, depth) {
  const pos = new Float32Array(3 * 6 * (n + 1)),
    idx = [],
    geo = new T.BufferGeometry(),
    mesh = new T.Mesh(geo, mat),
    row = (k, i) => 2 * (n + 1) * k + 2 * i; // face group k: 0 the cut end, 1 the outside, 2 the inside
  for (let k = 0; k < 3; k++)
    for (let i = 0; i < n; i++) {
      const a = row(k, i);
      idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
    }
  geo.setIndex(idx);
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  mesh.frustumCulled = false;
  return {
    mesh,
    set(outer, inner) {
      const put = (v, x, y, z) => ((pos[3 * v] = x), (pos[3 * v + 1] = y), (pos[3 * v + 2] = z));
      for (let i = 0; i <= n; i++) {
        const [o, p] = [outer[i], inner[i]];
        put(row(0, i), o[0], o[1], depth / 2);
        put(row(0, i) + 1, p[0], p[1], depth / 2);
        put(row(1, i), o[0], o[1], depth / 2);
        put(row(1, i) + 1, o[0], o[1], -depth / 2);
        put(row(2, i), p[0], p[1], depth / 2);
        put(row(2, i) + 1, p[0], p[1], -depth / 2);
      }
      geo.attributes.position.needsUpdate = true;
      geo.computeVertexNormals();
    },
  };
}

SIMS["embryo-fold"] = {
  title: "From flat sheets to a body",
  run(S) {
    const { T, scene, camera } = S,
      DEPTH = 2.4,
      LN = 2.4, // the length of the nerve plate, kept the same as it folds
      LS = 2.9, // the length of the skin on each side of it
      THICK = 0.22,
      N = 36,
      mk = (c) => lifeMat(T, c, 1, { side: T.DoubleSide, roughness: 0.55 }),
      look = { skin: mk(0x5aa0e8), nerve: mk(0x9b6fe0), middle: mk(0xe0605a), inner: mk(0xf2c14e) },
      strips = {
        skinL: body2Ribbon(T, look.skin, N, DEPTH),
        skinR: body2Ribbon(T, look.skin, N, DEPTH),
        nerve: body2Ribbon(T, look.nerve, N, DEPTH),
        middle: body2Ribbon(T, look.middle, N, DEPTH),
        inner: body2Ribbon(T, look.inner, N, DEPTH),
      };
    S.ambient.intensity = 1.3;
    camera.position.set(1.8, 3.2, 8);
    S.orbit.target.set(0, -0.6, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    const grp = new T.Group();
    grp.add(...Object.values(strips).map((s) => s.mesh));
    scene.add(grp);
    // a thick line through points [x, y], with its two faces
    const thick = (pts) =>
      pts.map(([x, y], i) => {
        const [a, b] = [pts[Math.max(0, i - 1)], pts[Math.min(pts.length - 1, i + 1)]],
          [dx, dy] = [b[0] - a[0], b[1] - a[1]],
          len = Math.hypot(dx, dy) || 1,
          [nx, ny] = [-dy / len, dx / len];
        return [
          [x + (nx * THICK) / 2, y + (ny * THICK) / 2],
          [x - (nx * THICK) / 2, y - (ny * THICK) / 2],
        ];
      });
    let f = 0.3,
      tags = {};
    const draw = () => {
      const fn = Math.min(1, f / 0.5), // how far the nerve plate has folded
        fb = 0.9 * Math.max(0, (f - 0.5) / 0.5), // how far the body has curled under
        alpha = Math.max(0.02, fn * 2 * Math.PI),
        r = LN / alpha,
        h = r * (1 - Math.cos(alpha / 2)),
        c = 2 * r * Math.sin(alpha / 2),
        X = c / 2 + LS,
        // the arc's floor is lowest in the middle, its two edges are level with the skin
        arc = Array.from({ length: N + 1 }, (_, i) => {
          const psi = (i / N - 0.5) * alpha;
          return [r * Math.sin(psi), r - r * Math.cos(psi) - h];
        }),
        flat = (x0, x1, y, dip) =>
          Array.from({ length: N + 1 }, (_, i) => {
            const x = x0 + ((x1 - x0) * i) / N,
              w = Math.max(c / 2, r) + 0.5;
            return [x, y - (dip ? h * Math.max(0, 1 - (x / w) ** 2) ** 2 : 0)];
          }),
        curl = ([x, y]) => {
          if (fb < 0.001) return [x, y];
          const R = (2 * X) / (2 * Math.PI * fb),
            th = x / R;
          return [(R + y) * Math.sin(th), (R + y) * Math.cos(th) - R];
        },
        set = (strip, pts) => {
          const t = thick(pts),
            o = t.map((p) => curl(p[0])),
            i = t.map((p) => curl(p[1]));
          strip.set(o, i);
        };
      set(strips.skinL, flat(-X, -c / 2, 0, false));
      set(strips.skinR, flat(c / 2, X, 0, false));
      set(strips.nerve, arc);
      set(strips.middle, flat(-X, X, -0.26, true));
      set(strips.inner, flat(-X, X, -0.52, true));
      grp.position.y = 0.4 + 0.5 * fb;
      // names follow their layers while the sheets are flat, and stand round the body once it has curled
      const w = Math.min(1, fb * 4),
        put = (id, x, y, [sx, sy]) => {
          const [px, py] = curl([x, y]);
          tags[id]?.position.set(px + (sx - px) * w, py + grp.position.y + (sy - py - grp.position.y) * w, 1.3);
        };
      put("skin", -X * 0.62, 0.55, [-2.4, 0.9]);
      put("nerve", 0.2, 0.9 + 0.1 * (1 - fn), [0, 2.6]);
      put("middle", -X * 0.8, -0.9, [-2.4, -0.3]);
      put("inner", X * 0.75, -1.2, [2.4, -0.3]);
      S.say(
        f < 0.04
          ? "A cut across a tiny flat embryo: three sheets, like dosa layers. Slide to fold it (simplified: real folding is messier)."
          : f < 0.5
            ? "A groove sinks along the back of the outer layer. Its edges rise and meet, closing it into a tube."
            : f < 0.55
              ? "The groove has closed into the nerve tube, and skin has closed over it. The brain and spinal cord start here."
              : f < 0.9
                ? "Now the sides curl under. The inner sheet rolls into a tube that will be the gut."
                : "A tube in a tube: skin outside, gut inside, nerve tube on the back. The belly stays open a little, where the belly button will be.",
      );
    };
    S.slider("Fold", [0, 1, 0.3, 0.01], "", (v) => ((f = v), draw()));
    const parts = [
      ["skin", "Outer layer", "Makes the skin, hair, nails and tooth enamel, and the nerve tube."],
      ["nerve", "Nerve tube", "Part of the outer layer. It becomes the brain, the spinal cord and the nerves."],
      ["middle", "Middle layer", "Makes the muscles, bones, heart and blood."],
      ["inner", "Inner layer", "Makes the lining of the gut and the lungs."],
    ].map(([id, name, job]) => ({
      id,
      name,
      at: [0, 0, 0],
      job,
      objs: id === "skin" ? [strips.skinL.mesh, strips.skinR.mesh] : [strips[id].mesh],
    }));
    labelledViewer(S, parts, () => "Tap a layer to see what it will make. Slide to fold the flat sheets into a body.");
    tags = Object.fromEntries(
      parts.map((p) => [p.id, scene.children.find((o) => o.isSprite && o.userData.text === p.name)]),
    );
    body2Names(S, 1.4);
    draw();
  },
};

// how long a baby is (head to bottom, in cm) at a week of pregnancy, and the fruit that is about as long. Averages from
// common growth charts; babies differ. Weeks are counted as doctors count them (the first cell is made at about week 2).
const BABY_LENGTH = [
  [4, 0.2],
  [6, 0.6],
  [8, 1.6],
  [10, 3.1],
  [12, 5.4],
  [16, 11.6],
  [20, 16.4],
  [24, 21],
  [28, 25.4],
  [32, 28.9],
  [36, 32.2],
  [40, 35.5],
];
const BABY_HEEL = [
  [20, 25.6],
  [24, 30],
  [28, 37.6],
  [32, 42.4],
  [36, 47.4],
  [40, 51.2],
]; // head to heel, when stretched out
const BABY_FRUIT = [
  [4, "a sesame seed", 0.3, 0.2, 0xe6d6b0],
  [6, "a grain of rice", 0.6, 0.25, 0xf4efe0],
  [8, "a rajma bean", 1.5, 0.9, 0x8a2f2a],
  [10, "a ber", 3, 2.8, 0xc9803a],
  [12, "a lime", 5, 5, 0x7cc04a],
  [16, "a mango", 11, 8, 0xf2b53a],
  [20, "a banana", 18, 3.6, 0xf5de52],
  [24, "a papaya", 21, 9, 0xf09a3e],
  [28, "an aubergine", 24, 8, 0x6a3a8c],
  [32, "a lauki", 29, 12, 0xa9d58a],
  [36, "a pineapple", 30, 13, 0xd9a43a],
  [40, "a watermelon", 35, 20, 0x4f9a52],
];
// a value read from a table of [week, number] rows, in between the rows by their ratio (growth is by multiplying)
const babyRead = (tab, w) => {
  if (w <= tab[0][0]) return tab[0][1];
  const k = tab.findIndex((r) => r[0] >= w);
  if (k < 0) return tab.at(-1)[1];
  const [[w0, a], [w1, b]] = [tab[k - 1], tab[k]];
  return a * (b / a) ** ((w - w0) / (w1 - w0));
};

SIMS["forty-weeks"] = {
  title: "A baby grows for forty weeks",
  run(S) {
    const { T, scene, camera } = S,
      K = 3, // the baby is always drawn 3 long, from head to bottom: the womb and the fruit are drawn at the same scale
      skin = lifeMat(T, 0xe8a58e, 1, { roughness: 0.6 }),
      womb = lifeMesh(
        T,
        new T.SphereGeometry(1, 36, 24),
        lifeMat(T, 0xf0a0b0, 0.3, { side: T.DoubleSide, depthWrite: false }),
        [0, 0, 0],
      ),
      water = lifeMesh(
        T,
        new T.SphereGeometry(1, 28, 20),
        lifeMat(T, 0x8cc8f0, 0.18, { depthWrite: false }),
        [0, 0, 0],
      ),
      placenta = lifeMesh(T, new T.CylinderGeometry(1, 1, 0.14, 24), lifeMat(T, 0xb04858), [0, 0, 0]),
      cordMat = lifeMat(T, 0xd8c8c0),
      baby = new T.Group(),
      ball = (r) => new T.Mesh(new T.SphereGeometry(r, 16, 12), skin),
      head = ball(0.5),
      torso = Array.from({ length: 14 }, () => ball(0.14)),
      limb = () => new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1, 8), skin),
      limbs = Array.from({ length: 8 }, limb), // two arms (upper, lower) and two legs, each of two pieces
      joints = Array.from({ length: 8 }, () => ball(0.066)),
      tail = lifeMesh(T, new T.ConeGeometry(0.05, 0.16, 8), skin, [0, 0, 0]),
      cells = new T.Group(),
      fruit = new T.Mesh(new T.SphereGeometry(0.5, 24, 16), lifeMat(T, 0xffffff)),
      womLabel = life4Name(S, "Womb", [0, 0, 0.5]),
      waterLabel = life4Name(S, "Water", [0, 0, 0.5]),
      babyLabel = life4Name(S, "Baby", [-2, 0.3, 0.9]),
      plLabel = life4Name(S, "Placenta", [0, 0, 0.5]),
      cordLabel = life4Name(S, "Cord", [0, 0, 0.5]),
      fruitLabel = life4Name(S, "fruit", [4.4, 0, 0.9], 0.5),
      cellLabel = life4Name(S, "First cell", [0, -1.4, 0.9]),
      ballLabel = life4Name(S, "Ball of cells", [0, -1.4, 0.9]),
      info = mechText(S, [0, 0, 0], 0.011, 3, true);
    let cord = null;
    S.ambient.intensity = 1.2;
    camera.position.set(0.8, 0.8, 11);
    S.orbit.target.set(0.9, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    baby.add(head, ...torso, ...limbs, ...joints, tail);
    baby.scale.setScalar(K);
    // the first cells: one big ball, then a ball of cells
    for (let i = 0; i < 16; i++) {
      const y = 1 - (2 * (i + 0.5)) / 16,
        r = Math.sqrt(1 - y * y),
        a = i * 2.39996;
      cells.add(
        lifeMesh(T, new T.SphereGeometry(0.38, 14, 10), lifeMat(T, 0xf4c9b8), [
          Math.cos(a) * r * 0.75,
          y * 0.75,
          Math.sin(a) * r * 0.75,
        ]),
      );
    }
    const first = lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, 0xf4c9b8), [0, 0, 0]);
    first.add(lifeMesh(T, new T.SphereGeometry(0.28, 14, 10), lifeMat(T, 0xb07aa8), [0.1, 0.1, 0.55]));
    scene.add(womb, water, placenta, baby, cells, first, fruit);
    const spineAt = (t) => {
        const a = 0.9 - t * 3.3,
          rho = 1 / 3.3;
        return new T.Vector3(rho * Math.sin(a), rho * Math.cos(a), 0);
      },
      inward = (p) => p.clone().multiplyScalar(-1).normalize(),
      along = (t) =>
        spineAt(Math.min(1, t) + 0.01)
          .sub(spineAt(Math.min(1, t)))
          .normalize();
    let week = 20,
      fruitOn = true,
      seeThrough = true,
      numbers = false;
    const draw = () => {
      const w = week,
        embryo = w >= 4,
        crl = embryo ? babyRead(BABY_LENGTH, w) : 0.01,
        hf = Math.max(0.28, 0.5 - ((w - 8) * 0.22) / 32),
        len = 0.06 + 0.34 * Math.min(1, Math.max(0, (w - 6) / 34)) ** 0.8,
        cav = w < 12 ? 5 + 0.58 * w : w,
        ratio = cav / Math.max(crl, 0.05),
        shown = Math.min(ratio, 1.7);
      camera.position.z = 11 - 2 * Math.min(1, Math.max(0, (w - 12) / 16));
      baby.visible = embryo;
      cells.visible = w === 3;
      first.visible = cellLabel.visible = w <= 2;
      ballLabel.visible = w === 3;
      first.scale.setScalar(1);
      const H = embryo ? K * shown : 0;
      womb.visible = water.visible = embryo && seeThrough;
      womb.scale.set(H * 0.42, H * 0.5, H * 0.42);
      water.scale.set(H * 0.4, H * 0.48, H * 0.4);
      womLabel.visible = womb.visible;
      womLabel.position.set(-H * 0.12, H * 0.5 * 0.82, 0.9);
      waterLabel.visible = womb.visible;
      waterLabel.position.set(-H * 0.02, -H * 0.5 * 0.82, 0.9);
      babyLabel.visible = embryo;
      babyLabel.userData.set(w < 9 ? "Embryo" : "Baby");
      babyLabel.position.set(-K * 0.35 - 0.9, 0.3, 0.9);
      if (embryo) {
        // the body
        const hc = spineAt(hf * 0.5).add(inward(spineAt(hf * 0.5)).multiplyScalar(0.05));
        head.scale.setScalar(hf * 0.92);
        head.position.copy(hc);
        const r0 = w < 9 ? 0.13 : 0.17;
        torso.forEach((b, i) => {
          b.position.copy(spineAt(hf * 0.7 + ((0.99 - hf * 0.7) * i) / 13));
          b.scale.setScalar(r0 / 0.14);
        });
        tail.visible = w >= 5 && w < 9;
        tail.position.copy(spineAt(1.02));
        tail.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), along(1).multiplyScalar(-1).negate());
        tail.scale.setScalar(1 + (9 - w) * 0.1);
        const ts = hf + 0.05,
          tp = 0.9,
          segs = [];
        for (const z of [0.13, -0.13]) {
          const s = spineAt(ts)
              .add(new T.Vector3(0, 0, z))
              .addScaledVector(inward(spineAt(ts)), 0.06),
            n = inward(spineAt(ts)),
            T1 = along(ts),
            e = s
              .clone()
              .addScaledVector(n, len * 0.45)
              .addScaledVector(T1, len * 0.25),
            h = e
              .clone()
              .addScaledVector(T1, -len * 0.4)
              .addScaledVector(n, len * 0.25),
            hp = spineAt(tp)
              .add(new T.Vector3(0, 0, z))
              .addScaledVector(inward(spineAt(tp)), 0.06),
            n2 = inward(spineAt(tp)),
            T2 = along(tp),
            k = hp
              .clone()
              .addScaledVector(n2, len * 0.5)
              .addScaledVector(T2, -len * 0.35),
            f = k
              .clone()
              .addScaledVector(T2, len * 0.45)
              .addScaledVector(n2, len * 0.1);
          segs.push([s, e], [e, h], [hp, k], [k, f]);
        }
        const joint = [];
        segs.forEach(([a, b], i) => {
          boneLink(T, limbs[i], a, b);
          joint.push(a, b);
        });
        joints.forEach((j, i) => j.position.copy(joint[i * 2 + 1] || joint[0]));
        joints.forEach((j) => (j.visible = true));
        cord?.geometry.dispose();
        if (cord) scene.remove(cord);
        const bw = K,
          from = spineAt(0.62)
            .add(inward(spineAt(0.62)).multiplyScalar(0.1))
            .multiplyScalar(bw),
          to = new T.Vector3(H * 0.4 * 0.92, H * 0.1, 0),
          mid = from
            .clone()
            .lerp(to, 0.5)
            .add(new T.Vector3(0.2, -0.3, 0.3));
        cord = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([from, mid, to]), 20, 0.05, 6), cordMat);
        cord.visible = w >= 6 && seeThrough;
        scene.add(cord);
        placenta.visible = w >= 6 && seeThrough;
        placenta.rotation.z = Math.PI / 2;
        placenta.position.set(H * 0.4 * 0.97, H * 0.1, 0);
        placenta.scale.set(Math.min(1.1, 0.25 + H * 0.12), 1, Math.min(1.1, 0.25 + H * 0.12));
        plLabel.visible = placenta.visible;
        cordLabel.visible = placenta.visible;
        plLabel.position.set(H * 0.4 + 0.7, H * 0.1 + 0.7, 0.9);
        cordLabel.position.set(from.x * 0.4 + to.x * 0.6 - 0.2, from.y * 0.3 + to.y * 0.7 - 0.8, 0.9);
      } else {
        cord && (cord.visible = false);
        placenta.visible = plLabel.visible = cordLabel.visible = false;
      }
      // the fruit, at the same scale as the baby
      const fr = BABY_FRUIT.filter((f) => f[0] <= w).at(-1);
      fruit.visible = fruitLabel.visible = fruitOn && !!fr;
      if (fr) {
        const [, name, cm, wd, col] = fr,
          k = K / crl;
        fruit.material.color.setHex(col);
        fruit.scale.set(wd * k, cm * k, wd * k);
        fruit.position.set(Math.max(3.7, H * 0.42 + 1.2 + (wd * k) / 2), 0, 0);
        fruitLabel.position.set(fruit.position.x, 0, 0.9 + (wd * k) / 2);
        fruitLabel.userData.set(name);
        fruit.rotation.z = name === "a banana" ? 0.5 : 0;
      }
      const heel = w >= 20 ? babyRead(BABY_HEEL, w) : 0;
      info.sp.visible = numbers;
      info.set(
        w <= 3
          ? [`Week ${w}`, "as wide as a hair"]
          : [`Week ${w}`, `Head to bottom: ${crl < 10 ? crl.toFixed(1) : Math.round(crl)} cm`].concat(
              heel ? [`Head to heel: ${Math.round(heel)} cm`] : [],
            ),
      );
      const size = fruitOn && fr ? `, about as long as ${fr[1]}` : "";
      S.say(
        w <= 2
          ? "Week 2: the very first cell, as wide as a hair. It is drawn huge here."
          : w === 3
            ? "Week 3: a ball of cells. The first cell has split again and again."
            : (w < 8
                ? `Week ${w}: an embryo${size}. Body parts start to form; a tiny heart beats by about week 6.`
                : w < 13
                  ? `Week ${w}: ${w < 9 ? "an embryo, called a foetus from about week 9" : "a foetus"}${size}. Fingers and toes are formed.`
                  : w < 28
                    ? `Week ${w}: the baby grows and moves${size}. Fingerprints form, and sounds can be heard.`
                    : `Week ${w}: the baby gets bigger and fatter${size}. Lungs get ready for air.`) +
              (w >= 36 ? " Born between week 37 and 42; the due date is a guess." : "") +
              (ratio > 2 ? " Womb drawn too small." : ""),
      );
    };
    S.slider("Week", [2, 40, 20, 1], "", (v) => ((week = v), draw()));
    S.toggle("Fruit to compare", true, (on) => ((fruitOn = on), draw()));
    S.toggle("See the womb", true, (on) => ((seeThrough = on), draw()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
  },
};

SIMS["organs-peel"] = {
  title: "Peel the layers of a body",
  run(S) {
    const { T, scene, camera } = S,
      mat = (c, o = 1, extra) => lifeMat(T, c, o, { emissive: 0x000000, roughness: 0.55, ...extra }),
      m = {
        skin: mat(0xc98f6a, 1),
        ribs: mat(0xf1e8d2),
        skull: mat(0xf1e8d2, 0.45),
        brain: mat(0xe9a0b8),
        lungs: mat(0xf29aa4, 0.92),
        heart: mat(0xc8283a),
        diaphragm: mat(0x9a7fc4, 0.8, { side: T.DoubleSide }),
        liver: mat(0x8a3a2a),
        stomach: mat(0xf2b88c),
        gut: mat(0xf0c07a),
        kidneys: mat(0xa04b3a),
      },
      body = new T.Group(),
      parts = {},
      add = (id, ...objs) => {
        (parts[id] = parts[id] || []).push(...objs);
        body.add(...objs);
        return objs[0];
      },
      el = (geo, id, [x, y, z], [sx, sy, sz] = [1, 1, 1], rot = [0, 0, 0]) => {
        const o = lifeMesh(T, geo, m[id], [x, y, z], [sx, sy, sz]);
        o.rotation.set(...rot);
        return add(id, o);
      },
      sph = new T.SphereGeometry(1, 24, 16);
    S.ambient.intensity = 1.3;
    camera.position.set(0, 2.4, 11.5);
    S.orbit.target.set(0, 1.6, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    scene.add(body);
    // skin: a rounded trunk, shoulders, neck, head, arms and the tops of the legs
    const capsule = (a, b, r) => {
      const o = boneRod(T, a, b, r, m.skin);
      return add("skin", o);
    };
    el(new T.CapsuleGeometry(0.9, 2.4, 8, 20), "skin", [0, 0.2, 0], [1.15, 1, 0.62]);
    el(sph, "skin", [0, 3.0, 0], [0.62, 0.7, 0.62]);
    capsule([0, 2.3, 0], [0, 2.7, 0], 0.26);
    for (const k of [1, -1]) {
      el(sph, "skin", [k * 1.02, 1.8, 0], [0.4, 0.4, 0.4]);
      capsule([k * 1.1, 1.75, 0], [k * 1.55, -0.3, 0.05], 0.24);
      capsule([k * 0.5, -1.5, 0], [k * 0.55, -2.7, 0], 0.4);
    }
    // bones that guard: ribs round the chest, the breastbone, the backbone and the skull
    for (let i = 0; i < 8; i++) {
      const rib = el(
        new T.TorusGeometry(1, 0.045, 8, 40),
        "ribs",
        [0, 1.75 - i * 0.2, 0],
        [0.9 - Math.abs(i - 3) * 0.015, 1, 0.5],
        [Math.PI / 2, 0, 0],
      );
      rib.scale.set(0.95 - Math.abs(i - 3) * 0.03, 0.5, 1);
    }
    el(new T.BoxGeometry(0.14, 1.4, 0.06), "ribs", [0, 1.15, 0.52]);
    for (let i = 0; i < 18; i++) el(new T.CylinderGeometry(0.1, 0.1, 0.1, 10), "ribs", [0, 2.2 - i * 0.2, -0.45]);
    el(sph, "skull", [0, 3.05, 0], [0.57, 0.64, 0.57]);
    el(sph, "brain", [0, 3.08, 0], [0.48, 0.52, 0.5]);
    // organs
    el(sph, "lungs", [-0.55, 1.1, -0.02], [0.45, 0.85, 0.36], [0, 0, 0.08]);
    el(sph, "lungs", [0.55, 1.1, -0.02], [0.4, 0.8, 0.36], [0, 0, -0.08]);
    el(sph, "heart", [0.15, 0.9, 0.14], [0.3, 0.4, 0.28], [0, 0, 0.5]);
    el(new T.SphereGeometry(1, 24, 10, 0, Math.PI * 2, 0, Math.PI / 2), "diaphragm", [0, 0.25, 0], [1.0, 0.45, 0.5]);
    el(sph, "liver", [-0.4, -0.05, 0.14], [0.7, 0.34, 0.4], [0, 0, 0.18]);
    el(sph, "stomach", [0.5, -0.1, 0.22], [0.36, 0.28, 0.28], [0, 0, 0.7]);
    const gut = new T.Group();
    const small = [];
    for (let r = 0; r < 5; r++)
      for (let c = 0; c < 4; c++)
        small.push([(r % 2 ? 1 : -1) * (-0.55 + c * 0.37), -0.62 - r * 0.17, 0.08 + (c % 2) * 0.12]);
    gut.add(
      bodyTube(T, small, 0.085, m.gut),
      bodyTube(
        T,
        [
          [-0.82, -0.55, 0.1],
          [-0.88, -1.4, 0.1],
          [0.88, -1.4, 0.1],
          [0.82, -0.55, 0.1],
          [0.3, -0.42, 0.18],
        ],
        0.11,
        m.gut,
      ),
    );
    add("gut", gut);
    for (const k of [1, -1]) el(sph, "kidneys", [k * 0.45, 0.1, -0.33], [0.2, 0.34, 0.15]);
    const defs = [
      ["brain", "Brain", [-1.7, 3.2, 0.6], "Controls the body and thinks. The skull guards it."],
      ["skull", "Skull", [1.7, 3.5, 0.6], "A hard bony helmet that guards the brain."],
      ["lungs", "Lungs", [-2.7, 1.7, 0.6], "Two soft bags that fill with air when you breathe in."],
      [
        "ribs",
        "Ribs",
        [2.7, 2.0, 0.6],
        "A cage of bones that guards the heart and lungs. The backbone is at the back.",
        "Ribs, spine",
      ],
      [
        "heart",
        "Heart",
        [2.7, 1.0, 0.6],
        "A muscle pump. It pushes blood round the body. It sits a little to the left.",
      ],
      [
        "diaphragm",
        "Diaphragm",
        [-2.7, 0.6, 0.6],
        "A sheet of muscle under the lungs. It moves down when you breathe in.",
      ],
      ["liver", "Liver", [-2.7, -0.4, 0.6], "The body's big workshop. It sits on the right, under the diaphragm."],
      ["stomach", "Stomach", [2.7, 0, 0.6], "A stretchy bag where food is mixed and broken down."],
      ["gut", "Intestines", [-2.7, -1.4, 0.6], "A long coiled tube. Food is broken down and taken in here."],
      ["kidneys", "Kidneys", [2.7, -0.9, 0.6], "Two kidneys, at the back. They clean the blood and make urine."],
      ["skin", "Skin", [2.7, -1.9, 0.6], "Skin covers and protects the whole body."],
    ].map(([id, name, at, job, tag]) => ({ id, name, at, job, tag, objs: parts[id] }));
    const stages = [
      ["skin"],
      ["skin", "ribs", "skull", "brain", "lungs", "heart", "diaphragm", "liver", "stomach", "gut"],
      ["brain", "lungs", "heart", "diaphragm", "liver", "stomach", "gut"],
      ["brain", "lungs", "heart", "diaphragm", "kidneys"],
    ];
    const words = [
      "A body from outside. Slide to peel the layers away. (Colours only help: real organs are not these colours.)",
      "Skin peeled away. Ribs guard the heart and lungs, and the skull guards the brain.",
      "Bones peeled away. The heart sits between the lungs; the stomach and liver sit below.",
      "The front organs are peeled away. Behind them, near the back, sit the kidneys.",
    ];
    let view = null,
      stage = 1;
    const apply = () => {
      view.solid(m.skin, stage === 0 ? 1 : 0.1);
      view.only(stages[stage]);
    };
    S.slider("Peel", [0, 3, 1, 1], "", (v) => ((stage = v), view && (apply(), S.say(words[stage]))));
    S.toggle("Wider build", false, (on) => body.scale.set(on ? 1.2 : 1, 1, on ? 1.12 : 1));
    view = labelledViewer(S, defs, () => words[stage]);
    body2Names(S, 1.25);
    apply();
    view.refresh();
    S.frame((dt, t) => {
      if (S.calm) return;
      const beat = Math.max(0, Math.sin(t * 7)) ** 3;
      parts.heart[0].scale.set(0.3, 0.4, 0.28).multiplyScalar(1 + beat * 0.07);
      for (const l of parts.lungs) l.scale.z = 0.36 * (1 + 0.04 * Math.sin(t * 1.6));
    });
  },
};

// a length in metres in words: 3.2 mm, 70 µm, 100 nm
const sizeWords = (m) => {
  const [v, u] = m >= 1e-3 ? [m * 1e3, "mm"] : m >= 1e-6 ? [m * 1e6, "µm"] : [m * 1e9, "nm"],
    s = +v.toPrecision(2);
  return `${s} ${u}`;
};

SIMS["size-ladder"] = {
  title: "How small is a microbe?",
  run(S) {
    const { T, scene, camera } = S,
      WIDE = 8, // the picture is this many units across, whatever the zoom
      ball = (r, c, [x, y, z], [sx, sy, sz] = [1, 1, 1]) =>
        lifeMesh(T, new T.SphereGeometry(r, 16, 12), lifeMat(T, c), [x, y, z], [sx, sy, sz]),
      rod = (len, r, c) => {
        const o = lifeMesh(T, new T.CapsuleGeometry(r, len, 6, 12), lifeMat(T, c), [0, 0, 0]);
        o.rotation.z = Math.PI / 2;
        return o;
      },
      make = {
        seed: () => ball(0.5, 0xa8742c, [0, 0, 0]),
        hair: () => {
          const h = lifeMesh(T, new T.CylinderGeometry(0.5, 0.5, 60, 14), lifeMat(T, 0x2a1d17), [0, 0, 0]);
          h.rotation.z = Math.PI / 2;
          return h;
        },
        yeast: () => {
          const g = new T.Group();
          g.add(ball(0.38, 0xd8c08a, [-0.1, 0, 0], [1, 0.85, 0.85]), ball(0.17, 0xd8c08a, [0.4, 0.1, 0]));
          return g;
        },
        bacterium: () => {
          const g = new T.Group(),
            pts = Array.from({ length: 14 }, (_, i) => new T.Vector3(0.45 + i * 0.12, Math.sin(i * 1.1) * 0.08, 0));
          g.add(
            rod(0.55, 0.2, 0x6fbf5a),
            new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 30, 0.013, 5), lifeMat(T, 0x6fbf5a)),
          );
          g.position.x = 0;
          return g;
        },
        virus: () => {
          const v = germVirion(T, 0.45, 0).g;
          return v;
        },
        protein: () => {
          const g = new T.Group();
          for (let i = 0; i < 14; i++) {
            const a = i * 2.4,
              r = 0.25 + (i % 3) * 0.08;
            g.add(
              ball(0.17, i % 2 ? 0x7b6fe0 : 0xb08ae8, [Math.cos(a) * r * 1.2, Math.sin(a * 1.3) * r, Math.sin(a) * r]),
            );
          }
          return g;
        },
        sugar: () => {
          const g = new T.Group();
          for (let i = 0; i < 6; i++) {
            const a = (i / 6) * Math.PI * 2;
            g.add(ball(0.14, i === 5 ? 0xe84a4a : 0x555a66, [Math.cos(a) * 0.32, Math.sin(a) * 0.32, 0]));
          }
          for (const [x, y] of [
            [0.55, 0.45],
            [-0.55, 0.45],
            [0, -0.65],
            [-0.7, -0.2],
          ])
            g.add(ball(0.11, 0xe84a4a, [x, y, 0]));
          return g;
        },
      },
      // name, real width in metres, the place on the picture
      items = [
        ["seed", "Mustard seed", 1e-3, [0, 0.3]],
        ["hair", "A hair", 70e-6, [0, 2.5]],
        ["yeast", "Yeast cell", 5e-6, [-1.9, 0.3]],
        ["bacterium", "Bacterium", 2e-6, [2.2, 0.3]],
        ["virus", "Virus", 100e-9, [-1.9, -1.2]],
        ["protein", "Protein", 5e-9, [0.2, -1.2]],
        ["sugar", "Sugar molecule", 1e-9, [2.4, -1.25]],
      ].map(([id, name, size, at]) => {
        const o = make[id](),
          label = life4Name(S, name, [at[0], at[1], 0.5], 0.75);
        o.position.set(at[0], at[1], 0);
        scene.add(o);
        return { id, name, size, at, o, label };
      });
    S.ambient.intensity = 1.4;
    camera.position.set(0, 0.7, 13.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    // the ruler along the bottom: the whole bar is as wide as the picture
    const bar = lifeMesh(T, new T.BoxGeometry(WIDE, 0.07, 0.07), lifeMat(T, 0xffffff), [0, -2.9, 0]),
      note = life4Name(S, "", [0, -3.4, 0.5], 0.75);
    scene.add(bar);
    for (let i = 0; i <= 8; i++)
      scene.add(
        lifeMesh(T, new T.BoxGeometry(0.05, i % 4 ? 0.2 : 0.35, 0.05), lifeMat(T, 0xffffff), [-WIDE / 2 + i, -2.9, 0]),
      );
    let z = 0.4,
      sizes = false;
    const draw = () => {
      const field = 10 ** (-2 - z),
        small = [];
      for (const it of items) {
        const u = (it.size / field) * WIDE,
          shown = u >= 0.03 && u <= 3.2;
        it.o.visible = it.label.visible = shown;
        if (shown) {
          it.o.scale.setScalar(u);
          it.label.position.set(it.at[0], it.at[1] - Math.min(u / 2 + 0.4, 1), 0.5);
          if (it.id === "bacterium") it.o.position.x = it.at[0] - u * 0.5;
          if (it.id === "yeast") it.o.position.x = it.at[0];
          it.label.userData.set(sizes ? `${it.name}: ${sizeWords(it.size)}` : it.name);
        } else if (u < 0.03) small.push(it.name.toLowerCase().replace(/ (cell|molecule)$/, ""));
      }
      note.userData.set(sizes ? `Ruler: ${sizeWords(field)}` : "Ruler");
      S.say(
        "Zoom in: each step is 10× closer. All are drawn true to the ruler." +
          (small.length ? ` Too small to see: ${small.join(", ")}.` : ""),
      );
    };
    S.slider("Zoom in", [0, 6.5, 0.4, 0.05], "", (v) => ((z = v), draw()));
    S.toggle("Show sizes", false, (on) => ((sizes = on), draw()));
    life4Lift(S);
  },
};

const ODDS_GATES = ["Water", "Snail", "Plant", "Cow"]; // a liver fluke's journey: egg in water, a snail, a water plant, a cow

SIMS["odds-gates"] = {
  title: "Why a parasite lays so many eggs",
  run(S) {
    const { T, scene, camera } = S,
      W = 6, // the width of a gate
      DEPTH = 1.4,
      TOP = 2.6,
      ROWS = [1.5, 0.5, -0.5, -1.5], // the height of each gate
      BIN = -2.6,
      MAX = 20000,
      rnd = simRandom(11),
      // every egg's place at each gate, drawn once, so the same eggs fall the same way every time
      spots = Array.from({ length: MAX }, () => ({
        x: [0, 1, 2, 3, 4].map(() => (rnd() - 0.5) * W),
        z: (rnd() - 0.5) * DEPTH * 0.8,
        at: rnd() * 3,
      })),
      boxMat = lifeMat(T, 0x8a7a63),
      halves = ROWS.map((y) => {
        const pair = [0, 1].map(() => lifeMesh(T, new T.BoxGeometry(1, 0.14, DEPTH), boxMat, [0, y, 0]));
        scene.add(...pair);
        return pair;
      }),
      moving = bodyDots(S, MAX, 0xf7e7b0, 0.22),
      lost = bodyDots(S, MAX, 0x8c95aa, 0.22),
      grown = bodyDots(S, MAX, 0x5fe06f, 0.3),
      tally = mechText(S, [0, 0, 0.6], 0.012, 5, true),
      bin = lifeMesh(T, new T.BoxGeometry(W + 0.4, 0.1, DEPTH), lifeMat(T, 0x3b6f4a), [0, BIN - 0.1, 0]),
      binName = life4Name(S, "Adults", [0, BIN - 0.55, 0.6]),
      p = { eggs: 1000, odds: 10 };
    S.ambient.intensity = 1.3;
    camera.position.set(0.5, 1.5, 12);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    scene.add(bin);
    ROWS.forEach((y, i) => life4Name(S, `${i + 1} ${ODDS_GATES[i]}`, [W / 2 + 1, y, 0.6]));
    life4Name(S, "Eggs", [3.2, TOP + 0.25, 0.6]);
    life4Name(S, "Stopped eggs", [-4.2, ROWS[2] - 0.35, 0.6]);
    life4Name(S, "Gap", [0, ROWS[0] + 0.4, 0.6]);
    let fate = [], // for each egg, how many gates it passes (0 to 4)
      counts = [],
      clock = 0;
    const roll = () => {
      const gap = W / p.odds;
      halves.forEach(([l, r]) => {
        l.scale.x = r.scale.x = (W - gap) / 2;
        l.position.x = -gap / 2 - (W - gap) / 4;
        r.position.x = gap / 2 + (W - gap) / 4;
      });
      // an egg passes a gate if it falls in the gap; fate = how many gates it passes in a row
      fate = Array.from({ length: p.eggs }, (_, i) => {
        let k = 0;
        while (k < 4 && Math.abs(spots[i].x[k + 1]) < gap / 2) k++;
        return k;
      });
      counts = [0, 1, 2, 3, 4].map((g) => fate.filter((k) => k >= g).length);
    };
    const SPEED = 3,
      ys = [TOP, ...ROWS, BIN],
      legs = ys.slice(1).map((y, i) => (ys[i] - y) / SPEED); // the time to fall from one level to the next
    const place = () => {
      const v = { x: 0, y: 0, z: 0 };
      let m = 0,
        l = 0,
        g = 0;
      for (let i = 0; i < p.eggs; i++) {
        const s = spots[i],
          tau = S.calm ? 99 : clock - s.at,
          k = fate[i]; // the egg rests on gate k (0 to 3), or falls to the bottom when k is 4
        if (tau < 0) continue;
        let j = 0,
          t = tau;
        while (j < k && t > legs[j]) (t -= legs[j]), j++;
        const f = Math.min(1, t / legs[j]),
          xa = j === 0 ? s.x[0] : s.x[j],
          xb = s.x[j + 1];
        v.x = xa + (xb - xa) * f;
        v.y = ys[j] + (ys[j + 1] - ys[j]) * f + 0.1;
        v.z = s.z;
        if (j === k && f >= 1) (k === 4 ? grown : lost).put(k === 4 ? g++ : l++, v);
        else moving.put(m++, v);
      }
      moving.show(m);
      lost.show(l);
      grown.show(g);
    };
    const words = () => {
      const adults = counts[4],
        N = p.odds ** 4;
      S.say(
        `${p.eggs.toLocaleString("en-IN")} liver fluke eggs; each gate lets 1 in ${p.odds} pass. ` +
          (adults ? `${adults} grew up` : "None grew up") +
          `, and about ${N.toLocaleString("en-IN")} eggs are needed for 1 adult (simplified).`,
      );
      tally.set([`Eggs: ${counts[0]}`, ...ODDS_GATES.map((n, i) => `${i + 1} ${n}: ${counts[i + 1]}`)]);
      binName.userData.set(`Adults: ${adults}`);
    };
    const refresh = () => (roll(), words(), (clock = 0), place());
    S.slider("Odds: 1 in", [2, 20, 10, 1], "", (v) => ((p.odds = v), refresh()));
    S.slider("Eggs laid", [100, MAX, 1000, 100], "", (v) => ((p.eggs = v), refresh()));
    S.buttons([["Drop again", () => (clock = 0)]]);
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
    life4Lift(S);
  },
};

SIMS["jaws-fit-food"] = {
  title: "Teeth fit the food",
  run(S) {
    const { T, scene, camera } = S,
      cream = lifeMat(T, 0xf3ead2, 1, { roughness: 0.35 }),
      orange = lifeMat(T, 0xf0a030, 1, { roughness: 0.35 }),
      gum = lifeMat(T, 0xe98d93),
      bone = lifeMat(T, 0xa89878),
      grassMat = lifeMat(T, 0x5fae4a),
      meatMat = lifeMat(T, 0xb43a3a),
      nutMat = lifeMat(T, 0x8a5a2c),
      appleMat = lifeMat(T, 0xd8453a),
      // kinds of tooth, standing on y = 0 and pointing up (the lower jaw); the upper jaw is turned over
      shapes = {
        flat: () => lifeMesh(T, new T.BoxGeometry(0.22, 0.34, 0.5), cream, [0, 0.17, 0]),
        molar: () => {
          const g = new T.Group();
          g.add(lifeMesh(T, new T.BoxGeometry(0.5, 0.24, 0.9), cream, [0, 0.12, 0]));
          for (const z of [-0.25, 0.25]) g.add(lifeMesh(T, new T.BoxGeometry(0.42, 0.08, 0.12), cream, [0, 0.27, z]));
          return g;
        },
        bumpy: () => {
          const g = new T.Group();
          g.add(lifeMesh(T, new T.BoxGeometry(0.42, 0.2, 0.6), cream, [0, 0.1, 0]));
          for (const [x, z] of [
            [-0.1, -0.15],
            [0.1, -0.15],
            [-0.1, 0.15],
            [0.1, 0.15],
          ])
            g.add(lifeMesh(T, new T.SphereGeometry(0.08, 8, 6), cream, [x, 0.2, z]));
          return g;
        },
        fang: () => lifeMesh(T, new T.ConeGeometry(0.2, 1, 10), cream, [0, 0.5, 0]),
        canine: () => lifeMesh(T, new T.ConeGeometry(0.17, 0.55, 10), cream, [0, 0.27, 0]),
        blade: () => lifeMesh(T, new T.ConeGeometry(0.3, 0.55, 3), cream, [0, 0.27, 0], [1.1, 1, 0.4]),
        chisel: () => lifeMesh(T, new T.BoxGeometry(0.26, 1, 0.34), orange, [0, 0.5, 0]),
        pad: () => lifeMesh(T, new T.BoxGeometry(0.9, 0.2, 0.8), gum, [0, 0.1, 0]),
      },
      // each animal: the length of the face, the teeth [kind, x] in the upper and lower jaw, the food, how much the jaw slides, what to say
      animals = {
        cow: {
          name: "Cow",
          up: [
            ["pad", 2.1],
            ["molar", -0.2],
            ["molar", -0.8],
            ["molar", -1.4],
            ["molar", 0.4],
          ],
          low: [
            ["flat", 1.7],
            ["flat", 1.95],
            ["flat", 2.2],
            ["flat", 2.45],
            ["molar", -0.2],
            ["molar", -0.8],
            ["molar", -1.4],
            ["molar", 0.4],
          ],
          food: [grassMat, 2.1, "Grass"],
          slide: 0.5,
          tags: [
            ["Hard pad", 2.1, 1],
            ["Cutting teeth", 2.1, -1.2],
            ["Grinding teeth", -0.2, -1.2],
          ],
          say: "A cow tears grass between a hard pad and her bottom front teeth, then grinds it with flat back teeth. Her jaw slides side to side.",
        },
        tiger: {
          name: "Tiger",
          up: [
            ["flat", 1.9],
            ["flat", 1.7],
            ["fang", 1.35],
            ["blade", 0.2],
            ["blade", 0.6],
            ["canine", -0.3],
          ],
          low: [
            ["flat", 1.9],
            ["flat", 1.7],
            ["fang", 1.15],
            ["blade", 0.0],
            ["blade", 0.4],
            ["canine", -0.5],
          ],
          food: [meatMat, 0.3, "Meat"],
          slide: 0,
          tags: [
            ["Tearing teeth", 1.4, 1.5],
            ["Slicing teeth", 0.3, -1.2],
          ],
          say: "A tiger grips and tears with long pointed teeth; her back teeth slice like scissors. Her jaw goes only up and down.",
        },
        squirrel: {
          name: "Squirrel",
          up: [
            ["chisel", 1.5],
            ["molar", -0.5],
            ["molar", -1.0],
            ["molar", -1.5],
          ],
          low: [
            ["chisel", 1.4],
            ["molar", -0.5],
            ["molar", -1.0],
            ["molar", -1.5],
          ],
          food: [nutMat, 1.4, "Nut"],
          slide: 0.2,
          tags: [
            ["Gnawing teeth", 1.5, 1.6],
            ["Grinding teeth", -0.2, -1.2],
          ],
          say: "A squirrel gnaws with chisel-like front teeth. They never stop growing, so gnawing does not wear them away.",
        },
        person: {
          name: "Person",
          up: [
            ["flat", 1.7],
            ["flat", 1.45],
            ["canine", 1.15],
            ["bumpy", 0.7],
            ["bumpy", 0.2],
            ["bumpy", -0.4],
            ["bumpy", -1],
            ["bumpy", -1.6],
          ],
          low: [
            ["flat", 1.7],
            ["flat", 1.45],
            ["canine", 1.15],
            ["bumpy", 0.7],
            ["bumpy", 0.2],
            ["bumpy", -0.4],
            ["bumpy", -1],
            ["bumpy", -1.6],
          ],
          food: [appleMat, 1.55, "Apple"],
          slide: 0.3,
          tags: [
            ["Cutting teeth", 1.6, 1.3],
            ["Tearing tooth", 2.2, -1.2],
            ["Grinding teeth", -0.3, -1.2],
          ],
          say: "People have all four kinds: flat front teeth cut, pointed ones tear, bumpy back teeth crush and grind.",
        },
      },
      scene3 = new T.Group(),
      upper = new T.Group(),
      lower = new T.Group(),
      toothGroups = { upper: new T.Group(), lower: new T.Group() },
      food = new T.Mesh(new T.SphereGeometry(0.28, 12, 10), grassMat),
      tags = [0, 1, 2].map(() => S.label("", [0, 0, 0.9], 0.7)),
      foodName = S.label("", [0, 0, 0.9], 0.7),
      HINGE = [-2.4, 0];
    S.ambient.intensity = 1.3;
    camera.position.set(0.3, 0.7, 8.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    life4Name(S, "Upper jaw", [-2.8, 1.1, 0.9]);
    life4Name(S, "Lower jaw", [-2.8, -1.2, 0.9]);
    scene.add(scene3);
    scene3.add(upper, lower, food);
    upper.add(toothGroups.upper);
    lower.add(toothGroups.lower);
    const jawBone = [
      lifeMesh(T, new T.BoxGeometry(1, 0.7, 1.1), bone, [0, 0.35, 0]),
      lifeMesh(T, new T.BoxGeometry(1, 0.6, 1.0), bone, [0, -0.3, 0]),
    ];
    upper.add(jawBone[0]);
    lower.add(jawBone[1]);
    // pivot the jaws on the hinge at the back
    upper.position.set(...HINGE, 0);
    lower.position.set(...HINGE, 0);
    let who = "cow",
      phase = 0.3,
      handled = false;
    const build = () => {
      const a = animals[who];
      for (const [k, jaw] of [
        ["upper", toothGroups.upper],
        ["lower", toothGroups.lower],
      ]) {
        jaw.clear();
        for (const [kind, x] of a[k === "upper" ? "up" : "low"]) {
          const t = shapes[kind]();
          t.scale.setScalar(1.5);
          // the upper jaw's teeth hang down: turn them over
          if (k === "upper") (t.rotation.z = Math.PI), t.position.set(x - HINGE[0], 0, 0);
          else t.position.set(x - HINGE[0], 0, 0);
          jaw.add(t);
        }
      }
      const w = Math.max(...[...a.up, ...a.low].map((t) => t[1])) - HINGE[0] + 0.7;
      jawBone[0].scale.x = jawBone[1].scale.x = w;
      jawBone[0].position.x = jawBone[1].position.x = w / 2 - 0.4;
      toothGroups.upper.position.y = 0;
      food.material = a.food[0];
      food.position.set(a.food[1], 0, 0);
      foodName.userData.set(a.food[2]);
      foodName.position.set(a.food[1], -1.95, 0.9);
      if (who === "cow") food.scale.set(0.5, 1.2, 0.5);
      tags.forEach((t, i) => {
        t.visible = !!a.tags[i];
        if (a.tags[i]) {
          t.userData.set(a.tags[i][0]);
          t.position.set(a.tags[i][1], a.tags[i][2], 0.9);
        }
      });
      draw();
    };
    const draw = () => {
      const a = animals[who],
        // one chew: close (0 to 0.45), stay shut and slide (0.45 to 0.75), open again
        open = phase < 0.45 ? 1 - phase / 0.45 : phase < 0.75 ? 0 : (phase - 0.75) / 0.25,
        slide = phase > 0.45 && phase < 0.75 ? Math.sin(((phase - 0.45) / 0.3) * Math.PI * 2) * a.slide : 0;
      lower.rotation.z = -open * 0.45;
      lower.position.z = slide * 0.5;
      const cut = 1 - open;
      food.scale.y = (who === "cow" ? 1.2 : 1) * (1 - 0.6 * cut);
      food.position.y = -0.05 - open * 0.2;
      S.say(a.say);
    };
    S.slider("Chew", [0, 1, 0.3, 0.01], "", (v) => ((phase = v), (handled = true), draw()));
    S.buttons(Object.entries(animals).map(([id, a]) => [a.name, () => ((who = id), build())]));
    build();
    S.frame((dt) => {
      if (S.calm || handled) return;
      phase = (phase + dt * 0.5) % 1;
      draw();
    });
    life4Lift(S);
  },
};

// the acid in the mouth after sweet food: it drops fast, then climbs back. The pH is how sour: lower is more acid.
const sugarDrop = (hoursAfter) =>
  hoursAfter < 0 ? 0 : hoursAfter < 0.1 ? hoursAfter / 0.1 : Math.exp(-(hoursAfter - 0.1) / 0.8);
const sugarPh = (sweets, h) => 6.8 - 2 * Math.max(0, ...sweets.map((s) => sugarDrop(h - s)));

SIMS["sugar-acid-day"] = {
  title: "A day of sweets and acid",
  run(S) {
    const { T, scene, camera } = S,
      SCALE = 0.9,
      CW = 7.1, // the chart is this wide and half as high as a third of it
      CH = 2.4,
      CY = 1.65, // the middle of the chart
      TY = -2, // the tooth stands on this height
      enamel = lifeMat(T, 0xf6f3ea, 1, { roughness: 0.25, side: T.DoubleSide }),
      crown = new T.Mesh(
        new T.LatheGeometry(TOOTH.crown.map(([x, y]) => new T.Vector2(x, y)).concat([new T.Vector2(0.6, -0.4)]), 32),
        enamel,
      ),
      gum = lifeMesh(T, new T.CylinderGeometry(1.2, 1.35, 0.5, 28), lifeMat(T, 0xe98d93), [0, -0.2, 0]),
      spot = lifeMesh(
        T,
        new T.CircleGeometry(0.4, 24),
        lifeMat(T, 0xffffff, 0.9, { roughness: 1, emissive: 0x444444 }),
        [0, 1.2, 0.8],
      ),
      pit = lifeMesh(T, new T.SphereGeometry(0.3, 16, 12), lifeMat(T, 0x4a3a2a), [0, 1.2, 0.78], [1, 1, 0.4]),
      bugs = new T.InstancedMesh(new T.SphereGeometry(0.045, 8, 6), lifeMat(T, 0xffffff), 90),
      tooth = new T.Group(),
      rnd = simRandom(21),
      chart = document.createElement("canvas"),
      g = chart.getContext("2d"),
      tex = new T.CanvasTexture(chart),
      panel = lifeMesh(T, new T.PlaneGeometry(CW, CH), new T.MeshBasicMaterial({ map: tex, transparent: true }), [
        0,
        CY,
        0,
      ]),
      nowName = life4Name(S, "Now", [0, CY + 0.7, 0.6]),
      bugName = life4Name(S, "Bacteria: calm", [-2, TY + 0.7, 0.9]),
      spotName = life4Name(S, "Chalky spot", [2, TY + 1, 0.9]),
      m4 = new T.Matrix4();
    chart.width = 512;
    chart.height = 173;
    S.ambient.intensity = 1.35;
    camera.position.set(0, 1.5, 11.5);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Name(S, "Yellow dot: sweet", [-2.2, 0.2, 0.6]);
    life4Name(S, "Line dips: acid", [2.2, 0.2, 0.6]);
    life4Name(S, "Enamel", [-2, TY + 1.4, 0.9]);
    life4Name(S, "Gum", [2.3, TY - 0.2, 0.9]);
    life4Name(S, "Acid zone", [-2.1, CY - 0.55, 0.6]);
    tooth.add(crown, gum, spot, pit, bugs);
    tooth.scale.setScalar(SCALE);
    tooth.position.set(0, TY, 0);
    scene.add(tooth, panel);
    const bugPlace = [];
    for (let i = 0; i < 90; i++) {
      const a = rnd() * Math.PI * 2,
        k = Math.floor(rnd() * (TOOTH.crown.length - 2)) + 1,
        [r, y] = TOOTH.crown[k],
        p = new T.Vector3(Math.sin(a) * (r + 0.03), y, Math.cos(a) * (r + 0.03));
      bugPlace.push(p);
      m4.makeTranslation(p.x, p.y, p.z);
      bugs.setMatrixAt(i, m4);
    }
    let sweets = [8, 11, 14, 17],
      hour = 21,
      fluoride = false,
      acid = null;
    // follow the day from 6 o'clock: how much mineral is left in the enamel
    const mineralAt = (h) => {
      let m = 100;
      for (let t = 6; t < h; t += 1 / 12) {
        const ph = sugarPh(sweets, t);
        m -= 22 * Math.max(0, 5.5 - ph) * (fluoride ? 0.4 : 1) * (1 / 12);
        m += 1.2 * Math.max(0, ph - 6.2) * (fluoride ? 1.6 : 1) * (1 / 12);
        m = Math.min(100, m);
      }
      return m;
    };
    const clock = (h) => `${Math.floor(h)}:${String(Math.round((h % 1) * 60)).padStart(2, "0")}`;
    const draw = () => {
      const ph = sugarPh(sweets, hour),
        m = mineralAt(hour),
        sour = ph < 5.5;
      // the chart
      g.clearRect(0, 0, 512, 173);
      g.fillStyle = "rgba(8,14,32,.8)";
      g.beginPath();
      g.roundRect(0, 0, 512, 173, 14);
      g.fill();
      const X = (h) => 40 + ((h - 6) / 16) * 455,
        Y = (p) => 150 - ((p - 4.4) / 2.6) * 125;
      g.fillStyle = "rgba(255,110,90,.28)";
      g.fillRect(40, Y(5.5), 455, 150 - Y(5.5));
      g.fillStyle = "#cfd8f0";
      g.font = "600 17px sans-serif";
      for (const h of [6, 10, 14, 18, 22]) g.fillText(h, X(h) - 8, 168);
      g.strokeStyle = "#7ee0a0";
      g.lineWidth = 3;
      g.beginPath();
      for (let h = 6; h <= 22.01; h += 0.1) g[h === 6 ? "moveTo" : "lineTo"](X(h), Y(sugarPh(sweets, h)));
      g.stroke();
      g.fillStyle = "#ffd36a";
      for (const s of sweets) {
        g.beginPath();
        g.arc(X(s), 18, 8, 0, 7);
        g.fill();
      }
      g.strokeStyle = "#fff";
      g.lineWidth = 2;
      g.beginPath();
      g.moveTo(X(hour), 8);
      g.lineTo(X(hour), 150);
      g.stroke();
      tex.needsUpdate = true;
      // the tooth: a chalky spot, then a hole
      const loss = (100 - m) / 100;
      spot.visible = loss > 0.015;
      spot.scale.setScalar(Math.min(1.8, 0.3 + loss * 9));
      pit.visible = loss > 0.12;
      spotName.visible = spot.visible;
      spotName.userData.set(pit.visible ? "Hole" : "Chalky spot");
      nowName.position.x = (X(hour) / 512 - 0.5) * CW + 0.45;
      bugName.userData.set(sour ? "Bacteria: busy" : "Bacteria: calm");
      pit.scale.set(Math.min(1.4, loss * 5), Math.min(1.4, loss * 5), 0.4);
      if (acid !== sour) {
        acid = sour;
        for (let i = 0; i < 90; i++) bugs.setColorAt(i, new T.Color(sour ? 0xff8a3c : 0x6fbf5a));
        bugs.instanceColor.needsUpdate = true;
      }
      S.say(
        `${clock(hour)}, ${sweets.length} sweet${sweets.length === 1 ? "" : "s"}: ` +
          (sour ? "acid dissolves a little enamel." : "a calm mouth; saliva puts mineral back.") +
          ` Enamel ${Math.round(m)}%, mouth acid pH ${ph.toFixed(1)}. A model: real days are messier.`,
      );
    };
    S.slider("Time of day", [6, 22, 21, 0.25], " h", (v) => ((hour = v), draw()));
    S.buttons([
      ["Sweet now", () => (sweets.push(hour), draw())],
      ["4 at once", () => ((sweets = [15, 15.05, 15.1, 15.15]), draw())],
      ["4 spread out", () => ((sweets = [8, 11, 14, 17]), draw())],
      ["No sweets", () => ((sweets = []), draw())],
    ]);
    S.toggle("Fluoride paste", false, (on) => ((fluoride = on), draw()));
    S.frame((dt, t) => {
      if (!S.calm && acid) bugs.rotation.y = Math.sin(t * 8) * 0.01;
    });
    life4Lift(S);
  },
};
