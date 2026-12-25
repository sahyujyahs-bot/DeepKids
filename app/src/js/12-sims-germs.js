/* 3D scenes about viruses and about cyclones (list: app/content/3d_sims/MASTER.md, batches 7 and 10). Engine and the way a scene is written: 12-sim-engine.js
   Viruses are never "it" in the words on screen: "they", "who", or their name. */
// the 12 corners of an icosahedron (a virus coat has its spikes there), and n evenly spread points on a ball
const GERM_DIRS = (() => {
  const phi = (1 + Math.sqrt(5)) / 2,
    list = [];
  for (const a of [1, -1]) for (const b of [1, -1]) list.push([0, a, b * phi], [a, b * phi, 0], [b * phi, 0, a]);
  return list.map((v) => v.map((c) => c / Math.hypot(...v)));
})();
// the three corners of a face in the order that makes it face outwards
const germOutward = (a, b, c) => {
  const [u, w] = [b.map((x, i) => x - a[i]), c.map((x, i) => x - a[i])],
    n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]],
    out = n[0] * (a[0] + b[0] + c[0]) + n[1] * (a[1] + b[1] + c[1]) + n[2] * (a[2] + b[2] + c[2]);
  return out > 0 ? [...a, ...b, ...c] : [...a, ...c, ...b];
};
// a ball of 20 flat triangles (the library has no icosahedron): every triple of corners that are neighbours is a face
const germIco = (T, r) => {
  const near = (a, b) => Math.hypot(...a.map((c, i) => c - b[i])) < 1.2 * (4 / Math.sqrt(10 + 2 * Math.sqrt(5))),
    v = [];
  for (let a = 0; a < 12; a++)
    for (let b = a + 1; b < 12; b++)
      for (let c = b + 1; c < 12; c++)
        if (near(GERM_DIRS[a], GERM_DIRS[b]) && near(GERM_DIRS[b], GERM_DIRS[c]) && near(GERM_DIRS[a], GERM_DIRS[c]))
          v.push(...germOutward(GERM_DIRS[a], GERM_DIRS[b], GERM_DIRS[c]));
  const geo = new T.BufferGeometry().setAttribute(
    "position",
    new T.Float32BufferAttribute(
      v.map((c) => c * r),
      3,
    ),
  );
  geo.computeVertexNormals();
  return geo;
};
const germBallPoints = (n) =>
  Array.from({ length: n }, (_, i) => {
    const y = 1 - ((i + 0.5) * 2) / n,
      r = Math.sqrt(1 - y * y),
      a = i * 2.39996;
    return [Math.cos(a) * r, y, Math.sin(a) * r];
  });
// spikes of four shapes (0 cone, 1 ball on a stick, 2 flat top, 3 long and thin) standing on a ball of radius r
const germSpikes = (T, kind, r, mat, dirs = GERM_DIRS) => {
  const stick = (h) => new T.CylinderGeometry(0.04 * r, 0.04 * r, h * r, 6),
    shapes = [
      [[new T.ConeGeometry(0.16 * r, 0.5 * r, 8), 0.25]],
      [
        [stick(0.35), 0.175],
        [new T.SphereGeometry(0.15 * r, 10, 8), 0.45],
      ],
      [
        [stick(0.35), 0.175],
        [new T.CylinderGeometry(0.2 * r, 0.2 * r, 0.07 * r, 10), 0.4],
      ],
      [[new T.ConeGeometry(0.07 * r, 0.85 * r, 8), 0.42]],
    ][kind],
    g = new T.Group(),
    up = new T.Vector3(0, 1, 0);
  for (const d of dirs) {
    const s = new T.Group();
    for (const [geo, y] of shapes) s.add(lifeMesh(T, geo, mat, [0, y * r, 0]));
    s.quaternion.setFromUnitVectors(up, new T.Vector3(...d));
    s.position.set(d[0] * r, d[1] * r, d[2] * r);
    g.add(s);
  }
  return g;
};
// a whole virus ball: a coat of 20 flat triangles, 12 spikes and a coil of instructions inside
const germVirion = (T, r, kind, coatColor = 0x4fa3d9) => {
  const g = new T.Group(),
    coat = lifeMat(T, coatColor, 0.55, { flatShading: true }),
    spike = lifeMat(T, 0xe05a7a);
  g.add(lifeMesh(T, germIco(T, r), coat, [0, 0, 0]), germSpikes(T, kind, r, spike), lifeDna(T, r * 0.45));
  return { g, coat, spike };
};

