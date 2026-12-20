/* 3D scenes about electricity (list: app/content/3d_sims/batch03.md), and the circuit builder that every circuit scene
   shares. Engine and the way a scene is written: 12-sim-engine.js.

   THE CIRCUIT BUILDER. A circuit is a list of parts. Every part joins two named points, `a` and `b` (any names; parts
   that share a name are joined there), and has a `path` on the table, [[x, z], …] from its `a` end to its `b` end:
     { kind: "cell", a, b, volts, ohms, path }     a is the − end and b the + end; ohms is the cell's own resistance (may be 0)
     { kind: "bulb", a, b, ohms, rated, out, path } rated: the watts at which the bulb is fully bright (if not given, its power on 3 V);
                                                   out: true when unscrewed (no path through the bulb)
     { kind: "resistor", a, b, ohms, hot, path }   a coil of thin wire, more turns for more ohms; glows at `hot` watts (10)
     { kind: "switch", a, b, open, path }
     { kind: "meter", a, b, most, path }           an ammeter; its dial runs from 0 to `most` amperes (2). Lay its path left to right.
     { kind: "wire", a, b, color, path }           the path may have corners
   A cell, bulb, resistor, switch or meter has a path of two points, about 1 to 2 long. Change a part (out, open, ohms,
   volts) and call bench.update(); to add or take away parts, bench.remove() and draw again.

   circuitSolve(parts)        the model: the current in every part and the push across it, by Ohm's law and Kirchhoff's
                              two rules, solved exactly (see the function). Gives { amps, push }, in the order of parts.
   circuitBrightness(p, amps) how bright a bulb is: its power as a share of its rated power (1 = fully bright)
   circuitTable(S, w, d)      a wooden table top (its top is y = 0), and the light and shadows set for it
   circuitDraw(S, parts, o)   draws the parts and the dots of charge. o.speed: how far a dot goes each second for each
                              ampere (4); o.way: −1 the dots go the way electrons go, from − round to + (the default),
                              +1 the way the current arrow is drawn. Gives a bench:
                                bench.amps, bench.push   the answer of circuitSolve (after every update)
                                bench.update()           solve again and redraw glow, switch, coil, dial, arrows
                                bench.step(dt)           move the dots on (call from S.frame; skip when S.calm)
                                bench.arrows(on)         show or hide the arrowheads of the current, drawn + to −
                                bench.remove()           take the bench out of the scene
   circuitRoute(p), circuitSpot(p, [along, up, across]), circuitLength(p)   where a part is, for a scene that adds to it
   circuitPanel(S, [x, y, z], [w, h], unit)   a flat board to draw on (numbers, a graph): gives { sp, g, done() }
   staticDrag(S, where, reach, move)          the child drags a thing in the upright plane z = 0 without turning the view */

const CIRCUIT_Y = 0.09; // how high the middle of a wire lies above the table
const CIRCUIT_GAP = 0.34; // the space between two dots of charge
const CIRCUIT_WIRE_OHMS = 1e-4; // a wire, a closed switch and an ammeter resist almost nothing

// The model. Unknowns: the voltage at every named point, and the current through every cell. Rules:
//  - Kirchhoff's junction rule at every point: the currents that leave it add up to nothing.
//  - Ohm's law in every part that is not a cell: current from a to b = (voltage at a − voltage at b) ÷ ohms.
//  - a cell lifts the voltage from its − end to its + end by its volts, less its own ohms × its current.
// That is as many straight-line equations as unknowns, solved by elimination. A part that is unscrewed or open carries
// nothing. amps[i] is the current through part i from a to b (in a cell: from − to + inside it, so it comes out of the +
// end); push[i] is the voltage across part i (a to b; for a cell, + end over − end).
function circuitSolve(parts) {
  const names = [...new Set(parts.flatMap((p) => [p.a, p.b]))],
    at = new Map(names.map((name, i) => [name, i])),
    cells = parts.filter((p) => p.kind === "cell"),
    n = names.length,
    m = n + cells.length,
    A = Array.from({ length: m }, () => new Array(m + 1).fill(0));
  for (let i = 0; i < n; i++) A[i][i] = 1e-9; // a leak far too small to matter, so that a cut-off piece still has an answer
  A[0][0] += 1; // voltages are counted from the first point
  for (const p of parts) {
    const a = at.get(p.a),
      b = at.get(p.b);
    if (p.kind === "cell") {
      const j = n + cells.indexOf(p);
      A[a][j] += 1;
      A[b][j] -= 1;
      A[j][b] += 1;
      A[j][a] -= 1;
      A[j][j] += p.ohms || 0;
      A[j][m] = p.volts;
    } else if (!p.out && !p.open) {
      const g = 1 / (p.ohms || CIRCUIT_WIRE_OHMS);
      A[a][a] += g;
      A[b][b] += g;
      A[a][b] -= g;
      A[b][a] -= g;
    }
  }
  for (let c = 0; c < m; c++) {
    let best = c;
    for (let r = c + 1; r < m; r++) if (Math.abs(A[r][c]) > Math.abs(A[best][c])) best = r;
    [A[c], A[best]] = [A[best], A[c]];
    if (Math.abs(A[c][c]) < 1e-14) continue;
    for (let r = 0; r < m; r++) {
      if (r === c) continue;
      const f = A[r][c] / A[c][c];
      if (f) for (let k = c; k <= m; k++) A[r][k] -= f * A[c][k];
    }
  }
  const x = A.map((row, i) => (Math.abs(row[i]) < 1e-14 ? 0 : row[m] / row[i])),
    clean = (v) => (Math.abs(v) < 1e-6 ? 0 : v),
    push = parts.map((p) => clean((x[at.get(p.a)] - x[at.get(p.b)]) * (p.kind === "cell" ? -1 : 1))),
    amps = parts.map((p, i) =>
      clean(
        p.kind === "cell" ? x[n + cells.indexOf(p)] : p.out || p.open ? 0 : push[i] / (p.ohms || CIRCUIT_WIRE_OHMS),
      ),
    );
  return { amps, push };
}
// A bulb's brightness: the power it turns to heat and light (amps × amps × ohms) as a share of its rated power.
// A real filament's resistance rises as it heats; here it is kept the same, which is close enough for a picture.
const circuitBrightness = (p, amps) => (p.out ? 0 : (amps * amps * p.ohms) / (p.rated || 9 / p.ohms));

