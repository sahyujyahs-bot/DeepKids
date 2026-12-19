/* 3D scenes about magnets (list: app/content/3d_sims/batch06.md), and the magnet field engine that every magnet scene
   shares. Engine and the way a scene is written: 12-sim-engine.js.
   A field is a function B(x, y, z) -> [bx, by, bz]. Make one with magPoles (a bar magnet) or magCurrents (pieces of wire
   that carry a current; magLoop gives the pieces of one round turn). Then: magTrace follows a field into a field line,
   magDraw draws lines as thin tubes with arrowheads, magNeedles makes compass needles that turn to a field, magAlong
   walks along any bent line, magArrowheads is a set of small cones, and magDrag lets the child slide a thing over the
   table without turning the view. */

// the field of magnet poles: each pole is [x, y, z, strength], a north pole + and a south pole −. The field points away
// from north poles and towards south poles, and fades with the square of the distance from each pole. Outside a bar
// magnet this is its true field (poles spread over the two end faces); it is not the field inside the metal.
const magPoles = (poles) => (x, y, z) => {
  let bx = 0,
    by = 0,
    bz = 0;
  for (const [px, py, pz, q] of poles) {
    const dx = x - px,
      dy = y - py,
      dz = z - pz,
      d2 = dx * dx + dy * dy + dz * dz + 1e-9,
      k = q / (d2 * Math.sqrt(d2));
    bx += k * dx;
    by += k * dy;
    bz += k * dz;
  }
  return [bx, by, bz];
};
// the field of currents (the Biot-Savart law): each piece is [x, y, z, lx, ly, lz, current], a short bit of wire at
// (x, y, z) that runs along (lx, ly, lz). Every piece adds current × (l × r) / r³, where r runs from the piece to the
// spot. The answer is in units where μ0/4π = 1: with lengths in centimetres and current in amperes, × 0.01 gives millitesla.
const magCurrents = (pieces) => (x, y, z) => {
  let bx = 0,
    by = 0,
    bz = 0;
  for (const [px, py, pz, lx, ly, lz, i] of pieces) {
    const dx = x - px,
      dy = y - py,
      dz = z - pz,
      d2 = dx * dx + dy * dy + dz * dz + 1e-9,
      k = i / (d2 * Math.sqrt(d2));
    bx += k * (ly * dz - lz * dy);
    by += k * (lz * dx - lx * dz);
    bz += k * (lx * dy - ly * dx);
  }
  return [bx, by, bz];
};
// one round turn of wire as n pieces for magCurrents: centre, the direction of its axis (length 1), radius, current.
// A current of + goes round the axis the way the fingers of a right hand curl when the thumb points along the axis,
// so the field inside the turn points along the axis (the right-hand rule).
const magLoop = ([cx, cy, cz], [ax, ay, az], r, i, n = 16) => {
  const h = Math.abs(ax) < 0.9 ? [1, 0, 0] : [0, 1, 0],
    u0 = [ay * h[2] - az * h[1], az * h[0] - ax * h[2], ax * h[1] - ay * h[0]],
    ul = Math.hypot(...u0),
    u = u0.map((c) => c / ul),
    v = [ay * u[2] - az * u[1], az * u[0] - ax * u[2], ax * u[1] - ay * u[0]], // axis × u, so that u × v = axis
    w = (2 * Math.PI) / n,
    pieces = [];
  for (let k = 0; k < n; k++) {
    const c = Math.cos((k + 0.5) * w) * r,
      s = Math.sin((k + 0.5) * w) * r;
    pieces.push([
      cx + c * u[0] + s * v[0],
      cy + c * u[1] + s * v[1],
      cz + c * u[2] + s * v[2],
      (c * v[0] - s * u[0]) * w,
      (c * v[1] - s * u[1]) * w,
      (c * v[2] - s * u[2]) * w,
      i,
    ]);
  }
  return pieces;
};
// a field line through `start`: small steps of length ds along the field (each step uses the direction half a step
// ahead, which keeps curved lines true), forwards and then backwards, until out(x, y, z) says stop or the line comes
// back to its start. Gives { pts, closed }, the points in the order the field points.
function magTrace(B, start, ds, out, most = 900) {
  const walk = (way) => {
    const pts = [];
    let [x, y, z] = start;
    for (let n = 0; n < most; n++) {
      const a = B(x, y, z),
        al = Math.hypot(...a);
      if (!al) break;
      const h = (way * ds) / 2 / al,
        m = B(x + a[0] * h, y + a[1] * h, z + a[2] * h),
        ml = Math.hypot(...m);
      if (!ml) break;
      x += (m[0] / ml) * ds * way;
      y += (m[1] / ml) * ds * way;
      z += (m[2] / ml) * ds * way;
      pts.push([x, y, z]);
      if (out(x, y, z)) break;
      if (n > 3 && Math.hypot(x - start[0], y - start[1], z - start[2]) < ds) return { pts, closed: true };
    }
    return { pts, closed: false };
  };
  const on = walk(1);
  if (on.closed) return { pts: [start, ...on.pts], closed: true };
  return { pts: [...walk(-1).pts.reverse(), start, ...on.pts], closed: false };
}
// walking along a bent line of points: .length, and .at(d) gives [the spot d along the line, the direction there]
const magAlong = (pts) => {
  const far = [0];
  for (let i = 1; i < pts.length; i++)
    far.push(far[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]));
  return {
    length: far[far.length - 1],
    at(d) {
      let i = 1;
      while (i < pts.length - 1 && far[i] < d) i++;
      const a = pts[i - 1],
        b = pts[i],
        l = far[i] - far[i - 1] || 1,
        f = (d - far[i - 1]) / l;
      return [a.map((c, k) => c + (b[k] - c) * f), a.map((c, k) => (b[k] - c) / l)];
    },
  };
};
// n small cones to show a direction: .put(k, spot, direction) places cone k, .done() shows the change
function magArrowheads(T, n, size, colour) {
  const cone = new T.ConeGeometry(size * 0.42, size, 10),
    mesh = new T.InstancedMesh(cone, new T.MeshBasicMaterial({ color: colour }), n),
    up = new T.Vector3(0, 1, 0),
    one = new T.Vector3(1, 1, 1),
    m = new T.Matrix4(),
    q = new T.Quaternion();
  return {
    mesh,
    put(k, [x, y, z], [dx, dy, dz]) {
      q.setFromUnitVectors(up, new T.Vector3(dx, dy, dz).normalize());
      mesh.setMatrixAt(k, m.compose(new T.Vector3(x, y, z), q, one));
    },
    done: () => (mesh.instanceMatrix.needsUpdate = true),
  };
}
// field lines (from magTrace) drawn as thin tubes of radius r, with an arrowhead about every `gap` along each line
// that points the way the field points
function magDraw(T, lines, colour, r, gap) {
  const g = new T.Group(),
    mat = new T.MeshBasicMaterial({ color: colour }),
    spots = [];
  for (const { pts, closed } of lines) {
    if (pts.length < 3) continue;
    const thin = pts.filter((p, i) => i % 3 === 0 || (!closed && i === pts.length - 1)),
      curve = new T.CatmullRomCurve3(
        thin.map((p) => new T.Vector3(...p)),
        closed,
      ),
      line = magAlong(closed ? [...pts, pts[0]] : pts),
      n = Math.max(1, Math.round(line.length / gap));
    g.add(new T.Mesh(new T.TubeGeometry(curve, thin.length * 2, r, 5, closed), mat));
    for (let k = 0; k < n; k++) spots.push(line.at(((k + 0.5) / n) * line.length));
  }
  const heads = magArrowheads(T, spots.length, r * 9, colour);
  spots.forEach(([p, d], k) => heads.put(k, p, d));
  g.add(heads.mesh);
  return g;
}
// compass needles, one at each of `spots` ([x, y, z]; a spot may be moved later). .aim(B) turns every needle to the
// field B at its spot; where there is no field a needle stays as it was. The pointed red end is the north-seeking end,
// the blunt pale end the south-seeking end, so the shape tells the ends apart as well as the colour.
function magNeedles(T, spots, size) {
  const tipShape = new T.ConeGeometry(size * 0.17, size * 0.58, 12),
    tailShape = new T.CylinderGeometry(size * 0.08, size * 0.08, size * 0.42, 10);
  tipShape.rotateZ(-Math.PI / 2).translate(size * 0.21, 0, 0);
  tailShape.rotateZ(-Math.PI / 2).translate(-size * 0.29, 0, 0);
  const tip = new T.InstancedMesh(tipShape, new T.MeshStandardMaterial({ color: 0xff4b3e }), spots.length),
    tail = new T.InstancedMesh(tailShape, new T.MeshStandardMaterial({ color: 0xe8ecf5 }), spots.length),
    group = new T.Group(),
    along = new T.Vector3(1, 0, 0),
    one = new T.Vector3(1, 1, 1),
    m = new T.Matrix4(),
    q = new T.Quaternion(),
    way = spots.map(() => [1, 0, 0]);
  group.add(tip, tail);
  return {
    group,
    aim(B) {
      spots.forEach((p, k) => {
        const b = B(...p),
          l = Math.hypot(...b);
        if (l > 1e-9) way[k] = b.map((c) => c / l);
        q.setFromUnitVectors(along, new T.Vector3(...way[k]));
        m.compose(new T.Vector3(...p), q, one);
        tip.setMatrixAt(k, m);
        tail.setMatrixAt(k, m);
      });
      tip.instanceMatrix.needsUpdate = tail.instanceMatrix.needsUpdate = true;
    },
  };
}
// the child drags a thing over the table (the flat plane y = 0): a touch within `reach` of spot ([x, y, z], read
// afresh at each touch) takes hold, move(x, z) is called as the finger goes, and the view does not turn meanwhile
function magDrag(S, spot, reach, move) {
  const cv = S.gl.domElement,
    ray = new S.T.Raycaster(),
    table = new S.T.Plane(new S.T.Vector3(0, 1, 0), 0),
    hit = new S.T.Vector3();
  let held = false;
  const touch = (e) => {
    const r = cv.getBoundingClientRect();
    ray.setFromCamera(
      new S.T.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2),
      S.camera,
    );
    return ray.ray.intersectPlane(table, hit);
  };
  const drop = () => {
    held = false;
    S.orbit.enabled = true;
  };
  // heard before the engine's own listener (capture), so that the view stays still while the thing is held
  cv.addEventListener(
    "pointerdown",
    (e) => {
      if (!touch(e) || Math.hypot(hit.x - spot[0], hit.z - spot[2]) > reach) return;
      held = true;
      S.orbit.enabled = false;
      cv.setPointerCapture(e.pointerId);
    },
    true,
  );
  cv.addEventListener("pointermove", (e) => held && touch(e) && move(hit.x, hit.z));
  cv.addEventListener("pointerup", drop);
  cv.addEventListener("pointercancel", drop);
}
// a traced line seen in a mirror across the table's middle line (z to −z). A field that is the same all the way
// round the x axis has the same lines on both sides, pointing the same way.
const magMirror = ({ pts, closed }) => ({ pts: pts.map(([x, y, z]) => [x, y, -z]), closed });