// ---- 1. A virus up close: turn it, see inside, tap the parts
SIMS["virus-up-close"] = {
  title: "A virus up close",
  run(S) {
    const { T, scene, camera, orbit } = S,
      coatM = lifeMat(T, 0x4fa3d9, 1, { flatShading: true }),
      wrapM = lifeMat(T, 0xf0b050, 0.45),
      spikeM = lifeMat(T, 0xe05a7a),
      dnaM = lifeMat(T, 0xfff3b0, 1, { emissive: 0x887733 }),
      tailM = lifeMat(T, 0x8a7fd4);
    camera.position.set(0, -0.6, 8.6);
    orbit.target.set(0, -1.2, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 11;
    orbit.autoRotate = !S.calm;
    orbit.autoRotateSpeed = 1.2;
    S.gl.domElement.addEventListener("pointerdown", () => (orbit.autoRotate = false));
    S.sun.position.set(3, 5, 6);
    // flu: instructions in eight pieces, a ball of protein, a fat wrapping and spikes
    const fluRna = new T.Group();
    germBallPoints(8).forEach((d) => {
      const c = lifeDna(T, 0.2);
      c.material = dnaM;
      c.position.set(d[0] * 0.6, d[1] * 0.6, d[2] * 0.6);
      fluRna.add(c);
    });
    const fluCoat = lifeMesh(T, new T.SphereGeometry(1.2, 32, 20), coatM, [0, 0, 0]),
      fluWrap = lifeMesh(T, new T.SphereGeometry(1.5, 32, 20), wrapM, [0, 0, 0]),
      fluSpikes = germSpikes(T, 0, 1.5, spikeM, germBallPoints(34)),
      // a cold virus: a bare ball of 20 flat triangles
      coldCoat = lifeMesh(T, germIco(T, 1.3), coatM, [0, 0, 0]),
      coldRna = lifeDna(T, 0.65),
      // a phage: a head, a tail and legs
      head = lifeMesh(T, germIco(T, 0.85), coatM, [0, 1.0, 0], [1, 1.25, 1]),
      headDna = lifeDna(T, 0.45),
      tail = lifeMesh(T, new T.CylinderGeometry(0.13, 0.13, 1.7, 12), tailM, [0, -0.45, 0]),
      legs = new T.Group();
    fluRna.children.forEach((c) => (c.material = dnaM));
    coldRna.material = dnaM;
    headDna.material = dnaM;
    headDna.position.set(0, 1.0, 0);
    for (let i = 0; i < 6; i++) {
      const a = (i / 6) * Math.PI * 2,
        leg = lifeMesh(T, new T.CylinderGeometry(0.04, 0.04, 1.1, 6), tailM, [
          Math.cos(a) * 0.5,
          -1.45,
          Math.sin(a) * 0.5,
        ]);
      leg.rotation.set(Math.sin(a) * 0.9, 0, -Math.cos(a) * 0.9);
      legs.add(leg);
    }
    scene.add(fluCoat, fluWrap, fluSpikes, fluRna, coldCoat, coldRna, head, headDna, tail, legs);
    const idleText = {
      flu: "A flu virus. Turn it, tap a part. Real viruses come in many shapes. Drawn huge: about 20 fit along one bacterium.",
      cold: "A cold virus: a bare ball of protein made of 20 flat triangles. Drawn huge: about 30 nanometres across.",
      phage: "A phage is a virus who infects bacteria, not people. Tap a part. Drawn huge.",
    };
    let type = "flu";
    const parts = [
      {
        id: "fspikes",
        name: "Spikes",
        job: "Proteins that stick out. They fit locks on the cells of the nose and throat.",
        objs: [fluSpikes],
        at: [1.7, 1.9, 0],
        rank: 0,
      },
      {
        id: "fwrap",
        name: "Fat wrapping",
        job: "Some viruses wear a wrapping of fat. Soap pulls fat apart, which is one reason soap helps.",
        objs: [fluWrap],
        at: [-1.9, 1.5, 0],
        rank: 2,
      },
      {
        id: "fcoat",
        name: "Protein coat",
        job: "A coat of protein that guards the instructions inside.",
        objs: [fluCoat],
        at: [-1.9, -0.5, 0],
        rank: 1,
      },
      {
        id: "frna",
        name: "Instructions (RNA)",
        tag: "RNA instructions",
        job: "Instructions that tell a cell how to build more virus parts. Flu keeps its RNA in eight pieces. A virus has almost nothing else.",
        objs: [fluRna],
        at: [0, -1.9, 0],
        rank: 9,
      },
      {
        id: "ccoat",
        name: "Protein coat",
        job: "A ball of 20 flat triangles of protein. A cold virus has no fat wrapping.",
        objs: [coldCoat],
        at: [-1.8, 1.5, 0],
        rank: 1,
      },
      {
        id: "crna",
        name: "Instructions (RNA)",
        tag: "RNA instructions",
        job: "A single strand of RNA with instructions for building more cold virus.",
        objs: [coldRna],
        at: [0, -2.0, 0],
        rank: 9,
      },
      {
        id: "phead",
        name: "Head (coat)",
        job: "A coat of protein with 20 flat faces, stretched into a head.",
        objs: [head],
        at: [-1.6, 1.9, 0],
        rank: 1,
      },
      {
        id: "pdna",
        name: "Instructions (DNA)",
        tag: "DNA instructions",
        job: "A phage keeps their instructions in DNA, inside the head.",
        objs: [headDna],
        at: [1.7, 1.3, 0],
        rank: 9,
      },
      {
        id: "ptail",
        name: "Tail",
        job: "The tail pushes the instructions into a bacterium after the phage lands on one.",
        objs: [tail],
        at: [1.4, -0.3, 0],
        rank: 0,
      },
      {
        id: "plegs",
        name: "Legs",
        job: "The legs hold on to the bacterium's skin.",
        objs: [legs],
        at: [-1.4, -1.9, 0],
        rank: 0,
      },
    ];
    const ids = {
      flu: ["fspikes", "fwrap", "fcoat", "frna"],
      cold: ["ccoat", "crna"],
      phage: ["phead", "pdna", "ptail", "plegs"],
    };
    let lv = null,
      inside = 0.4;
    S.buttons(
      [
        ["Flu virus", "flu"],
        ["Cold virus", "cold"],
        ["Phage", "phage"],
      ].map(([label, key]) => [
        label,
        () => {
          type = key;
          lv.only(ids[key]);
          lv.refresh();
        },
      ]),
    );
    lv = labelledViewer(S, parts, () => idleText[type]);
    S.slider("See inside", [0, 1, inside, 0.05], "", (v) => {
      inside = v;
      if (!lv) return;
      lv.solid(coatM, 1 - 0.88 * v);
      lv.solid(wrapM, 0.45 * (1 - v) + 0.05);
      for (const p of parts) if (/rna|dna/.test(p.id)) p.rank = v > 0.5 ? 0 : 9;
    });
    lv.only(ids.flu);
  },
};

// ---- 2. The takeover: how a virus gets into a cell and is copied (and why a cell that does not fit stays safe)
SIMS["virus-takeover"] = {
  title: "How a virus is copied inside a cell",
  run(S) {
    const { T, scene, camera, orbit } = S,
      S0 = [3.2, 0.45, 0], // where the virus sticks to the cell's skin
      path = [[4.8, 1.8, 0], S0, [1.9, 0.3, 0], [1.1, 0.2, 0]],
      newIn = [
        [0.3, 0.9, 0.2],
        [0.9, -0.7, 0.5],
        [-0.3, -0.3, 0.6],
        [1.0, 0.9, -0.5],
      ],
      newOut = [
        [3.5, 1.1, 0.3],
        [4.0, -0.2, -0.2],
        [4.4, 0.8, 0.4],
        [3.7, -1.2, 0.3],
      ],
      skinM = lifeMat(T, 0x9ad7a0, 0.28, { side: T.DoubleSide, depthWrite: false }),
      dimM = lifeMat(T, 0xc9a96b),
      glowM = lifeMat(T, 0xffe066, 1, { emissive: 0xffc933 }),
      rnaM = lifeMat(T, 0xfff3b0, 1, { emissive: 0x887733 }),
      keyM = lifeMat(T, 0xb7791f),
      rand = (() => {
        let a = 7;
        return () => ((a = (a * 16807) % 2147483647) - 1) / 2147483646;
      })();
    let fit = true,
      target = 0,
      p = 0;
    camera.position.set(1.4, 0.3, 9.2);
    orbit.target.set(1.2, -1.3, 0);
    orbit.minDistance = 6;
    orbit.maxDistance = 13;
    S.sun.position.set(3, 6, 8);
    scene.add(new T.Mesh(new T.SphereGeometry(2.6, 40, 24), skinM));
    // the cell's own tools (ribosomes): little beads, the nearest ones light up as they read
    const ribo = Array.from({ length: 26 }, () => {
      const d = [rand() - 0.5, rand() - 0.5, rand() - 0.5],
        k = (Math.cbrt(rand()) * 2.2) / Math.hypot(...d),
        m = lifeMesh(T, new T.SphereGeometry(0.1, 10, 8), dimM, [d[0] * k, d[1] * k, d[2] * k]);
      scene.add(m);
      return m;
    });
    // receptors (the locks) on the skin where the virus lands: rings with a socket when they fit, flat pegs when not
    const out = new T.Vector3(...S0).normalize(),
      recs = [
        [0, 0],
        [0.35, 0.3],
        [-0.35, 0.3],
        [0.3, -0.3],
        [-0.4, -0.3],
      ].map(([oy, oz]) => {
        const dir = out
            .clone()
            .add(new T.Vector3(0, oy * 0.45, oz * 0.45))
            .normalize(),
          g = new T.Group(),
          ring = lifeMesh(T, new T.TorusGeometry(0.17, 0.05, 8, 14), keyM, [0, 0, 0]),
          socket = lifeMesh(T, new T.ConeGeometry(0.13, 0.22, 10, 1, true), keyM, [0, -0.05, 0]),
          peg = lifeMesh(T, new T.BoxGeometry(0.3, 0.16, 0.3), keyM, [0, 0.05, 0]);
        ring.rotation.x = Math.PI / 2;
        socket.rotation.x = Math.PI;
        socket.material = keyM.clone();
        socket.material.side = T.DoubleSide;
        g.add(ring, socket, peg);
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), dir);
        g.position.copy(dir).multiplyScalar(2.6);
        g.scale.setScalar(1.6);
        scene.add(g);
        return { ring, socket, peg };
      });
    // the virus who arrives: coat, spikes and instructions; later the coat fades and the instructions are let out
    const v = germVirion(T, 0.6, 0),
      strand = lifeDna(T, 0.5),
      parts = Array.from({ length: 5 }, (_, i) => {
        const c = lifeDna(T, 0.32),
          b = lifeMesh(T, germIco(T, 0.26), v.coat, [0, 0, 0]);
        c.material = rnaM;
        c.position.set(-1.4 + i * 0.5, -1.2 + (i % 2) * 0.5, (i % 2) * 0.6 - 0.3);
        b.position.set(-1.3 + i * 0.5, 1.0 - (i % 2) * 0.5, (i % 2) * -0.6 + 0.3);
        scene.add(c, b);
        return { c, b };
      }),
      babies = newIn.map(() => {
        const b = germVirion(T, 0.42, 0);
        scene.add(b.g);
        return b.g;
      });
    strand.material = rnaM;
    v.coat.transparent = true;
    v.spike.transparent = true;
    scene.add(v.g, strand);
    S.label("Cell", [-1.5, 2.1, 0], 0.5);
    S.label("Cell's skin", [0.4, 2.75, 0], 0.5);
    const labRna = S.label("Instructions", [1.1, 1.0, 0], 0.45),
      labParts = S.label("New parts", [-0.2, 1.7, 0], 0.45);
    const labRec = S.label("Receptors", [3.0, -1.2, 0], 0.5),
      labVir = S.label("Virus", [4.7, 2.3, 0], 0.5),
      labRibo = S.label("Cell's tools", [-0.6, -1.5, 0], 0.45);
    const lerpPath = (a, b, k) => a.map((x, i) => simMix(x, b[i], k));
    const apply = (t) => {
      const wob = S.calm ? 0 : Math.sin(t * 1.7) * 0.05;
      // where the virus is
      let at;
      if (fit) {
        at =
          p < 1
            ? lerpPath(path[0], path[1], p)
            : p < 2
              ? lerpPath(path[1], path[2], p - 1)
              : lerpPath(path[2], path[3], Math.min(1, p - 2));
      } else {
        at = p < 1 ? lerpPath(path[0], path[1], p) : lerpPath(path[1], [4.6, 2.3, 0], simSpan(p, 1, 2));
      }
      v.g.position.set(at[0], at[1] + wob, at[2]);
      v.g.rotation.y = p * 1.3;
      const open = fit ? simSpan(p, 2.5, 3.3) : 0;
      v.coat.opacity = 0.55 * (1 - open);
      v.spike.opacity = 1 - open;
      v.g.visible = open < 1;
      strand.visible = fit && p >= 2.5;
      strand.position.set(path[3][0], path[3][1], path[3][2]);
      strand.scale.setScalar(1 + 0.6 * simSpan(p, 2.8, 3.6));
      v.g.children[2].visible = open < 0.5;
      // the cell's tools read the strand; new parts are built and then click together
      ribo.forEach((m, i) => {
        m.material = fit && p >= 3.6 && p < 6 && i % 2 === 0 ? glowM : dimM;
      });
      const build = simSpan(p, 3.7, 4.5) * (1 - simSpan(p, 4.8, 5.3)),
        made = simSpan(p, 4.8, 5.3),
        leave = simSpan(p, 5.4, 6);
      for (const { c, b } of parts) {
        c.visible = b.visible = fit && build > 0;
        c.scale.setScalar(Math.max(0.01, build));
        b.scale.setScalar(Math.max(0.01, build));
      }
      babies.forEach((g, i) => {
        g.visible = fit && made > 0;
        g.scale.setScalar(Math.max(0.01, made));
        const a = lerpPath(newIn[i], newOut[i], leave);
        g.position.set(a[0], a[1], a[2]);
      });
      // the receptors: sockets fit the key; flat pegs do not
      for (const r of recs) {
        r.ring.visible = true;
        r.socket.visible = fit;
        r.peg.visible = !fit;
      }
      // names
      labVir.visible = p < 2.5 || !fit;
      labVir.position.set(at[0], at[1] + 0.75, at[2]);
      labRec.visible = p < 2;
      labRibo.visible = fit && p >= 3.6;
      labRna.visible = strand.visible && p < 3.7;
      labParts.visible = fit && build > 0.3;
      labVir.userData.set("Virus");
      if (fit && p >= 5.3) {
        labVir.visible = true;
        labVir.userData.set("New viruses");
        labVir.position.set(simMix(1.4, 3.9, leave), 1.9, 0);
      }
    };
    const words = () => {
      const s = Math.round(target);
      if (!fit && s >= 1)
        return "The spikes do not fit these receptors. The virus drifts away and nothing is copied. Many viruses fit only some cells.";
      return [
        "A virus drifts near a cell. It cannot copy itself: it needs a cell's tools. Not to scale: the cell is really about 200 times wider.",
        "Stick: the spikes (keys) fit the receptors (locks) on the cell's skin.",
        "Enter: the cell takes the virus in.",
        "Uncoat: the coat opens and the instructions come out.",
        "Read: the cell's own tools read the instructions and build new coat parts and copies of them.",
        "Assemble: the new parts click together into new viruses, with no builder guiding them.",
        "Leave: new viruses push out or burst the cell. One cell makes hundreds; here, 4.",
      ][s];
    };
    S.slider("Step", [0, 6, 0, 1], "", (x) => {
      target = x;
      if (S.calm) p = x;
      S.say(words());
      apply(0);
    });
    S.toggle("Cell has matching locks", true, (on) => {
      fit = on;
      S.say(words());
      apply(0);
    });
    S.frame((dt, t) => {
      if (!S.calm) p += (target - p) * Math.min(1, dt * 3);
      apply(t);
    });
  },
};