const circuitLength = (p) => {
  const [ax, az] = p.path[0],
    [bx, bz] = p.path[p.path.length - 1];
  return Math.hypot(bx - ax, bz - az) || 1;
};
// a spot given along a part (from its a end towards b), up from the table and across, as a spot in the scene
const circuitSpot = (p, [lx, ly, lz]) => {
  const [ax, az] = p.path[0],
    [bx, bz] = p.path[p.path.length - 1],
    l = circuitLength(p),
    ux = (bx - ax) / l,
    uz = (bz - az) / l;
  return [ax + ux * lx - uz * lz, ly, az + uz * lx + ux * lz];
};
// the line the charge follows through a part, from its a end to its b end: along a wire (corners rounded), through
// the cell, up through the filament of a bulb, along the lever of a switch, through the coil of a resistor
const circuitRoute = (p) => {
  const y = CIRCUIT_Y,
    l = circuitLength(p),
    hump = (inset, top) => [
      [0, y, 0],
      [inset, top, 0],
      [l - inset, top, 0],
      [l, y, 0],
    ],
    inside = {
      cell: () => hump(0.08, 0.26),
      resistor: () => hump(0.2, 0.34),
      switch: () => hump(0, 0.22),
      meter: () => hump(0.2, y),
      bulb: () => [
        [0, y, 0],
        [l / 2 - 0.12, y, 0],
        [l / 2 - 0.12, 0.84, 0],
        [l / 2 + 0.12, 0.84, 0],
        [l / 2 + 0.12, y, 0],
        [l, y, 0],
      ],
    }[p.kind];
  if (inside) return inside().map((s) => circuitSpot(p, s));
  const pts = [];
  p.path.forEach(([x, z], i) => {
    const before = p.path[i - 1],
      after = p.path[i + 1];
    if (!before || !after) return pts.push([x, y, z]);
    const near = ([qx, qz]) => {
        const d = Math.hypot(qx - x, qz - z) || 1,
          f = Math.min(0.3, d / 2) / d;
        return [x + (qx - x) * f, z + (qz - z) * f];
      },
      [a, b] = [near(before), near(after)];
    for (let k = 0; k <= 4; k++) {
      const t = k / 4,
        u = 1 - t;
      pts.push([u * u * a[0] + 2 * u * t * x + t * t * b[0], y, u * u * a[1] + 2 * u * t * z + t * t * b[1]]);
    }
  });
  return pts;
};
// a picture drawn in code, for the skin of a thing
const circuitSkin = (T, w, h, draw) => {
  const cv = document.createElement("canvas");
  cv.width = w;
  cv.height = h;
  draw(cv.getContext("2d"));
  const map = new T.CanvasTexture(cv);
  map.colorSpace = T.SRGBColorSpace;
  return map;
};
const circuitMetal = (T, color) => lifeMat(T, color, 1, { metalness: 0.35, roughness: 0.35 });
// a thin rod through some spots (given along, up, across the part)
const circuitRod = (T, spots, r, mat) =>
  new T.Mesh(
    new T.TubeGeometry(new T.CatmullRomCurve3(spots.map((s) => new T.Vector3(...s))), spots.length * 6, r, 6),
    mat,
  );