SIMS["magnet-field"] = {
  title: "The field round a bar magnet",
  run(S) {
    const { T, scene, camera } = S,
      HALF = 2, // half the magnet's length
      THICK = 0.35, // half its thickness
      WIDE = 6.4, // how far the picture reaches, left and right
      DEEP = 4.6, // and front and back
      poles = [];
    for (const z of [-0.2, 0, 0.2]) poles.push([HALF - 0.3, 0, z, 1 / 3], [0.3 - HALF, 0, z, -1 / 3]);
    const own = magPoles(poles); // the field as the magnet carries it: north end towards +x
    let turn = 0, // how far the magnet has been turned round on the table (radians)
      goal = 0,
      flips = 0;
    // the field on the table: the magnet's own field, turned round with the magnet
    const field = (x, y, z) => {
      const c = Math.cos(turn),
        s = Math.sin(turn),
        [bx, by, bz] = own(x * c - z * s, y, x * s + z * c);
      return [bx * c + bz * s, by, bz * c - bx * s];
    };
    S.orbit.target.set(0, 0, 0.3);
    camera.position.set(0, 11.5, 8.2);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 26;

    // the magnet: north half red, south half blue, and the letters N and S ride on it
    const bar = new T.Group(),
      half = (x, colour) => {
        const b = new T.Mesh(
          new T.BoxGeometry(HALF, THICK * 2, THICK * 2),
          new T.MeshStandardMaterial({ color: colour, roughness: 0.5 }),
        );
        b.position.x = x;
        bar.add(b);
      };
    half(HALF / 2, 0xd8413a);
    half(-HALF / 2, 0x2f6fd0);
    bar.add(S.label("N", [HALF / 2, 1, 0], 1.3), S.label("S", [-HALF / 2, 1, 0], 1.3));
    scene.add(bar);

    // field lines on the table. They are traced once and fixed to the magnet, because the field turns with it.
    const out = (x, y, z) => (Math.abs(x) < HALF && Math.abs(z) < THICK) || Math.abs(x) > WIDE || Math.abs(z) > DEEP,
      side = [0.7, 1.05, 1.5, 2.1, 2.9, 3.9]
        .map((z) => [0, 0, z])
        .concat([
          [HALF + 0.12, 0, 0.24],
          [-HALF - 0.12, 0, 0.24],
        ])
        .map((p) => magTrace(own, p, 0.06, out)),
      ends = [HALF + 0.12, -HALF - 0.12].map((x) => magTrace(own, [x, 0, 0], 0.06, out)),
      flat = magDraw(T, [...side, ...side.map(magMirror), ...ends], 0xdfe8ff, 0.028, 1.7),
      round = new T.Group();
    // the same lines in two more sheets through the magnet, to show that the field is all round it
    for (const a of [60, 120]) {
      const sheet = flat.clone();
      sheet.rotation.x = (a * Math.PI) / 180;
      round.add(sheet);
    }
    bar.add(flat, round);

    // a grid of small compass needles on the table, and one big compass to drag
    const grid = [];
    for (let x = -5.6; x < 5.7; x += 1.4)
      for (let z = -3.6; z < 3.7; z += 1.2) if (Math.abs(x) > 2.5 || Math.abs(z) > 0.8) grid.push([x, 0, z]);
    const small = magNeedles(T, grid, 0.62),
      spot = [0, 0, 0],
      big = magNeedles(T, [spot], 1.15),
      box = new T.Group(),
      rim = new T.Mesh(new T.TorusGeometry(0.72, 0.06, 8, 40), new T.MeshStandardMaterial({ color: 0xf2c14e })),
      glass = new T.Mesh(
        new T.CylinderGeometry(0.72, 0.72, 0.05, 40),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.18 }),
      ),
      dragMe = S.label("Drag me", [0, 1.1, 0], 0.8);
    rim.rotation.x = Math.PI / 2;
    glass.position.y = -0.14;
    box.add(rim, glass, dragMe);
    scene.add(small.group, big.group, box);

    const tell = () => {
      const c = Math.cos(turn),
        s = Math.sin(turn),
        lx = spot[0] * c - spot[2] * s,
        lz = spot[0] * s + spot[2] * c,
        toN = Math.hypot(lx - HALF, lz),
        toS = Math.hypot(lx + HALF, lz),
        where =
          Math.abs(toN - toS) < 1.2
            ? "Beside the middle of the magnet, your compass needle lies along the magnet, pointing from N towards S."
            : toN < toS
              ? "Your compass is nearer the N pole: its pointed red end is pushed away from N."
              : "Your compass is nearer the S pole: its pointed red end is pulled towards S.";
      S.say(
        `${flips ? "You turned the magnet round, and every needle swung round with it. " : ""}${where} Each line shows the way a compass needle points: out of the N (north) pole, round, and into the S (south) pole. Lines never cross, and they crowd together near the poles, where the field is strong. The lines are only a way of drawing. The field fills all the space round the magnet, with no gaps. (The Earth's own weak field is left out here.)`,
      );
    };
    const aim = () => {
      small.aim(field);
      big.aim(field);
    };
    // the big compass goes where it is put, but stays in the picture and off the magnet
    const place = (x, z) => {
      const c = Math.cos(turn),
        s = Math.sin(turn);
      if (Math.abs(x * c - z * s) < HALF + 0.75 && Math.abs(x * s + z * c) < THICK + 0.75) return;
      spot[0] = Math.max(-WIDE + 0.6, Math.min(WIDE - 0.6, x));
      spot[2] = Math.max(-DEEP + 0.5, Math.min(DEEP - 0.5, z));
      box.position.set(spot[0], 0, spot[2]);
      aim();
      tell();
    };
    magDrag(S, spot, 1.1, (x, z) => {
      dragMe.visible = false;
      place(x, z);
    });
    S.slider("Walk the compass round", [0, 360, 35, 1], "°", (v) => {
      const a = (v * Math.PI) / 180;
      place(Math.cos(a) * 3.9, -Math.sin(a) * 2.5);
    });
    S.buttons([
      [
        "Flip the magnet",
        () => {
          goal += Math.PI;
          flips++;
          if (S.calm) bar.rotation.y = turn = goal;
          aim();
          tell();
        },
      ],
    ]);
    S.toggle("Field lines", true, (on) => {
      flat.visible = on;
    });
    S.toggle("Small compasses", true, (on) => {
      small.group.visible = on;
    });
    S.toggle("Lines all round the magnet", false, (on) => {
      round.visible = on;
    });
    S.frame((dt) => {
      if (turn >= goal) return;
      bar.rotation.y = turn = Math.min(goal, turn + dt * 3.5);
      aim();
      if (turn === goal) tell();
    });
  },
};