// ---- 3. Copying slips: why viruses change from one round of copies to the next
// each row is one round; a number is the spike shape (0 is the one the body's defences already know); -1 is a copy that failed
const GERM_ROUNDS = [[0], [0, 1], [0, 0, 1, 2], [0, -1, 0, 0, 1, 1, 2, 3]];
SIMS["virus-change"] = {
  title: "Why viruses change",
  run(S) {
    const { T, scene, camera, orbit } = S,
      W = 8.6,
      spot = (g, i) => [((i + 0.5) / GERM_ROUNDS[g].length - 0.5) * W, 2.0 - g * 1.4, 0],
      rows = GERM_ROUNDS.map((row, g) => ({
        nodes: row.map((kind, i) => {
          const at = spot(g, i),
            grp = new T.Group(),
            ball = lifeMesh(
              T,
              germIco(T, 0.38),
              lifeMat(T, kind < 0 ? 0x888888 : 0x4fa3d9, kind < 0 ? 0.25 : 1, { flatShading: true }),
              [0, 0, 0],
            );
          grp.add(ball);
          if (kind >= 0) {
            grp.add(germSpikes(T, kind, 0.38, lifeMat(T, [0xe05a7a, 0xf0b050, 0x7a5cd6, 0x2fa8a0][kind])));
            const ring = lifeMesh(
              T,
              new T.TorusGeometry(0.62, 0.04, 8, 28),
              new T.MeshBasicMaterial({ color: 0x2fbf71 }),
              [0, 0, 0],
            );
            ring.visible = kind === 0;
            ring.userData.known = true;
            grp.add(ring);
          }
          grp.position.set(...at);
          scene.add(grp);
          return grp;
        }),
        lines:
          row.length > 1
            ? new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x8aa0d0 }))
            : null,
      }));
    camera.position.set(0, -1.6, 11.5);
    orbit.target.set(0, -1.8, 0);
    orbit.minDistance = 8;
    orbit.maxDistance = 16;
    orbit.minAzimuthAngle = -0.7;
    orbit.maxAzimuthAngle = 0.7;
    S.sun.position.set(2, 4, 8);
    rows.forEach((row, g) => {
      if (!row.lines) return;
      const pts = [];
      row.nodes.forEach((n, i) => {
        const a = spot(g - 1, i >> 1),
          b = spot(g, i);
        pts.push(a[0], a[1] - 0.4, 0, b[0], b[1] + 0.4, 0);
      });
      row.lines.geometry.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
      scene.add(row.lines);
    });
    S.label("First virus", [0, 2.75, 0], 0.75);
    const ringName = S.label("green ring: body knows it", [3.0, 2.0, 0], 0.8),
      copyName = S.label("copy", [0, 1.1, 0], 0.55),
      failName = S.label("faded: failed copy", [-2.3, -2.9, 0], 0.7),
      newName = S.label("new spike shape", [3.3, 0.6, 0], 0.7);
    let round = 2,
      known = true;
    const words = [
      "One virus with a cone-shaped spike. The body's defences know this shape: green rings mark viruses they know.",
      "Inside a cell, each virus is copied, with small slips. One copy now has a ball on its spike.",
      "More copies, more slips. The defences know the cone, so they are slower to notice new shapes.",
      "Faded copies failed from a slip. Those the defences know less well can spread. Nothing is planned; this is why flu vaccines are renewed each year.",
    ];
    const show = () => {
      rows.forEach((row, g) => {
        const on = g <= round;
        row.nodes.forEach((n) => {
          n.visible = on;
          n.children.forEach(
            (c) => c.userData.known && (c.visible = known && GERM_ROUNDS[g][row.nodes.indexOf(n)] === 0),
          );
        });
        if (row.lines) row.lines.visible = on;
      });
      ringName.visible = known;
      copyName.visible = round > 0;
      failName.visible = round === 3;
      newName.visible = round > 0;
      S.say(words[round]);
    };
    S.slider("Rounds of copying", [0, 3, 2, 1], "", (v) => {
      round = v;
      show();
    });
    S.toggle("Show who the body knows", true, (on) => {
      known = on;
      show();
    });
    S.frame((dt, t) => {
      if (S.calm) return;
      rows.forEach((row) => row.nodes.forEach((n, i) => (n.rotation.y = Math.sin(t * 0.8 + i) * 0.5)));
    });
  },
};