// two brass posts, one at each end of a part, where the wires are screwed on
const circuitPosts = (T, g, l, h) => {
  for (const x of [0, l])
    g.add(lifeMesh(T, new T.CylinderGeometry(0.075, 0.075, h, 12), circuitMetal(T, 0xd9b45a), [x, h / 2, 0]));
};
// How each kind of part is drawn. g is a group that sits at the part's a end with its +x towards the b end (a wire
// is drawn where it lies instead). Each gives back show(amps), which redraws what changes.
const CIRCUIT_PARTS = {
  wire(T, g, p) {
    const pts = circuitRoute(p),
      mat = lifeMat(T, p.color || 0xd8452e, 1, { roughness: 0.45 });
    g.add(circuitRod(T, pts, 0.05, mat));
    for (const end of [pts[0], pts[pts.length - 1]])
      g.add(lifeMesh(T, new T.SphereGeometry(0.08, 12, 8), circuitMetal(T, 0xd9b45a), end));
    return () => {};
  },
  // a torch cell: the flat end is −, the end with the small button is +, and both are marked on the cell
  cell(T, g, p, l) {
    const skin = circuitSkin(T, 256, 256, (c) => {
        c.fillStyle = "#1c4f8f";
        c.fillRect(0, 0, 256, 256);
        c.fillStyle = "#f0b73a";
        c.fillRect(0, 0, 256, 78);
        c.fillStyle = "#fff";
        c.fillRect(0, 78, 256, 8);
        for (const x of [43, 128, 213]) {
          c.fillStyle = "#3a2500";
          c.fillRect(x - 20, 35, 40, 9);
          c.fillRect(x - 4.5, 19, 9, 40);
          c.fillStyle = "#fff";
          c.fillRect(x - 4.5, 196, 9, 40); // the − sign, turned to lie along the cell
        }
      }),
      end = circuitMetal(T, 0xcfd3da),
      body = lifeMesh(
        T,
        new T.CylinderGeometry(0.2, 0.2, l - 0.16, 28),
        [lifeMat(T, 0xffffff, 1, { map: skin, roughness: 0.4 }), end, end],
        [l / 2 - 0.02, 0.27, 0],
      ),
      button = lifeMesh(T, new T.CylinderGeometry(0.07, 0.07, 0.07, 14), end, [l - 0.065, 0.27, 0]);
    body.rotation.z = button.rotation.z = -Math.PI / 2;
    g.add(body, button, lifeMesh(T, new T.BoxGeometry(l, 0.07, 0.52), lifeMat(T, 0x2b2f3a), [l / 2, 0.035, 0]));
    for (const x of [0.02, l - 0.02])
      g.add(lifeMesh(T, new T.BoxGeometry(0.035, 0.4, 0.3), circuitMetal(T, 0xd9b45a), [x, 0.2, 0]));
    return () => {};
  },
  // a torch bulb in a holder: the thin filament glows more the more power it gets, and the bulb can be unscrewed
  bulb(T, g, p, l) {
    const top = new T.Group(),
      glassMat = lifeMat(T, 0xffffff, 0.26, {
        emissive: 0xffc94d,
        emissiveIntensity: 0,
        depthWrite: false,
        roughness: 0.1,
      }),
      hotMat = new T.MeshBasicMaterial({ color: 0x4a4038 }),
      glow = new T.Sprite(
        new T.SpriteMaterial({
          map: circuitSkin(T, 64, 64, (c) => {
            const fade = c.createRadialGradient(32, 32, 2, 32, 32, 32);
            fade.addColorStop(0, "rgba(255,244,200,1)");
            fade.addColorStop(0.35, "rgba(255,205,90,.55)");
            fade.addColorStop(1, "rgba(255,180,60,0)");
            c.fillStyle = fade;
            c.fillRect(0, 0, 64, 64);
          }),
          blending: T.AdditiveBlending,
          depthWrite: false,
          transparent: true,
          opacity: 0,
        }),
      );
    glow.position.y = 0.86;
    top.add(
      lifeMesh(T, new T.CylinderGeometry(0.15, 0.15, 0.26, 20), circuitMetal(T, 0xd8c27a), [0, 0.4, 0]),
      lifeMesh(T, new T.SphereGeometry(0.36, 24, 16), glassMat, [0, 0.86, 0], [1, 1.12, 1]),
      circuitRod(
        T,
        [
          [-0.09, 0.5, 0],
          [-0.12, 0.82, 0],
          [-0.06, 0.9, 0],
          [0, 0.82, 0],
          [0.06, 0.9, 0],
          [0.12, 0.82, 0],
          [0.09, 0.5, 0],
        ],
        0.018,
        hotMat,
      ),
      glow,
    );
    top.position.x = l / 2;
    g.add(
      top,
      lifeMesh(T, new T.BoxGeometry(l + 0.24, 0.12, 0.62), lifeMat(T, 0x2f7d5b), [l / 2, 0.06, 0]),
      lifeMesh(T, new T.CylinderGeometry(0.2, 0.24, 0.2, 20), lifeMat(T, 0x3a3f4b), [l / 2, 0.22, 0]),
    );
    circuitPosts(T, g, l, 0.2);
    return (amps) => {
      const look = Math.min(1.3, circuitBrightness(p, amps)) ** 0.8;
      top.position.y = p.out ? 0.5 : 0;
      top.rotation.z = p.out ? -0.4 : 0;
      hotMat.color.setRGB(0.07 + look, 0.05 + look * 0.85, 0.04 + look * 0.45);
      glassMat.emissiveIntensity = look;
      glow.material.opacity = Math.min(1, look * 1.2);
      glow.scale.setScalar(0.7 + look * 2.1);
    };
  },
  // a knife switch: the lever lies across the two posts (closed) or stands up from one of them (open: a gap)
  switch(T, g, p, l) {
    const arm = new T.Group();
    arm.position.y = 0.24;
    arm.add(
      lifeMesh(T, new T.BoxGeometry(l + 0.1, 0.05, 0.15), circuitMetal(T, 0xc98a4b), [l / 2, 0, 0]),
      lifeMesh(T, new T.SphereGeometry(0.11, 14, 10), lifeMat(T, 0xd8413a), [l * 0.78, 0.12, 0]),
    );
    g.add(arm, lifeMesh(T, new T.BoxGeometry(l + 0.34, 0.08, 0.5), lifeMat(T, 0xe9e2cf), [l / 2, 0.04, 0]));
    circuitPosts(T, g, l, 0.24);
    return () => (arm.rotation.z = p.open ? 0.62 : 0);
  },
  // a resistor made the old way: thin wire wound on a white rod. More ohms is drawn as more turns (a longer thin wire).
  resistor(T, g, p, l) {
    const hotMat = lifeMat(T, 0x9aa0a8, 1, {
        metalness: 0.3,
        roughness: 0.4,
        emissive: 0xff3a14,
        emissiveIntensity: 0,
      }),
      rod = lifeMesh(T, new T.CylinderGeometry(0.11, 0.11, l - 0.36, 18), lifeMat(T, 0xf3eee2), [l / 2, 0.34, 0]),
      lead = circuitMetal(T, 0xb9bec7);
    rod.rotation.z = -Math.PI / 2;
    g.add(rod);
    for (const [x, tip] of [
      [0, 0.26],
      [l, l - 0.26],
    ]) {
      g.add(
        circuitRod(
          T,
          [
            [x, CIRCUIT_Y, 0],
            [tip, 0.34, 0.15],
          ],
          0.028,
          lead,
        ),
        lifeMesh(T, new T.BoxGeometry(0.08, 0.3, 0.34), lifeMat(T, 0x3a3f4b), [x ? l - 0.2 : 0.2, 0.15, 0]),
      );
    }
    let coil = null,
      turns = 0;
    return (amps) => {
      const want = p.turns || Math.max(3, Math.min(26, Math.round(p.ohms / 2)));
      if (want !== turns) {
        turns = want;
        if (coil) {
          g.remove(coil);
          coil.geometry.dispose();
        }
        const spots = [];
        for (let k = 0; k <= turns * 10; k++) {
          const f = k / (turns * 10),
            w = f * turns * 2 * Math.PI;
          spots.push([0.26 + f * (l - 0.52), 0.34 + Math.sin(w) * 0.15, Math.cos(w) * 0.15]);
        }
        coil = circuitRod(T, spots, 0.026, hotMat);
        coil.castShadow = true;
        g.add(coil);
      }
      hotMat.emissiveIntensity = Math.min(1, (amps * amps * p.ohms) / (p.hot || 10)) * 1.5;
    };
  },
  // an ammeter: a sloping dial with a needle, and the reading in numbers
  meter(T, g, p, l) {
    const most = p.most || 2,
      side = new T.Shape([
        new T.Vector2(0.4, 0),
        new T.Vector2(-0.4, 0),
        new T.Vector2(-0.4, 0.25),
        new T.Vector2(0.4, 0.62),
      ]),
      body = lifeMesh(
        T,
        new T.ExtrudeGeometry(side, { depth: l - 0.1, bevelEnabled: false }),
        lifeMat(T, 0x2b3140),
        [0.05, 0, 0],
      ),
      cv = document.createElement("canvas"),
      c = cv.getContext("2d"),
      map = new T.CanvasTexture(cv),
      face = lifeMesh(T, new T.PlaneGeometry(l - 0.22, 0.8), new T.MeshBasicMaterial({ map }), [l / 2, 0.447, 0]);
    cv.width = 256;
    cv.height = 160;
    map.colorSpace = T.SRGBColorSpace;
    body.rotation.y = Math.PI / 2;
    face.rotation.x = -Math.PI / 2 + Math.atan(0.37 / 0.8);
    g.add(body, face);
    return (amps) => {
      const turn = Math.PI * (1.18 + 0.64 * Math.min(1, amps / most));
      c.fillStyle = "#fbf8ee";
      c.fillRect(0, 0, 256, 160);
      c.strokeStyle = c.fillStyle = "#1b2233";
      c.lineWidth = 4;
      c.beginPath();
      c.arc(128, 108, 96, Math.PI * 1.18, Math.PI * 1.82);
      c.stroke();
      c.font = "600 20px sans-serif";
      c.textAlign = "center";
      for (let k = 0; k <= 4; k++) {
        const w = Math.PI * (1.18 + 0.16 * k);
        c.beginPath();
        c.moveTo(128 + Math.cos(w) * 96, 108 + Math.sin(w) * 96);
        c.lineTo(128 + Math.cos(w) * 84, 108 + Math.sin(w) * 84);
        c.stroke();
        if (k % 2 === 0) c.fillText(String((most * k) / 4), 128 + Math.cos(w) * 66, 114 + Math.sin(w) * 66);
      }
      c.font = "700 46px sans-serif";
      c.fillText(`${amps.toFixed(2)} A`, 128, 154);
      c.strokeStyle = "#d8413a";
      c.lineWidth = 5;
      c.beginPath();
      c.moveTo(128, 108);
      c.lineTo(128 + Math.cos(turn) * 90, 108 + Math.sin(turn) * 90);
      c.stroke();
      map.needsUpdate = true;
    };
  },
};
// a wooden table top with its top at y = 0, lit from the front left so that the parts throw soft shadows
function circuitTable(S, w, d) {
  const { T } = S,
    wood = circuitSkin(T, 256, 256, (c) => {
      c.fillStyle = "#b9824f";
      c.fillRect(0, 0, 256, 256);
      for (let k = 0; k < 46; k++) {
        const y = (k * 89) % 256;
        c.strokeStyle = k % 3 ? "rgba(96,58,26,.22)" : "rgba(228,180,120,.25)";
        c.lineWidth = 1 + (k % 4);
        c.beginPath();
        c.moveTo(0, y);
        c.bezierCurveTo(80, y + ((k * 7) % 11) - 5, 170, y - ((k * 5) % 9) + 4, 256, y);
        c.stroke();
      }
    }),
    top = lifeMesh(
      T,
      new T.BoxGeometry(w, 0.3, d),
      lifeMat(T, 0xffffff, 1, { map: wood, roughness: 0.8 }),
      [0, -0.15, 0],
    );
  top.receiveShadow = true;
  S.scene.add(top);
  S.gl.shadowMap.enabled = true;
  S.sun.position.set(-4, 10, 6);
  S.sun.castShadow = true;
  S.sun.shadow.mapSize.set(1024, 1024);
  Object.assign(S.sun.shadow.camera, {
    left: -w / 2,
    right: w / 2,
    top: d / 2 + 1,
    bottom: -d / 2 - 1,
    near: 1,
    far: 30,
  });
  S.sun.shadow.bias = -0.001;
  S.sun.intensity = 1.6;
  S.ambient.intensity = 0.75;
}
function circuitDraw(S, parts, o = {}) {
  const { T } = S,
    group = new T.Group(),
    routes = parts.map((p) => magAlong(circuitRoute(p))),
    counts = routes.map((r) => Math.max(1, Math.round(r.length / CIRCUIT_GAP))),
    phase = parts.map(() => 0),
    shows = parts.map((p) => {
      const g = new T.Group();
      if (p.kind !== "wire") {
        const [ax, az] = p.path[0],
          [bx, bz] = p.path[p.path.length - 1];
        g.position.set(ax, 0, az);
        g.rotation.y = -Math.atan2(bz - az, bx - ax);
      }
      group.add(g);
      return CIRCUIT_PARTS[p.kind](T, g, p, circuitLength(p));
    });
  group.traverse((m) => {
    if (m.isMesh && [].concat(m.material).every((mat) => !mat.transparent)) m.castShadow = true;
  });
  // the charge: one round dot every CIRCUIT_GAP along every part, all through the loop, whether it moves or not
  const total = counts.reduce((sum, c) => sum + c, 0),
    spots = new Float32Array(total * 3),
    dots = new T.Points(
      new T.BufferGeometry(),
      new T.PointsMaterial({
        color: 0x9cecff,
        size: 0.2,
        map: circuitSkin(T, 32, 32, (c) => {
          c.fillStyle = "#fff";
          c.beginPath();
          c.arc(16, 16, 13, 0, 7);
          c.fill();
        }),
        transparent: true,
        alphaTest: 0.3,
        depthTest: false,
      }),
    );
  dots.geometry.setAttribute("position", new T.BufferAttribute(spots, 3));
  dots.renderOrder = 5;
  dots.frustumCulled = false;
  // arrowheads along the wires for the current as people draw it, out of the + end and round to the − end
  const marks = [];
  parts.forEach((p, i) => {
    const n = p.kind === "wire" && routes[i].length > 0.8 ? Math.max(1, Math.round(routes[i].length / 1.5)) : 0;
    for (let k = 0; k < n; k++) marks.push([i, routes[i].at(((k + 0.5) / n) * routes[i].length)]);
  });
  const heads = magArrowheads(T, marks.length, 0.34, 0xffd23d);
  heads.mesh.frustumCulled = false;
  group.add(dots, heads.mesh);
  S.scene.add(group);
  let shown = false;
  const place = () => {
    let at = 0;
    parts.forEach((p, i) => {
      const gap = routes[i].length / counts[i],
        f = ((phase[i] % 1) + 1) % 1;
      for (let k = 0; k < counts[i]; k++, at += 3) {
        const [spot] = routes[i].at((f + k) * gap);
        spots.set(p.out || p.open ? [0, -99, 0] : spot, at);
      }
    });
    dots.geometry.attributes.position.needsUpdate = true;
  };
  const bench = {
    amps: [],
    push: [],
    update() {
      Object.assign(bench, circuitSolve(parts));
      shows.forEach((show, i) => show(Math.abs(bench.amps[i])));
      marks.forEach(([i, [[x, y, z], [dx, dy, dz]]], k) => {
        const way = Math.sign(bench.amps[i]);
        heads.put(k, [x, shown && way ? y + 0.2 : -99, z], way < 0 ? [-dx, -dy, -dz] : [dx, dy, dz]);
      });
      heads.done();
      place();
    },
    step(dt) {
      parts.forEach((p, i) => (phase[i] += ((o.way || -1) * bench.amps[i] * (o.speed || 4) * dt) / CIRCUIT_GAP));
      place();
    },
    arrows(on) {
      shown = on;
      bench.update();
    },
    remove() {
      S.scene.remove(group);
      group.traverse((m) => {
        m.geometry?.dispose();
        [].concat(m.material || []).forEach((mat) => (mat.map?.dispose(), mat.dispose()));
      });
    },
  };
  bench.update();
  return bench;
}
// a flat board that always faces the child, to draw numbers or a graph on: w × h dots, each `unit` wide in the scene;
// [x, y, z] is its top left corner. Draw with g, then call done().
const circuitPanel = (S, [x, y, z], [w, h], unit) => {
  const { T } = S,
    cv = document.createElement("canvas"),
    map = new T.CanvasTexture(cv),
    sp = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true }));
  cv.width = w;
  cv.height = h;
  map.colorSpace = T.SRGBColorSpace;
  sp.scale.set(w * unit, h * unit, 1);
  sp.center.set(0, 1);
  sp.position.set(x, y, z);
  sp.renderOrder = 10;
  sp.layers.set(1);
  S.scene.add(sp);
  return { sp, g: cv.getContext("2d"), done: () => (map.needsUpdate = true) };
};
// what the dots are, said in every circuit scene
const CIRCUIT_DOTS =
  "The dots are a picture of charge on the move: electrons, drawn far too big and far too fast. They go from the − end of the cell, round the loop, to the + end. People draw the current arrow the other way, from + round to −: that was agreed long before anyone knew of electrons.";