SIMS["coil-magnet"] = {
  title: "A coil of wire becomes a magnet",
  run(S) {
    // one step in this picture is one centimetre, so the fields come out in real millitesla (mT)
    const { T, scene, camera } = S,
      LEN = 6, // length of the coil
      R = 1.2, // radius of the coil
      FRONT = 6, // how far in front of the coil the cell lies
      EARTH = 0.04, // the level part of the Earth's field in most of India, in mT; north is away from the child (−z)
      WIDE = 7.4,
      DEEP = 5;
    let turns = 10,
      amps = 2,
      on = true,
      flow = 1, // +1: the cell's + end is on the left, so the current goes through the coil from left to right
      swaps = 0,
      numbers = false,
      cur = 0, // the current in the coil at this moment, with its direction (+ or −)
      coil = () => [0, 0, 0], // the coil's field for 1 A, in mT
      wire = null,
      path = null, // the whole wire, from the cell's left end round to its right end, to walk along (magAlong)
      heads = null, // arrowheads that show the current in the wire
      lines = null,
      drawn = "",
      slide = 0;
    S.orbit.target.set(0, 0, 0.9);
    camera.position.set(0, 13.5, 11);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 40;
    const field = (x, y, z) => {
      const [bx, by, bz] = coil(x, y, z);
      return [bx * cur, by * cur, bz * cur - EARTH];
    };

    // the cell in front of the coil: a bump marks its + end, and the labels + and − move with it
    const cell = new T.Group(),
      body = new T.Mesh(
        new T.CylinderGeometry(0.45, 0.45, 1.8, 24),
        new T.MeshStandardMaterial({ color: 0x3aa76d, roughness: 0.6 }),
      ),
      bump = new T.Mesh(
        new T.CylinderGeometry(0.17, 0.17, 0.25, 16),
        new T.MeshStandardMaterial({ color: 0xd9dde6, roughness: 0.4 }),
      ),
      plus = S.label("+", [0, 0, 0], 1.2),
      minus = S.label("−", [0, 0, 0], 1.2),
      north = S.label("N", [0, 0, 0], 1.5),
      south = S.label("S", [0, 0, 0], 1.5);
    body.rotation.z = bump.rotation.z = Math.PI / 2;
    cell.position.z = FRONT;
    cell.add(body, bump);
    scene.add(cell);
    // which way is north on the table
    scene.add(new T.ArrowHelper(new T.Vector3(0, 0, -1), new T.Vector3(4.6, 0, 6.9), 1.7, 0xffffff, 0.6, 0.4));
    S.label("North", [6.3, 0, 6.1], 0.85);

    const grid = [];
    for (let x = -6; x < 6.1; x += 2) for (let z = -4; z < 4.1; z += 2) grid.push([x, 0, z]);
    const needles = magNeedles(T, grid, 1.05);
    scene.add(needles.group);

    // wind the coil again with the number of turns chosen: the turns for the field, and the wire to look at
    const wind = () => {
      const pieces = [];
      for (let k = 0; k < turns; k++)
        pieces.push(...magLoop([-LEN / 2 + (LEN * (k + 0.5)) / turns, 0, 0], [1, 0, 0], R, 0.01));
      coil = magCurrents(pieces);
      // the wire goes round the same way as the turns above: going from left to right, it turns from y towards z
      const pts = [
        [-0.9, 0, FRONT],
        [-LEN / 2, 0, FRONT],
        [-LEN / 2, 0, (FRONT + R) / 2],
      ];
      for (let i = 0; i <= turns * 20; i++) {
        const a = Math.PI / 2 + (i / 20) * 2 * Math.PI;
        pts.push([-LEN / 2 + (LEN * i) / (turns * 20), R * Math.cos(a), R * Math.sin(a)]);
      }
      pts.push([LEN / 2, 0, (FRONT + R) / 2], [LEN / 2, 0, FRONT], [0.9, 0, FRONT]);
      if (wire) {
        scene.remove(wire, heads.mesh);
        wire.geometry.dispose();
        wire.material.dispose();
        heads.mesh.geometry.dispose();
        heads.mesh.material.dispose();
      }
      wire = new T.Mesh(
        new T.TubeGeometry(new T.CatmullRomCurve3(pts.map((p) => new T.Vector3(...p))), pts.length * 2, 0.09, 6),
        new T.MeshStandardMaterial({ color: 0xc8743a, roughness: 0.45, metalness: 0.3 }),
      );
      path = magAlong(pts);
      heads = magArrowheads(T, Math.round(path.length / 3), 0.4, 0xffd23f);
      scene.add(wire, heads.mesh);
      drawn = "";
    };
    // the arrowheads on the wire point the way the current goes, from the cell's + end round to its − end
    const arrows = () => {
      const n = heads.mesh.count,
        way = Math.sign(cur);
      heads.mesh.visible = way !== 0;
      for (let k = 0; k < n; k++) {
        const [p, d] = path.at((((((k + slide) / n) % 1) + 1) % 1) * path.length);
        heads.put(
          k,
          p,
          d.map((c) => c * way),
        );
      }
      heads.done();
    };
    const tell = () => {
      const middle = Math.abs(coil(0, 0, 0)[0] * amps),
        sums = numbers
          ? ` ${turns} turns × ${amps} A = ${+(turns * amps).toFixed(1)}. In the middle of the coil the field is about ${middle.toFixed(2)} mT, about ${Math.round(middle / EARTH)} times the Earth's field in India (${EARTH} mT).`
          : "";
      S.say(
        on && amps
          ? `${swaps ? "You turned the cell round, so N and S have swapped ends. " : ""}A current goes from the cell's + end, round the coil, to its − end (the yellow arrowheads). The coil is now a magnet with a field like a bar magnet's: a north pole N at one end and a south pole S at the other. Curl the fingers of your right hand the way the current goes round the coil: your thumb points to N. More turns or more current make the field stronger: more lines are drawn, and needles further away turn. Far from the coil the Earth's own weak field wins, and the needles there still point north.${sums} The lines are only a drawing of the coil's field. They are loops that go through the inside of the coil too. A real coil gets hot, so it is joined to a small cell for a few seconds only.`
          : "No current flows, so the coil's field is gone. Every needle has swung back to point north, pulled only by the Earth's own field. A coil is a magnet that can be switched off.",
      );
    };
    // draw everything again for the current as it is now
    const show = () => {
      const way = Math.sign(cur),
        // more turns × current means a stronger field, drawn as more lines
        n = Math.min(9, Math.ceil((turns * Math.abs(cur)) / 8 - 0.01)),
        key = `${turns} ${n} ${way}`;
      if (key !== drawn) {
        drawn = key;
        if (lines) {
          scene.remove(lines);
          lines.traverse((o) => {
            o.geometry?.dispose();
            o.material?.dispose();
          });
          lines = null;
        }
        if (n > 0) {
          const B = (x, y, z) => coil(x, y, z).map((b) => b * way),
            out = (x, y, z) => Math.abs(x) > WIDE || Math.abs(z) > DEEP,
            side = [];
          for (let k = 0; k < n; k++) side.push(magTrace(B, [0, 0, (R * (k + 0.5)) / n], 0.12, out));
          lines = magDraw(T, [magTrace(B, [0, 0, 0], 0.12, out), ...side, ...side.map(magMirror)], 0xdfe8ff, 0.05, 3.2);
          scene.add(lines);
        }
      }
      needles.aim(field);
      arrows();
      north.visible = south.visible = way !== 0;
      north.position.set(way * (LEN / 2 + 1.1), 2.2, 0);
      south.position.set(-way * (LEN / 2 + 1.1), 2.2, 0);
      bump.position.x = -flow * 1.02;
      plus.position.set(-flow * 1.7, 0.9, FRONT);
      minus.position.set(flow * 1.7, 0.9, FRONT);
    };
    // a control was moved: for a child who asked for less motion the change is at once, otherwise the frames ease it in
    const change = () => {
      if (S.calm) cur = on ? flow * amps : 0;
      show();
      tell();
    };
    S.slider("Turns of wire", [4, 24, 10, 1], "", (v) => {
      turns = v;
      wind();
      change();
    });
    S.slider("Current", [0, 3, 2, 0.1], " A", (v) => {
      amps = v;
      change();
    });
    S.buttons([
      [
        "Reverse the current",
        () => {
          flow = -flow;
          swaps++;
          change();
        },
      ],
    ]);
    S.toggle("Current on", true, (v) => {
      on = v;
      change();
    });
    S.toggle("Numbers", false, (v) => {
      numbers = v;
      tell();
    });
    S.frame((dt) => {
      if (S.calm) return;
      const want = on ? flow * amps : 0;
      cur += Math.max(-dt * 9, Math.min(dt * 9, want - cur));
      slide += dt * cur * 0.35;
      show();
    });
  },
};