// ---- 4. A cyclone from above, on a simplified map of the Bay of Bengal and India's east coast
// (x runs east, z runs south; the coast, the pins and the track are drawn simply and are not exact)
const CYCLONE_COAST = [
  [-8, -4.6],
  [1.6, -4.6],
  [1.0, -3.4],
  [0.2, -2.4],
  [-0.8, -1.2],
  [-1.8, 0.2],
  [-2.6, 1.6],
  [-3.2, 3.2],
  [-8, 3.6],
];
const CYCLONE_TRACK = [
  [5.4, 2.6],
  [3.9, 1.4],
  [2.6, 0.1],
  [1.4, -1.1],
  [0.3, -2.3],
  [-1.0, -3.3],
];
const cycloneWarning = (day, strong) => {
  if (day >= 4) return "After: neighbours help one another.";
  if (!strong) return "Green: only a weak storm, so people keep watching.";
  if (day < 2) return "Yellow: be aware.";
  if (day < 3) return "Orange: be prepared. Fishing boats come ashore.";
  return "Red: act now. Families, with animals where possible, go to cyclone shelters in daylight.";
};
SIMS["cyclone-track"] = {
  title: "A cyclone crossing the Bay of Bengal",
  run(S) {
    const { T, scene, camera, orbit } = S,
      sea = lifeMesh(T, new T.PlaneGeometry(22, 16), lifeMat(T, 0x2b5fa8), [0, 0, 0.5]),
      shape = new T.Shape(CYCLONE_COAST.map(([x, z]) => new T.Vector2(x, -z))),
      land = lifeMesh(
        T,
        new T.ExtrudeGeometry(shape, { depth: 0.04, bevelEnabled: false }),
        lifeMat(T, 0x8fbf6a),
        [0, 0.02, 0],
      ),
      curve = new T.CatmullRomCurve3(CYCLONE_TRACK.map(([x, z]) => new T.Vector3(x, 0.05, z))),
      stormAt = (day) => curve.getPoint(Math.min(1, day / 5)),
      N = 1700,
      pos = new T.BufferAttribute(new Float32Array(N * 3), 3),
      cloud = new T.Points(
        new T.BufferGeometry().setAttribute("position", pos),
        new T.PointsMaterial({ color: 0xffffff, size: 0.11, transparent: true, opacity: 0.85 }),
      ),
      spin = new T.Group(),
      dotsHere = lifeMat(T, 0xffffff),
      dotsLater = lifeMat(T, 0x7f93ad),
      dots = Array.from({ length: 11 }, (_, i) => {
        const d = lifeMesh(T, new T.SphereGeometry(0.07, 8, 6), dotsLater, [0, 0.06, 0]);
        d.position.copy(stormAt(i / 2));
        d.position.y = 0.08;
        scene.add(d);
        return d;
      });
    sea.rotation.x = land.rotation.x = -Math.PI / 2;
    spin.add(cloud);
    scene.add(sea, land, spin);
    // cyclone shelters: strong buildings on pillars, on the coast of Odisha
    for (const [x, z] of [
      [-0.1, -2.0],
      [-0.6, -2.6],
    ]) {
      const s = new T.Group();
      s.add(
        lifeMesh(T, new T.BoxGeometry(0.34, 0.16, 0.34), lifeMat(T, 0xf2efe6), [0, 0.22, 0]),
        lifeMesh(T, new T.CylinderGeometry(0.04, 0.04, 0.2, 6), lifeMat(T, 0xf2efe6), [-0.1, 0.1, 0.1]),
        lifeMesh(T, new T.CylinderGeometry(0.04, 0.04, 0.2, 6), lifeMat(T, 0xf2efe6), [0.1, 0.1, -0.1]),
      );
      s.position.set(x, 0.02, z);
      scene.add(s);
    }
    camera.position.set(0.8, 13, 9.8);
    orbit.target.set(0.8, 0, 1.9);
    orbit.minDistance = 8;
    orbit.maxDistance = 18;
    orbit.maxPolarAngle = 1.2;
    S.sun.position.set(2, 10, 3);
    const labEye = S.label("Eye: calm", [0, 0.5, 0], 1.0),
      labWarn = S.label("Green", [3.6, 0.2, -4.0], 1.3);
    S.label("India", [-4.4, 0.2, -1.3], 1.4);
    S.label("Bay of Bengal", [4.2, 0.2, 3.6], 1.2);
    S.label("Odisha", [-1.9, 0.2, -3.5], 1.2);
    S.label("Shelters", [-1.9, 0.2, -1.5], 1.0);
    S.label("dots: storm path", [6.3, 0.2, 0.0], 0.9);
    const labStorm = S.label("white: storm", [0, 0.5, 0], 1.0);
    let day = 2,
      warm = 29,
      story = false,
      strength = 0,
      eye = 0,
      radius = 1,
      dirty = true;
    const strengthOf = (d) => {
      const cap = warm < 26.5 ? 0.25 : 0.5 + (0.5 * (warm - 26.5)) / 5.5,
        atSea = cap * (0.35 + 0.65 * Math.min(d / 3, 1));
      return d <= 4 ? atSea : atSea * Math.exp(-(d - 4) * 1.2);
    };
    const build = () => {
      const a = pos.array;
      for (let i = 0; i < N; i++) {
        const arm = i % 3,
          r = eye + Math.pow((i * 0.754877) % 1, 1.6) * (radius - eye),
          th = (arm * 2 * Math.PI) / 3 + 3.4 * Math.log(1 + (2 * r) / radius) + (((i * 0.31) % 1) - 0.5) * 0.45,
          h = 0.05 + 0.5 * strength * (1 - r / radius) * (r < eye + 0.5 ? 1.2 : 0.5);
        a[i * 3] = Math.cos(th) * r;
        a[i * 3 + 1] = h;
        a[i * 3 + 2] = -Math.sin(th) * r;
      }
      pos.needsUpdate = true;
    };
    const words = () => {
      if (story)
        return "Odisha 1999: a super cyclone, and about 10,000 people died. 2013: Phailin, also very strong, and fewer than 50 died. More than ten lakh people reached safety in time.";
      const stage =
        warm < 26.5 && day < 4
          ? "The sea is too cool (under about 26.5 °C): the storm cannot grow."
          : day < 1
            ? "A storm grows over warm sea water. This path is made up, not a forecast."
            : day < 4
              ? eye > 0
                ? "Wind spirals in, anticlockwise, round a calm eye, bringing rain and a storm surge."
                : "The storm is still weak, so no calm eye yet."
              : "It crosses the coast and weakens, but rain can go on.";
      return `${stage} ${cycloneWarning(day, strength > 0.4)}`;
    };
    const update = () => {
      strength = strengthOf(day);
      radius = 0.9 + 1.8 * strength;
      eye = strength > 0.5 ? 0.15 + (0.25 * (strength - 0.5)) / 0.5 : 0;
      const c = stormAt(day);
      spin.position.set(c.x, 0.05, c.z);
      labEye.position.set(c.x + radius * 0.6 + 0.9, 0.9, c.z + radius * 0.9);
      labEye.visible = eye > 0;
      labStorm.position.set(c.x - radius * 0.8, 0.9, c.z + radius + 1.0);
      labWarn.userData.set(cycloneWarning(day, strength > 0.4).split(":")[0]);
      dots.forEach((d, i) => (d.material = i / 2 <= day ? dotsHere : dotsLater));
      dirty = true;
      S.say(words());
    };
    S.slider("Days", [0, 5, 2, 0.1], "", (v) => {
      day = v;
      update();
    });
    S.slider("Sea warmth", [24, 32, 29, 0.5], " °C", (v) => {
      warm = v;
      sea.material.color.setHex(0x2b5fa8).lerp(new T.Color(0x24a5a0), (v - 24) / 8);
      update();
    });
    S.toggle("Odisha 1999 and 2013", false, (on) => {
      story = on;
      S.say(words());
    });
    S.frame((dt) => {
      if (dirty) {
        build();
        dirty = false;
      }
      if (!S.calm) spin.rotation.y += dt * (0.5 + strength * 1.4);
    });
  },
};