SIMS["bulb-teams"] = {
  title: "Bulbs in a row, bulbs side by side",
  run(S) {
    const out = [false, false, false],
      // the name of each bulb, with room above it for its numbers
      names = [0, 1, 2].map(() => mechText(S, [0, 0, 0], 0.011, 3)),
      battery = S.label("", [0.35, 0.1, 2.35], 0.95),
      lever = S.label("", [-1.5, 0.95, 1.35], 0.7);
    let bulbs = 2,
      cells = 2,
      side = false,
      on = true,
      arrows = S.calm,
      numbers = false,
      bench = null,
      ready = false,
      unscrew = [];
    circuitTable(S, 5.6, 4.6);
    S.orbit.target.set(0, 0.75, 0);
    S.camera.position.set(0, 5.4, 5.7);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = 1.45;
    const build = () => {
      if (!ready) return;
      bench?.remove();
      const xs = [[0], [-0.75, 0.75], [-1.35, 0, 1.35]][bulbs - 1],
        last = bulbs - 1,
        w = cells * 0.95,
        row = side ? -1 : -1.2, // where the bulbs stand
        parts = [],
        FRONT = 1.35,
        BACK = -1.9,
        left = 0.35 - w / 2; // where the battery starts
      for (let c = 0; c < cells; c++)
        parts.push({
          kind: "cell",
          a: c ? `c${c}` : "minus",
          b: c === cells - 1 ? "plus" : `c${c + 1}`,
          volts: 1.5,
          ohms: 0.05,
          path: [
            [left + c * 0.95, FRONT],
            [left + (c + 1) * 0.95, FRONT],
          ],
        });
      const wire = (a, b, path) => parts.push({ kind: "wire", a, b, path }),
        bulb = (i, path) => parts.push({ kind: "bulb", a: `l${i}`, b: `r${i}`, ohms: 10, out: out[i], path });
      if (side) {
        // side by side: a rail at the back from the + end, a rail at the front to the − end, and each bulb between the two
        wire("plus", `b${last}`, [
          [left + w, FRONT],
          [2.35, FRONT],
          [2.35, BACK],
          [xs[last], BACK],
        ]);
        xs.forEach((x, i) => {
          if (i) {
            wire(`b${i}`, `b${i - 1}`, [
              [x, BACK],
              [xs[i - 1], BACK],
            ]);
            wire(`f${i}`, `f${i - 1}`, [
              [x, -0.1],
              [xs[i - 1], -0.1],
            ]);
          }
          wire(`b${i}`, `l${i}`, [
            [x, BACK],
            [x, -1.5],
          ]);
          bulb(i, [
            [x, -1.5],
            [x, -0.5],
          ]);
          wire(`r${i}`, `f${i}`, [
            [x, -0.5],
            [x, -0.1],
          ]);
        });
        wire("f0", "sw", [
          [xs[0], -0.1],
          [-2.35, -0.1],
          [-2.35, FRONT],
          [-2, FRONT],
        ]);
      } else {
        // in a row: one loop through every bulb in turn
        wire("plus", `r${last}`, [
          [left + w, FRONT],
          [2.35, FRONT],
          [2.35, row],
          [xs[last] + 0.5, row],
        ]);
        xs.forEach((x, i) => {
          if (i)
            wire(`r${i - 1}`, `l${i}`, [
              [xs[i - 1] + 0.5, row],
              [x - 0.5, row],
            ]);
          bulb(i, [
            [x - 0.5, row],
            [x + 0.5, row],
          ]);
        });
        wire("l0", "sw", [
          [xs[0] - 0.5, row],
          [-2.35, row],
          [-2.35, FRONT],
          [-2, FRONT],
        ]);
      }
      parts.push({
        kind: "switch",
        a: "sw",
        b: "sx",
        open: !on,
        path: [
          [-2, FRONT],
          [-1, FRONT],
        ],
      });
      wire("sx", "minus", [
        [-1, FRONT],
        [left, FRONT],
      ]);
      bench = circuitDraw(S, parts);
      bench.arrows(arrows);

      // the names, the numbers and the words
      const lamps = parts.map((p, i) => ({ p, i })).filter(({ p }) => p.kind === "bulb"),
        glow = lamps.map(({ p, i }) => circuitBrightness(p, bench.amps[i])),
        lit = glow.filter((b) => b > 0.001).length,
        gone = out.slice(0, bulbs).filter(Boolean).length,
        volts = cells * 1.5,
        whole = Math.abs(bench.amps[0]),
        how = Math.max(...glow) > 0.7 ? "brightly" : Math.max(...glow) > 0.2 ? "dimly" : "very dimly";
      names.forEach((name, i) => {
        const lamp = lamps[i];
        name.sp.position.set(i < bulbs ? xs[i] : 0, 2.38, row);
        name.set(
          !lamp
            ? []
            : out[i]
              ? ["", "out", `Bulb ${i + 1}`]
              : numbers
                ? [
                    `${Math.abs(bench.amps[lamp.i]).toFixed(2)} A`,
                    `${Math.abs(bench.push[lamp.i]).toFixed(1)} V`,
                    `Bulb ${i + 1}`,
                  ]
                : ["", "", `Bulb ${i + 1}`],
        );
      });
      battery.userData.set(
        (cells === 1 ? "One cell: 1.5 V" : `Battery, ${cells} cells: ${volts} V`) +
          (numbers ? `, ${whole.toFixed(2)} A` : ""),
      );
      lever.userData.set(on ? "Switch: closed" : "Switch: open");
      unscrew.forEach((bt, i) => {
        bt.hidden = i >= bulbs;
        bt.textContent = `${out[i] ? "Screw in" : "Unscrew"} ${i + 1}`;
      });
      const source = cells === 1 ? "the cell" : "the battery",
        said = !on
          ? "The switch is open, so there is a gap in the loop. No charge can go round, and every bulb is dark. The charges are still in the wires. They just do not move."
          : !lit && gone
            ? side
              ? "Every bulb is unscrewed, so no path is a complete loop. Nothing flows."
              : `A bulb is unscrewed. In a row there is only one path, and it now has a gap, so ${bulbs > 1 ? "every bulb goes dark" : "nothing flows"}.`
            : side && bulbs - gone > 1
              ? `${lit} bulbs side by side (parallel). Each has its own path to ${source} and gets the full push of ${volts} volts, so each glows ${how}, as brightly as one alone. Watch the dots split where the wire forks and join again: ${source} gives out ${lit} times the current of one bulb, so it runs down faster.${gone ? " The unscrewed bulb broke only its own branch." : ""}`
              : side || bulbs === 1
                ? `One bulb is in the loop. It gets the whole push of ${source}, ${volts} volts, and glows ${how}.${gone ? " The unscrewed bulb broke only its own branch: the other still has a complete loop." : ""}`
                : `${bulbs} bulbs in a row (series). There is one path, so the bulbs share the push of ${volts} volts and it is harder to get through: less current flows and each glows ${how}. The dots go just as fast before a bulb as after it: the same current goes through every bulb, and none is used up on the way.`;
      S.say(
        `${said} ${cells === 1 && on && lit ? "One cell pushes half as hard as two. " : ""}${CIRCUIT_DOTS}${S.calm ? " (The dots stand still here because you asked for less motion. The yellow arrows show the way the current is drawn.)" : ""}`,
      );
    };
    S.slider("Bulbs", [1, 3, 2, 1], "", (v) => {
      bulbs = v;
      out.fill(false);
      build();
    });
    S.slider("Cells in the battery", [1, 2, 2, 1], "", (v) => {
      cells = v;
      build();
    });
    S.toggle("Bulbs side by side (parallel)", false, (v) => {
      side = v;
      build();
    });
    S.toggle("Switch closed", true, (v) => {
      on = v;
      build();
    });
    unscrew = S.buttons(
      [0, 1, 2].map((i) => [
        `Unscrew ${i + 1}`,
        () => {
          out[i] = !out[i];
          build();
        },
      ]),
    );
    S.toggle("Show the current arrows", arrows, (v) => {
      arrows = v;
      build();
    });
    S.toggle("Show volts and amps", false, (v) => {
      numbers = v;
      build();
    });
    ready = true;
    build();
    S.frame((dt) => S.calm || bench.step(dt));
  },
};

SIMS["ohms-law-bench"] = {
  title: "Push, flow and resistance",
  run(S) {
    const coil = {
        kind: "resistor",
        a: "r1",
        b: "r2",
        ohms: 15,
        path: [
          [-2.1, -1.2],
          [-0.5, -1.2],
        ],
      },
      battery = S.label("", [0, 0.1, 2.4], 0.8),
      board = circuitPanel(S, [-3.1, 4.22, -2], [640, 300], 0.0097);
    let volts = 3,
      arrows = S.calm,
      maths = false,
      bench = null,
      ready = false;
    circuitTable(S, 6.2, 4.6);
    S.orbit.target.set(0, 1.7, 0);
    S.camera.position.set(0, 6, 6.5);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = 1.45;
    S.label("Resistor", [-1.3, 0.85, -1.2], 0.7);
    S.label("Ammeter", [1.2, 1.02, -1.2], 0.7);
    // the rule with today's numbers, and a graph of current against push for this resistor
    const draw = (amps) => {
      const g = board.g,
        px = (v) => 70 + (v / 9) * 530,
        py = (a) => 258 - (a / 2) * 170,
        top = Math.min(9, 2 * coil.ohms); // where the line leaves the graph
      board.sp.visible = maths;
      g.clearRect(0, 0, 640, 300);
      g.fillStyle = "rgba(8,14,32,.9)";
      g.beginPath();
      g.roundRect(2, 2, 636, 296, 22);
      g.fill();
      g.fillStyle = "#fff";
      g.textAlign = "left";
      g.font = "700 38px sans-serif";
      g.fillText("V = I × R", 22, 48);
      g.textAlign = "right";
      g.fillText(`${volts} V = ${amps.toFixed(2)} A × ${coil.ohms} Ω`, 618, 48);
      g.font = "600 24px sans-serif";
      g.fillStyle = "#b9c6e6";
      g.fillText("push, in volts", 618, 246);
      g.textAlign = "left";
      g.fillText("current, in amperes", 84, 100);
      g.textAlign = "right";
      g.fillStyle = "#fff";
      g.strokeStyle = "#9fb0d8";
      g.lineWidth = 3;
      g.beginPath();
      g.moveTo(px(0), py(2));
      g.lineTo(px(0), py(0));
      g.lineTo(px(9), py(0));
      g.stroke();
      for (const a of [0, 1, 2]) g.fillText(String(a), px(0) - 12, py(a) + 9);
      g.textAlign = "center";
      for (const v of [3, 6, 9]) g.fillText(String(v), px(v), py(0) + 28);
      g.strokeStyle = "#ffd23d";
      g.lineWidth = 5;
      g.beginPath();
      g.moveTo(px(0), py(0));
      g.lineTo(px(top), py(top / coil.ohms));
      g.stroke();
      g.fillStyle = "#6fe0ff";
      g.beginPath();
      g.arc(px(volts), py(amps), 11, 0, 7);
      g.fill();
      board.done();
    };
    const tell = () => {
      if (!ready) return;
      bench.update();
      const cells = volts / 1.5,
        amps = Math.abs(bench.amps[0]),
        watts = amps * amps * coil.ohms;
      battery.userData.set(cells === 1 ? "One cell: 1.5 V" : `Battery of ${cells} cells: ${volts} V`);
      draw(amps);
      S.say(
        `${cells === 1 ? "The cell pushes" : `The battery of ${cells} cells pushes`} with ${volts} volts. The long thin wire of the resistor holds the flow back with ${coil.ohms} ohms. The ammeter counts the flow: ${amps.toFixed(2)} amperes. More push gives more flow. More resistance gives less flow.${watts > 4 ? " The thin wire glows: the charges give up their energy there as heat." : ""}${maths ? " The yellow line is every push you could give this resistor, and the dot is now. A straight line means that twice the push gives twice the flow. This rule, Ohm's law, fits metal wires that stay cool, but not everything." : ""} ${CIRCUIT_DOTS}${S.calm ? " (The dots stand still here because you asked for less motion.)" : ""}`,
      );
    };
    const build = () => {
      if (!ready) return;
      bench?.remove();
      const cells = volts / 1.5,
        w = cells * 0.7,
        parts = [];
      for (let c = 0; c < cells; c++)
        parts.push({
          kind: "cell",
          a: c ? `c${c}` : "minus",
          b: c === cells - 1 ? "plus" : `c${c + 1}`,
          volts: 1.5,
          path: [
            [-w / 2 + c * 0.7, 1.4],
            [-w / 2 + (c + 1) * 0.7, 1.4],
          ],
        });
      parts.push(
        {
          kind: "wire",
          a: "plus",
          b: "m2",
          path: [
            [w / 2, 1.4],
            [2.6, 1.4],
            [2.6, -1.2],
            [1.9, -1.2],
          ],
        },
        {
          kind: "meter",
          a: "m1",
          b: "m2",
          path: [
            [0.5, -1.2],
            [1.9, -1.2],
          ],
        },
        {
          kind: "wire",
          a: "r2",
          b: "m1",
          path: [
            [-0.5, -1.2],
            [0.5, -1.2],
          ],
        },
        coil,
        {
          kind: "wire",
          a: "r1",
          b: "minus",
          path: [
            [-2.1, -1.2],
            [-2.6, -1.2],
            [-2.6, 1.4],
            [-w / 2, 1.4],
          ],
        },
      );
      bench = circuitDraw(S, parts, { speed: 3 });
      bench.arrows(arrows);
      tell();
    };
    S.slider("Push of the battery", [1.5, 9, 3, 1.5], " V", (v) => {
      volts = v;
      build();
    });
    S.slider("Resistance", [5, 50, 15, 1], " Ω", (v) => {
      coil.ohms = v;
      tell();
    });
    S.toggle("Show the current arrows", arrows, (v) => {
      arrows = v;
      bench?.arrows(v);
    });
    S.toggle("Show V = I × R and a graph", false, (v) => {
      maths = v;
      tell();
    });
    ready = true;
    build();
    S.frame((dt) => S.calm || bench.step(dt));
  },
};