// ---- 5. Storm surge at a coast: the sea piled up by a cyclone, mangroves, and walking to the shelter
// the land rises gently from the beach (x = 0); heights are drawn much taller than the width, to fit
const surgeLand = (x) => 0.3 + 0.25 * x;
SIMS["storm-surge"] = {
  title: "Storm surge at the coast",
  run(S) {
    const { T, scene, camera, orbit } = S,
      LAND = 11,
      ground = new T.Shape([
        new T.Vector2(-9, -2),
        new T.Vector2(-6, -1.6),
        new T.Vector2(0, surgeLand(0)),
        new T.Vector2(LAND, surgeLand(LAND)),
        new T.Vector2(LAND, -2),
      ]),
      waterM = lifeMat(T, 0x2f7fc4, 0.55, { side: T.DoubleSide, depthWrite: false }),
      wood = lifeMat(T, 0x6a4a2a),
      leaf = lifeMat(T, 0x2f8a4a),
      shelterY = surgeLand(10) + 3,
      folk = Array.from({ length: 6 }, (_, i) => {
        const g = new T.Group();
        g.add(
          lifeMesh(
            T,
            new T.CapsuleGeometry(0.1, 0.22, 4, 8),
            lifeMat(T, [0xd9534f, 0xf0ad4e, 0x5b8def][i % 3]),
            [0, 0.22, 0],
          ),
          lifeMesh(T, new T.SphereGeometry(0.09, 10, 8), lifeMat(T, 0xe8b88a), [0, 0.5, 0]),
        );
        g.scale.setScalar(1.6);
        scene.add(g);
        return { g, home: 3.1 + i * 0.7, z: ((i % 3) - 1) * 0.8, shelter: 9.6 + (i % 3) * 0.55 };
      });
    let H = 3,
      walk = false,
      groves = false,
      water = null,
      reach = 0,
      shown = 0;
    camera.position.set(2.4, 5.4, 21.3);
    orbit.target.set(2.4, 0.6, 0);
    orbit.minDistance = 10;
    orbit.maxDistance = 24;
    orbit.maxPolarAngle = 1.6;
    S.sun.position.set(4, 9, 8);
    scene.add(
      lifeMesh(T, new T.ExtrudeGeometry(ground, { depth: 4, bevelEnabled: false }), lifeMat(T, 0xc8b583), [0, 0, -2]),
    );
    // a village of small houses, and the cyclone shelter on pillars
    for (const x of [3.0, 4.4, 5.8, 7.2]) {
      const y = surgeLand(x);
      scene.add(
        lifeMesh(T, new T.BoxGeometry(0.9, 0.8, 1.0), lifeMat(T, 0xe9d8b8), [x, y + 0.4, 1.4]),
        lifeMesh(T, new T.ConeGeometry(0.75, 0.45, 4), lifeMat(T, 0xb5503c), [x, y + 1.02, 1.4]),
      );
    }
    const y0 = surgeLand(10);
    scene.add(
      lifeMesh(T, new T.BoxGeometry(2.0, 0.9, 1.5), lifeMat(T, 0xf2efe6), [10.4, shelterY + 0.65, 0]),
      lifeMesh(T, new T.BoxGeometry(2.3, 0.15, 1.8), lifeMat(T, 0x2f8a4a), [10.4, shelterY + 1.17, 0]),
    );
    scene.add(lifeMesh(T, new T.BoxGeometry(2.6, 0.4, 2), lifeMat(T, 0xf2efe6), [10.4, shelterY, 0]));
    for (const dx of [-1, 1])
      for (const dz of [-0.8, 0.8])
        scene.add(
          lifeMesh(T, new T.CylinderGeometry(0.1, 0.1, 3.2, 8), lifeMat(T, 0xf2efe6), [10.4 + dx * 1.1, y0 + 1.6, dz]),
        );
    // mangroves: trees on a tangle of roots, standing in the salty mud at the shore
    const trees = new T.Group();
    for (let i = 0; i < 12; i++) {
      const x = 0.5 + (i % 4) * 0.45,
        z = -1.6 + Math.floor(i / 4) * 1.4 + (i % 2) * 0.3;
      trees.add(
        lifeMesh(T, new T.CylinderGeometry(0.05, 0.08, 0.6, 6), wood, [x, surgeLand(x) + 0.3, z]),
        lifeMesh(T, new T.SphereGeometry(0.34, 10, 8), leaf, [x, surgeLand(x) + 0.8, z]),
      );
    }
    scene.add(trees);
    S.label("Sea", [-6.0, 0.6, 2.2], 1.4);
    S.label("Land", [4, -0.7, 2.4], 1.3);
    const labPeople = S.label("People", [0, 0, 0], 1.1);
    S.label("Village", [5.0, 4.0, 1.4], 1.4);
    S.label("Cyclone shelter", [9.0, 8.3, 0], 1.2);
    const labMan = S.label("Mangroves", [1.2, 3.0, 1.2], 1.2),
      labSurge = S.label("Surge", [-3.5, 5, 0], 1.4);
    // the water: the sea raised by the surge, spilling inland as far as the land is lower than the water;
    // mangroves slow it, so inland it is lower (they cannot stop a very high one)
    const buildWater = () => {
      const level = (x) => (groves ? H - 0.3 * H * Math.min(x / 2, 1) : H),
        top = [new T.Vector2(-9, -2), new T.Vector2(-9, H), new T.Vector2(0, H)];
      reach = 0;
      for (let x = 0.25; x <= LAND; x += 0.25) {
        if (level(x) <= surgeLand(x)) break;
        top.push(new T.Vector2(x, level(x)));
        reach = x;
      }
      const bottom = [];
      for (let x = reach; x >= 0; x -= 0.25) bottom.push(new T.Vector2(x, surgeLand(x)));
      bottom.push(new T.Vector2(0, surgeLand(0)), new T.Vector2(-6, -1.6));
      if (water) scene.remove(water), water.geometry.dispose();
      water = lifeMesh(
        T,
        new T.ExtrudeGeometry(new T.Shape([...top, ...bottom]), { depth: 4.1, bevelEnabled: false }),
        waterM,
        [0, 0, -2.05],
      );
      scene.add(water);
    };
    const words = () => {
      const flooded = reach > 3;
      if (walk)
        return "A warning came, so families walked to the cyclone shelter before the surge. After 1999 Odisha built hundreds; in 2013 fewer than 50 people died.";
      return flooded
        ? `${groves ? "Mangroves slow the surge, so it is lower inland. " : ""}The sea rises ${+H.toFixed(1)} m and floods the village. Heights are drawn taller than real.`
        : "The surge stays near the shore. Slide the sea higher to see when it reaches the village. Heights are drawn taller than real.";
    };
    const refresh = () => {
      buildWater();
      trees.visible = groves;
      labMan.visible = groves;
      labSurge.userData.set(`Surge ${+H.toFixed(1)} m`);
      labSurge.position.set(-3.5, H + 1.0, 0);
      S.say(words());
    };
    S.slider("Surge height", [0, 5, H, 0.25], " m", (v) => {
      H = v;
      refresh();
    });
    S.toggle("Mangroves", false, (on) => {
      groves = on;
      refresh();
    });
    S.toggle("Warning heard: walk to the shelter", false, (on) => {
      walk = on;
      shown = on ? shown : 0;
      S.say(words());
    });
    S.frame((dt) => {
      shown = S.calm ? (walk ? 1 : 0) : shown + (Math.max(-1, Math.min(1, ((walk ? 1 : 0) - shown) * 1e3)) * dt) / 3;
      shown = Math.max(0, Math.min(1, shown));
      for (const f of folk) {
        const x = simMix(f.home, f.shelter, shown),
          y = simMix(surgeLand(f.home), shelterY + 0.2, simSpan(shown, 0.7, 1));
        f.g.position.set(x, shown > 0.7 ? y : surgeLand(x), simMix(f.z, 0.85, shown));
      }
      labPeople.position.set(folk[0].g.position.x, folk[0].g.position.y + 1.4, 0.8);
    });
  },
};