// the child drags a thing in the upright plane z = 0: a touch within `reach` of where() ([x, y], read afresh at each
// touch) takes hold, move(x, y) is called as the finger goes, and the view does not turn meanwhile. (magDrag in
// 12-sims-magnets.js does the same on a table top.) Gives held(), true while the finger holds the thing.
function staticDrag(S, where, reach, move) {
  const cv = S.gl.domElement,
    ray = new S.T.Raycaster(),
    sheet = new S.T.Plane(new S.T.Vector3(0, 0, 1), 0),
    hit = new S.T.Vector3();
  let held = false;
  const touch = (e) => {
    const r = cv.getBoundingClientRect();
    ray.setFromCamera(
      new S.T.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2),
      S.camera,
    );
    return ray.ray.intersectPlane(sheet, hit);
  };
  const drop = () => {
    held = false;
    S.orbit.enabled = true;
  };
  cv.addEventListener(
    "pointerdown",
    (e) => {
      const spot = where();
      if (!spot || !touch(e) || Math.hypot(hit.x - spot[0], hit.y - spot[1]) > reach) return;
      held = true;
      S.orbit.enabled = false;
      cv.setPointerCapture(e.pointerId);
    },
    true,
  );
  cv.addEventListener("pointermove", (e) => held && touch(e) && move(hit.x, hit.y));
  cv.addEventListener("pointerup", drop);
  cv.addEventListener("pointercancel", drop);
  return () => held;
}

SIMS["balloon-and-hair"] = {
  title: "Rubbing a balloon on hair",
  run(S) {
    const { T, scene, camera } = S,
      HEAD = [-2.4, 0.6], // the middle of the child's head
      WALL = 3.3, // the face of the wall
      R = 0.75, // a balloon's radius
      MOST = 6, // the most electron marks that rubbing moves
      HOOKS = [-0.65, 1.25], // where the two strings hang from
      HOOK_Y = 4.1,
      STRING = 2.5,
      LOW = -1, // the floor, for a balloon's middle
      NEAR_HAIR = [-0.85, 2.1],
      PAIRS = [0.17, -0.17], // how high on a balloon its pairs of marks sit
      child = new T.Group();
    let n = 2, // electron marks moved from the hair to the balloon
      two = false, // two balloons hanging on strings
      both = true, // the second balloon was rubbed too
      field = false,
      spot = [...NEAR_HAIR], // the middle of the balloon in the child's hand
      rubbed = 0, // how far the balloon has slid over the hair since the last electron moved
      swing = [0, 0], // how far each string leans (radians, + to the right)
      dirty = true,
      lines = null,
      slider = null;
    S.orbit.target.set(0.05, 1.25, 0);
    camera.position.set(0.05, 1.5, 8);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -0.5;
    S.orbit.maxAzimuthAngle = 0.5;
    S.orbit.minPolarAngle = 1.1;
    S.orbit.maxPolarAngle = 1.7;

    // the room: a wall on the right (seen cut through, so that the charges in it can be drawn), a floor, a child
    scene.add(
      child,
      lifeMesh(T, new T.BoxGeometry(2.4, 8, 2.6), lifeMat(T, 0xe9d9b0), [WALL + 1.2, 1.6, -0.3]),
      lifeMesh(T, new T.BoxGeometry(13, 0.3, 4), lifeMat(T, 0x8b6b4f), [0.2, LOW - R * 1.15 - 0.15, 0]),
    );
    child.add(
      lifeMesh(T, new T.SphereGeometry(1, 40, 28), lifeMat(T, 0xb97a4e), [HEAD[0], HEAD[1], 0]),
      lifeMesh(T, new T.SphereGeometry(1.25, 32, 20), lifeMat(T, 0x2f9e8f), [HEAD[0], -1.8, 0], [1.05, 1, 0.75]),
    );
    for (const x of [-0.34, 0.34])
      child.add(lifeMesh(T, new T.SphereGeometry(0.1, 12, 8), lifeMat(T, 0x1a1410), [HEAD[0] + x, 0.72, 0.92]));
    const smile = lifeMesh(T, new T.TorusGeometry(0.3, 0.04, 8, 20, Math.PI), lifeMat(T, 0x5a2a1c), [
        HEAD[0],
        0.36,
        0.93,
      ]),
      cap = lifeMesh(T, new T.SphereGeometry(1.04, 32, 16, 0, Math.PI * 2, 0, 1.5), lifeMat(T, 0x17120f), [
        HEAD[0],
        HEAD[1],
        0,
      ]);
    smile.rotation.z = Math.PI;
    cap.rotation.x = -0.5;
    child.add(smile, cap);

    // the hair: thin strands rooted on the head. At rest they lie down; a charged strand is pushed out by its
    // neighbours and pulled towards the balloon
    const STRANDS = 72,
      LONG = 0.85,
      strandShape = new T.CylinderGeometry(0.012, 0.024, LONG, 5).translate(0, LONG / 2, 0),
      hair = new T.InstancedMesh(strandShape, lifeMat(T, 0x17120f), STRANDS),
      roots = Array.from({ length: STRANDS }, (_, i) => {
        const w = ((12 + (156 * (i + 0.5)) / STRANDS) * Math.PI) / 180,
          z = (((i * 7) % 11) / 10 - 0.5) * 1.3,
          flat = Math.sqrt(1 - z * z),
          out = [Math.cos(w) * flat, Math.sin(w) * flat, z],
          down = w < Math.PI / 2 ? [Math.sin(w), -Math.cos(w)] : [-Math.sin(w), Math.cos(w)];
        return { at: [HEAD[0] + out[0] * 1.02, HEAD[1] + out[1] * 1.02, z * 1.02], out, down };
      });
    hair.frustumCulled = false;
    child.add(hair);

    // the balloons, their strings, and the rail the strings hang from
    const balloon = (color) => {
        const g = new T.Group();
        g.add(
          lifeMesh(
            T,
            new T.SphereGeometry(R, 36, 24),
            lifeMat(T, color, 1, { roughness: 0.25 }),
            [0, 0, 0],
            [1, 1.15, 1],
          ),
          lifeMesh(T, new T.ConeGeometry(0.1, 0.18, 12), lifeMat(T, color), [0, -R * 1.15 - 0.05, 0]),
        );
        scene.add(g);
        return g;
      },
      first = balloon(0xffc93a),
      second = balloon(0x63c877),
      rail = lifeMesh(T, new T.BoxGeometry(2.6, 0.12, 0.12), lifeMat(T, 0x6b5a48), [0.3, HOOK_Y + 0.06, 0]),
      strings = new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array(12), 3)),
        new T.LineBasicMaterial({ color: 0xf2f2f2 }),
      ),
      firstName = S.label("Balloon", [0, 0, 0], 0.9),
      secondName = S.label("", [0, 0, 0], 0.9),
      hairName = S.label("Hair", [HEAD[0] - 0.6, 2.8, 0], 0.9);
    strings.frustumCulled = false;
    scene.add(rail, strings);
    S.label("Wall", [WALL + 0.2, 3.75, 0.2], 0.9);

    // the marks: a red disc with + for a proton's charge (these never move), a blue disc with − for an electron's
    const mark = (sign, colour) =>
        new T.SpriteMaterial({
          map: circuitSkin(T, 64, 64, (c) => {
            c.fillStyle = colour;
            c.beginPath();
            c.arc(32, 32, 28, 0, 7);
            c.fill();
            c.strokeStyle = "#fff";
            c.lineWidth = 4;
            c.stroke();
            c.fillStyle = "#fff";
            c.fillRect(14, 27, 36, 10);
            if (sign > 0) c.fillRect(27, 14, 10, 36);
          }),
          depthTest: false,
          transparent: true,
        }),
      skins = [mark(1, "#d8413a"), mark(-1, "#2f6fd0")],
      pool = [[], []],
      used = [0, 0],
      // put a mark at a spot: sign +1 or −1 (marks are taken from a pool and made as they are needed)
      put = (sign, x, y, z) => {
        const k = sign > 0 ? 0 : 1;
        if (used[k] === pool[k].length) {
          const sp = new T.Sprite(skins[k]);
          sp.scale.setScalar(0.3);
          sp.renderOrder = 6;
          scene.add(sp);
          pool[k].push(sp);
        }
        const sp = pool[k][used[k]++];
        sp.visible = true;
        sp.position.set(x, y, z);
      };

    const middle = (k) => [HOOKS[k] + Math.sin(swing[k]) * STRING, HOOK_Y - Math.cos(swing[k]) * STRING],
      // where each balloon is, how many extra electron marks it has, and which way its rubbed patch faces
      balloons = () => {
        if (two)
          return [
            { at: middle(0), extra: n, face: 0 },
            { at: middle(1), extra: both ? n : 0, face: Math.PI },
          ];
        const f = Math.max(0, Math.min(1, (spot[0] - 0.2) / 2));
        return [{ at: spot, extra: n, face: (Math.PI * (225 + 135 * f)) / 180 }];
      },
      patch = (b) => [b.at[0] + Math.cos(b.face) * 0.55, b.at[1] + Math.sin(b.face) * 0.55],
      atWall = () => !two && spot[0] > WALL - R - 0.06;
    // how far the strings lean. Two charged balloons push apart until the pull of the Earth balances the push, which
    // fades with the square of the distance (Coulomb's rule); a charged one and a neutral one lean together.
    const lean = () => {
      const q = both ? n * n : 0;
      if (!q)
        return n
          ? [1, -1].map((s) => s * Math.min(Math.asin(((HOOKS[1] - HOOKS[0]) / 2 - R) / STRING), 0.04 * n))
          : [0, 0];
      let lo = 0,
        hi = 1;
      for (let k = 0; k < 30; k++) {
        const mid = (lo + hi) / 2;
        if (Math.tan(mid) * (HOOKS[1] - HOOKS[0] + 2 * STRING * Math.sin(mid)) ** 2 < 0.19 * q) lo = mid;
        else hi = mid;
      }
      return [-lo, lo];
    };

    const draw = () => {
      const list = balloons(),
        up = new T.Vector3(0, 1, 0),
        one = new T.Vector3(1, 1, 1),
        m = new T.Matrix4(),
        q = new T.Quaternion(),
        ends = strings.geometry.attributes.position;
      used[0] = used[1] = 0;
      for (const sp of [...pool[0], ...pool[1]]) sp.visible = false;
      // the balloons
      [first, second].forEach((g, k) => {
        const b = list[k];
        g.visible = !!b;
        if (!b) return;
        g.position.set(b.at[0], b.at[1], 0);
        g.rotation.z = two ? Math.PI + swing[k] : 0;
        if (two) {
          ends.setXYZ(k * 2, HOOKS[k], HOOK_Y, 0);
          ends.setXYZ(k * 2 + 1, b.at[0] - Math.sin(swing[k]) * R * 1.2, b.at[1] + Math.cos(swing[k]) * R * 1.2, 0);
        }
        // equal + and − marks that cancel; a charged neighbour pushes a neutral balloon's electrons to its far side
        const other = list[1 - k],
          shove = other && other.extra && !b.extra ? Math.sign(b.at[0] - other.at[0]) * 0.07 : 0;
        for (const y of PAIRS) {
          put(1, b.at[0] - 0.15, b.at[1] + y, 0.9);
          put(-1, b.at[0] + 0.15 + shove, b.at[1] + y, 0.9);
        }
        // the extra electrons stay on the patch that was rubbed (rubber is an insulator)
        for (let j = 0; j < b.extra; j++) {
          const w = b.face + (j - (b.extra - 1) / 2) * 0.55;
          put(-1, b.at[0] + Math.cos(w) * 0.55, b.at[1] + Math.sin(w) * 0.62, 0.9);
        }
      });
      ends.needsUpdate = true;
      strings.visible = rail.visible = secondName.visible = two;
      child.visible = hairName.visible = !two;
      firstName.position.set(list[0].at[0], list[0].at[1] + (two ? -1.25 : 1.2), 0);
      firstName.userData.set(!two ? "Balloon" : n ? "Rubbed" : "Not rubbed");
      if (two) {
        secondName.position.set(list[1].at[0], list[1].at[1] - 1.7, 0);
        secondName.userData.set(list[1].extra ? "Rubbed" : "Not rubbed");
      }
      // the hair: 6 pairs of marks; the electron of a pair is gone once rubbing has moved it
      for (let k = 0; k < MOST && !two; k++) {
        const w = ((25 + k * 20) * Math.PI) / 180,
          [cx, cy] = [Math.cos(w), Math.sin(w)];
        put(1, HEAD[0] + cx * 1.15, HEAD[1] + cy * 1.15, 0.6);
        if (k >= n) put(-1, HEAD[0] + cx * 1.47, HEAD[1] + cy * 1.47, 0.6);
      }
      // the wall: neutral. Near a charged balloon, the wall's electrons are pushed a tiny way back (drawn much bigger)
      for (let k = 0; k < 5; k++) {
        const y = -0.9 + k,
          back = list.reduce((sum, b) => {
            const [bx, by] = patch(b);
            return sum + (0.1 * b.extra) / Math.max(0.2, (WALL + 0.4 - bx) ** 2 + (y - by) ** 2);
          }, 0);
        put(1, WALL + 0.2, y, 0.2);
        put(-1, WALL + 0.5 + 0.28 * Math.min(1, back), y, 0.2);
      }
      // every strand of hair
      roots.forEach(({ at, out, down }, i) => {
        const [bx, by] = list[0].at,
          to = [bx - at[0], by - at[1], -at[2]],
          far = Math.hypot(...to),
          pull = Math.min(3, (0.2 * n * list[0].extra) / Math.max(0.25, far - R) ** 2) / far,
          v = new T.Vector3(
            down[0] + out[0] * (0.35 + 0.2 * n) + to[0] * pull,
            down[1] + out[1] * (0.35 + 0.2 * n) + to[1] * pull,
            out[2] * (0.5 + 0.2 * n) + to[2] * pull,
          ).normalize();
        hair.setMatrixAt(i, m.compose(new T.Vector3(...at), q.setFromUnitVectors(up, v), one));
      });
      hair.instanceMatrix.needsUpdate = true;

      // the field of the charges that are out of balance: the hair's missing electrons and the balloons' extra ones
      if (lines) {
        scene.remove(lines);
        lines.traverse((o) => (o.geometry?.dispose(), o.material?.dispose()));
        lines = null;
      }
      if (field && n) {
        const lumps = (two ? [] : [40, 75, 110]).map((deg) => {
          const w = (deg * Math.PI) / 180;
          return [HEAD[0] + Math.cos(w) * 1.25, HEAD[1] + Math.sin(w) * 1.25, 0, n / 3];
        });
        for (const b of list) if (b.extra) lumps.push([...patch(b), 0, -b.extra]);
        const E = magPoles(lumps),
          close = (x, y, r) =>
            lumps.find(([lx, ly, , lq]) => lq > 0 === r > 0 && Math.hypot(x - lx, y - ly) < Math.abs(r)),
          away = (x, y) =>
            x < -4 || x > 4.2 || y < -2 || y > 4.5 || lumps.some(([lx, ly]) => Math.hypot(x - lx, y - ly) < 0.14),
          traced = [];
        for (const [lx, ly, , lq] of lumps) {
          const count = 1 + Math.round(Math.abs(lq) * (lq > 0 ? 1.2 : 0.8));
          for (let j = 0; j < count; j++) {
            const w = ((j + 0.5) / count) * 2 * Math.PI,
              line = magTrace(E, [lx + Math.cos(w) * 0.2, ly + Math.sin(w) * 0.2, 0], 0.06, away);
            // a line that ends on a − lump but began on a + lump is already drawn from that + lump
            if (lq > 0 || !close(line.pts[0][0], line.pts[0][1], 0.3)) traced.push(line);
          }
        }
        lines = magDraw(T, traced, 0xffe36b, 0.022, 1.2);
        lines.traverse((o) => {
          if (o.material) o.material.depthTest = false;
          o.renderOrder = 4;
        });
        scene.add(lines);
      }
    };

    const tell = () => {
      const rule =
          " The + and − marks are a picture. Each stands for a huge number of charges, and a + beside a − cancel. Rubbing does not make charge. It only moves electrons (−). The protons (+) stay where they are.",
        said = !n
          ? atWall()
            ? "This balloon has not been rubbed. It holds as many − as + charges, so it is neutral. It does not stick to the wall. It drops."
            : two
              ? "Neither balloon has been rubbed. Both are neutral, so they hang straight down. Slide the slider, or go back and rub."
              : "Nothing has been rubbed yet. The hair and the balloon each hold as many − as + charges, so they are neutral and nothing pulls. Drag the balloon to and fro over the hair to rub."
          : two
            ? both
              ? `Two balloons hang side by side, away from the child. Both were rubbed on hair, so both gained electrons and both have extra − charge. Like charges push apart: the balloons swing away from each other${n < 3 ? ", only a little with so few electrons" : ""}.`
              : "Only the yellow balloon was rubbed. The green one is neutral, yet they pull together: the yellow balloon's extra − pushes the green one's electrons to the far side, so its + is a little nearer and is pulled more than its − is pushed."
            : atWall()
              ? "The balloon sticks to the wall. The wall was never rubbed: it is still neutral. The balloon's extra − pushes the wall's electrons a tiny way back, so the wall's + is a little nearer. The pull on the near + beats the push on the − further off."
              : `Rubbing has moved ${n} electron ${n > 1 ? "marks" : "mark"} from the hair to the balloon. The balloon gained electrons, so it has extra − charge. The hair lost them, so it has extra + charge. Unlike charges pull: the hair rises towards the balloon, more the nearer it is. Every hair is +, like its neighbours, so the hairs push apart.`;
      S.say(
        said +
          rule +
          (field
            ? n
              ? " The yellow lines are a picture of the electric field: the way a small + charge would be pushed, away from + and towards −. Only the charges that are out of balance are counted."
              : " There are no field lines to draw: nothing is out of balance."
            : ""),
      );
    };
    const change = () => {
      dirty = true;
      tell();
    };
    // the child moves the balloon: kept out of the wall, the head and the shoulders; sliding on the hair rubs
    const move = (x, y) => {
      let nx = Math.max(-3.7, Math.min(WALL - R, x)),
        ny = Math.max(LOW, Math.min(3.5, y));
      for (const [cx, cy, r] of [
        [HEAD[0], HEAD[1], 1 + R],
        [HEAD[0], -1.8, 1.3 + R],
      ]) {
        const d = Math.hypot(nx - cx, ny - cy) || 1;
        if (d < r) [nx, ny] = [cx + ((nx - cx) / d) * r, cy + ((ny - cy) / d) * r];
      }
      if (ny > HEAD[1] && Math.hypot(nx - HEAD[0], ny - HEAD[1]) < 1 + R + 0.12) {
        rubbed += Math.hypot(nx - spot[0], ny - spot[1]);
        if (rubbed > 1.8 && n < MOST) {
          rubbed = 0;
          slider.set(n + 1);
        }
      }
      spot = [nx, ny];
      change();
    };
    const held = staticDrag(S, () => !two && spot, 1.15, move);

    slider = S.slider("Electrons moved by rubbing", [0, MOST, 2, 1], "", (v) => {
      n = v;
      change();
    });
    S.buttons([
      [
        "Near the hair",
        () => {
          spot = [...NEAR_HAIR];
          change();
        },
      ],
      [
        "To the wall",
        () => {
          spot = [WALL - R, 1.7];
          change();
        },
      ],
    ]);
    const also = S.toggle("Second balloon rubbed too", true, (v) => {
      both = v;
      change();
    });
    S.toggle("Two balloons on strings", false, (v) => {
      two = v;
      also.hidden = !v;
      swing = [0, 0];
      change();
    });
    S.toggle("Show the field lines", false, (v) => {
      field = v;
      change();
    });
    S.frame((dt) => {
      if (two) {
        const goal = lean();
        swing.forEach((a, k) => {
          if (Math.abs(goal[k] - a) < 0.002) return;
          swing[k] = S.calm ? goal[k] : a + (goal[k] - a) * Math.min(1, dt * 4);
          dirty = true;
        });
      } else if (atWall() && !n && !held() && spot[1] > LOW) {
        spot[1] = S.calm ? LOW : Math.max(LOW, spot[1] - dt * 3.5);
        dirty = true;
      }
      if (dirty) draw();
      dirty = false;
    });
  },
};
