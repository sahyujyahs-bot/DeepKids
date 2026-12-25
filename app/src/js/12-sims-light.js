/* 3D scenes about light (list: app/content/3d_sims/MASTER.md, batch 6). Engine and the way a scene is written: 12-sim-engine.js
   The ray bench: the first part of this file is the ray maths and the drawing of rays, written to be reused by the later
   light scenes. A ray is a spot [x, y] and a direction [dx, dy] of length 1, laid flat on a dark bench (the x-y plane). */
const rayDot = (a, b) => a[0] * b[0] + a[1] * b[1];
// the direction after bouncing off a surface whose normal (the line standing up from it) is n; both of length 1
const rayReflect = (d, n) => {
  const k = 2 * rayDot(d, n);
  return [d[0] - k * n[0], d[1] - k * n[1]];
};
// Snell's law: the direction after going from a material with number n1 into one with n2. n is the normal facing back
// against the ray (so d·n < 0). Gives null when the light cannot get out: total internal reflection.
const rayRefract = (d, n, n1, n2) => {
  const r = n1 / n2,
    c = -rayDot(n, d),
    k = 1 - r * r * (1 - c * c);
  if (k < 0) return null;
  const m = r * c - Math.sqrt(k);
  return [r * d[0] + m * n[0], r * d[1] + m * n[1]];
};
// the angle (in degrees) from which light going from n1 into n2 can no longer get out (needs n1 > n2)
const rayCritical = (n1, n2) => (Math.asin(n2 / n1) * 180) / Math.PI;
// where a ray from p along d meets the mirror from a to b: { t: how far along the ray, s: how far along the mirror } or null
const rayHit = (p, d, a, b) => {
  const e = [b[0] - a[0], b[1] - a[1]],
    den = d[0] * e[1] - d[1] * e[0];
  if (Math.abs(den) < 1e-9) return null;
  const q = [a[0] - p[0], a[1] - p[1]],
    t = (q[0] * e[1] - q[1] * e[0]) / den,
    s = (q[0] * d[1] - q[1] * d[0]) / den;
  return t > 1e-6 && s >= 0 && s <= 1 ? { t, s } : null;
};
// follows a ray bouncing between flat mirrors [{ a, b }, …]: the corners of its path, and at each bounce the spot, the
// normal and the directions in and out. After the last bounce the ray goes on for `len`.
const rayTrace = (p, d, mirrors, len) => {
  const pts = [p],
    hits = [];
  for (let bounce = 0; bounce < 6; bounce++) {
    let best = null;
    for (const m of mirrors) {
      const h = rayHit(p, d, m.a, m.b);
      if (h && (!best || h.t < best.t)) best = { ...h, m };
    }
    if (!best) break;
    const e = [best.m.b[0] - best.m.a[0], best.m.b[1] - best.m.a[1]],
      size = Math.hypot(e[0], e[1]);
    let n = [-e[1] / size, e[0] / size];
    if (rayDot(d, n) > 0) n = [-n[0], -n[1]];
    p = [p[0] + d[0] * best.t, p[1] + d[1] * best.t];
    const out = rayReflect(d, n);
    hits.push({ at: p, n, din: d, dout: out });
    pts.push(p);
    d = out;
  }
  pts.push([p[0] + d[0] * len, p[1] + d[1] * len]);
  return { pts, hits };
};
// the angle between two directions, in whole degrees
const rayDegrees = (a, b) => Math.round((Math.acos(Math.max(-1, Math.min(1, rayDot(a, b)))) * 180) / Math.PI);
// a dashed line from a to b, as a list of short pieces
const rayDash = (a, b, dash = 0.2, gap = 0.16) => {
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]),
    u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L],
    list = [];
  for (let s = 0; s < L; s += dash + gap) {
    const e = Math.min(s + dash, L);
    list.push([
      [a[0] + u[0] * s, a[1] + u[1] * s],
      [a[0] + u[0] * e, a[1] + u[1] * e],
    ]);
  }
  return list;
};
// a curve round c from direction `from` to direction `to` (the short way), radius r: the points, and a spot for the name of
// the angle, out beside the `to` ray and away from the `from` one (`side` is which way if the two are the same line)
const rayArc = (c, from, to, r, side) => {
  const a0 = Math.atan2(from[1], from[0]);
  let da = Math.atan2(to[1], to[0]) - a0;
  while (da > Math.PI) da -= 2 * Math.PI;
  while (da < -Math.PI) da += 2 * Math.PI;
  const pts = [];
  for (let k = 0; k <= 20; k++)
    pts.push([c[0] + r * Math.cos(a0 + (da * k) / 20), c[1] + r * Math.sin(a0 + (da * k) / 20)]);
  const gap = Math.hypot(to[0] - from[0], to[1] - from[1]),
    away = gap > 0.01 ? [(to[0] - from[0]) / gap, (to[1] - from[1]) / gap] : [side, 0];
  return {
    pts,
    name: [c[0] + to[0] * (r + 0.7) + away[0] * 0.8, c[1] + to[1] * (r + 0.7) + away[1] * 0.8],
  };
};
// light drawn as thin bright bars (with small arrowheads if asked): beam.set([points], opacity) for a bent line,
// beam.segs([[a, b], …], opacity) for separate pieces, beam.set(null) to hide it
const rayBeam = (S, color, { width = 0.07, arrows = false } = {}) => {
  const { T, scene } = S,
    mat = new T.MeshBasicMaterial({ color, transparent: true }),
    bar = new T.BoxGeometry(1, 1, 1),
    tip = new T.ConeGeometry(0.17, 0.42, 14),
    bars = [],
    tips = [],
    up = new T.Vector3(0, 1, 0);
  const segs = (list, opacity = 1) => {
    mat.opacity = opacity;
    list = list || [];
    while (bars.length < list.length) {
      const m = new T.Mesh(bar, mat),
        t = new T.Mesh(tip, mat);
      m.renderOrder = t.renderOrder = 3;
      scene.add(m, t);
      bars.push(m);
      tips.push(t);
    }
    bars.forEach((m, k) => {
      const seg = list[k];
      m.visible = !!seg;
      tips[k].visible = !!seg && arrows;
      if (!seg) return;
      const [a, b] = seg,
        L = Math.hypot(b[0] - a[0], b[1] - a[1]),
        ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
      m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0);
      m.rotation.z = ang;
      m.scale.set(L, width, width);
      tips[k].visible = tips[k].visible && L > 1;
      tips[k].position.set(a[0] + (b[0] - a[0]) * 0.58, a[1] + (b[1] - a[1]) * 0.58, 0);
      tips[k].quaternion.setFromUnitVectors(up, new T.Vector3(Math.cos(ang), Math.sin(ang), 0));
    });
  };
  return {
    segs,
    set: (pts, opacity) => segs(pts && pts.slice(1).map((p, k) => [pts[k], p]), opacity),
  };
};
// names on the bench that change: tags.put("in", "in 40°", [x, y]) draws or redraws one, tags.put("in") hides it
const rayTags = (S) => {
  const made = {};
  return {
    put(key, text, at) {
      const old = made[key];
      if (old && (!text || old.text !== text)) {
        S.scene.remove(old.sprite);
        old.sprite.material.map.dispose();
        old.sprite.material.dispose();
        delete made[key];
      }
      if (text && !made[key]) made[key] = { text, sprite: S.label(text, [at[0], at[1], 0.3], 0.6) };
      if (text) made[key].sprite.position.set(at[0], at[1], 0.3);
    },
  };
};
// a torch (or its pale ghost) at p, pointing along d
const rayTorch = (S, p, d, ghost) => {
  const { T } = S,
    g = new T.Group(),
    paint = (color) =>
      new T.MeshStandardMaterial({ color, roughness: 0.5, transparent: ghost, opacity: ghost ? 0.3 : 1 }),
    body = new T.Mesh(new T.CylinderGeometry(0.17, 0.22, 0.9, 20), paint(0xd9485a)),
    head = new T.Mesh(new T.CylinderGeometry(0.3, 0.2, 0.28, 20), paint(0x8a93a8)),
    glow = new T.Mesh(
      new T.SphereGeometry(0.2, 16, 12),
      new T.MeshBasicMaterial({ color: 0xfff2b0, transparent: ghost, opacity: ghost ? 0.4 : 1 }),
    );
  body.position.y = -0.45;
  head.position.y = -0.06;
  g.add(body, head, glow);
  g.position.set(p[0], p[1], 0);
  g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(d[0], d[1], 0));
  S.scene.add(g);
  return g;
};
// the dark bench the rays lie on, and a start view that looks straight at it (the child can still turn it a little)
const rayBench = (S, centre, far = 10.2) => {
  const { T } = S,
    plate = new T.Mesh(
      new T.BoxGeometry(13, 8.6, 0.2),
      new T.MeshStandardMaterial({ color: 0x0b1226, roughness: 0.9, transparent: true, opacity: 0.85 }),
    );
  plate.position.set(centre[0], centre[1], -0.4);
  S.scene.add(plate);
  S.camera.position.set(centre[0], centre[1] + 0.3, far);
  S.orbit.target.set(centre[0], centre[1], 0);
  Object.assign(S.orbit, {
    minDistance: 7,
    maxDistance: 16,
    minAzimuthAngle: -0.9,
    maxAzimuthAngle: 0.9,
    minPolarAngle: 0.8,
    maxPolarAngle: 2.3,
  });
  S.ambient.intensity = 1.3;
  S.sun.intensity = 1.4;
  S.sun.position.set(2, 6, 9);
};
// the glass-like mirror bar from a to b with a dark backing on its far side
const rayMirror = (S, a, b, back) => {
  const { T } = S,
    g = new T.Group(),
    L = Math.hypot(b[0] - a[0], b[1] - a[1]),
    face = new T.Mesh(
      new T.BoxGeometry(L, 0.12, 0.7),
      new T.MeshStandardMaterial({ color: 0xcfe3ff, metalness: 0.6, roughness: 0.15 }),
    ),
    behind = new T.Mesh(
      new T.BoxGeometry(L, 0.34, 0.7),
      new T.MeshStandardMaterial({ color: 0x4a5368, roughness: 0.9 }),
    );
  face.position.y = 0.06;
  behind.position.y = -0.17;
  g.add(face, behind);
  g.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0);
  g.rotation.z = Math.atan2(b[1] - a[1], b[0] - a[0]) + (back ? Math.PI : 0);
  S.scene.add(g);
  return g;
};

SIMS["bounce-the-beam"] = {
  title: "Bounce the beam",
  run(S) {
    const { T, scene } = S,
      R = 3.4,
      mirrorA = { a: [-4.2, 0], b: [3, 0] },
      mirrorB = { a: [3, 0], b: [3, 4.2] },
      beam = rayBeam(S, 0xffe680, { arrows: true }),
      normals = rayBeam(S, 0xb8c4e8, { width: 0.035 }),
      ghostLine = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      arcs = [rayBeam(S, 0x7be0ff, { width: 0.04 }), rayBeam(S, 0xff9ec8, { width: 0.04 })],
      arcs2 = [rayBeam(S, 0x7be0ff, { width: 0.04 }), rayBeam(S, 0xff9ec8, { width: 0.04 })],
      tags = rayTags(S),
      eye = new T.Group();
    rayBench(S, [0, 1.3], 13.6);
    rayMirror(S, mirrorA.a, mirrorA.b);
    const second = rayMirror(S, mirrorB.a, mirrorB.b, true),
      torchName = life4Name(S, "Torch", [0, 0, 0.3], 0.5),
      beamName = life4Name(S, "Light beam", [0, 0, 0.3], 0.5),
      ghostName = life4Name(S, "Picture of torch", [0, 0, 0.3], 0.5),
      secondName = life4Name(S, "Second mirror", [4.2, 2.2, 0.3], 0.5);
    life4Name(S, "Mirror", [1.7, -0.6, 0.3], 0.5);
    life4Name(S, "Dark bench", [5.2, -1.9, 0.3], 0.45);
    // an eye: a white ball with a dark middle that looks back along the beam
    const pupil = new T.Mesh(new T.SphereGeometry(0.14, 12, 10), new T.MeshBasicMaterial({ color: 0x202838 }));
    pupil.position.set(0, 0, 0.26);
    eye.add(new T.Mesh(new T.SphereGeometry(0.3, 20, 14), new T.MeshStandardMaterial({ color: 0xf4f4f4 })), pupil);
    scene.add(eye);
    let torch = null,
      ghostTorch = null,
      angle = 35,
      withSecond = false,
      withGhost = false;
    const norm = (hit, len) =>
        rayDash(
          [hit.at[0] - hit.n[0] * 0.5, hit.at[1] - hit.n[1] * 0.5],
          [hit.at[0] + hit.n[0] * len, hit.at[1] + hit.n[1] * len],
        ),
      angles = (hit, k, set, key) => {
        const into = rayArc(hit.at, hit.n, [-hit.din[0], -hit.din[1]], 1.1 - k * 0.3, -1),
          out = rayArc(hit.at, hit.n, hit.dout, 1.1 - k * 0.3, 1);
        set[0].set(into.pts);
        set[1].set(out.pts);
        tags.put(key + "in", k === 0 && `in ${rayDegrees(hit.n, [-hit.din[0], -hit.din[1]])}°`, into.name);
        tags.put(key + "out", `out ${rayDegrees(hit.n, hit.dout)}°`, out.name);
      },
      update = () => {
        const a = (angle * Math.PI) / 180,
          src = [-R * Math.sin(a), R * Math.cos(a)],
          d = [Math.sin(a), -Math.cos(a)],
          tr = rayTrace(src, d, withSecond ? [mirrorA, mirrorB] : [mirrorA], 4),
          first = tr.hits[0],
          two = tr.hits[1];
        second.visible = secondName.visible = withSecond;
        beam.set(tr.pts);
        torchName.position.set(src[0] - 0.9, src[1] + 0.55, 0.3);
        beamName.position.set((src[0] + first.at[0]) / 2 - 1.5, (src[1] + first.at[1]) / 2 + 0.5, 0.3);
        if (torch) scene.remove(torch);
        torch = rayTorch(S, src, d, false);
        normals.segs([...norm(first, 2.8), ...(two ? norm(two, 2.4) : [])], 0.9);
        tags.put("normal", "normal", [1.1, 2.9]);
        angles(first, 0, arcs, "a");
        if (two) angles(two, 1, arcs2, "b");
        else {
          arcs2[0].set(null);
          arcs2[1].set(null);
          tags.put("bin");
          tags.put("bout");
        }
        // the picture in the mirror: where the torch seems to be, seen by an eye at the end of the bounced beam
        const ghost = withGhost && !withSecond;
        if (ghostTorch) scene.remove(ghostTorch);
        ghostTorch = ghost ? rayTorch(S, [src[0], -src[1]], [-d[0], -d[1]], true) : null;
        ghostLine.segs(ghost ? rayDash(first.at, [src[0], -src[1]], 0.16, 0.14) : null, 0.7);
        ghostName.visible = ghost;
        ghostName.position.set(src[0] - 1, -src[1] - 0.6, 0.3);
        eye.visible = ghost;
        if (!ghost) tags.put("eye");
        if (ghost) {
          const end = tr.pts[tr.pts.length - 1];
          eye.position.set(end[0] + first.dout[0] * 0.35, end[1] + first.dout[1] * 0.35, 0);
          tags.put("eye", "eye", [eye.position.x, eye.position.y + 0.7]);
          eye.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), new T.Vector3(-first.dout[0], -first.dout[1], 0));
        }
        const o = rayDegrees(first.n, first.dout);
        let t = `The beam bounces off the mirror. Angle in ${o}°, angle out ${o}°: always equal, counted from the normal (dotted line), not from the mirror.`;
        if (angle === 0)
          t = "The beam comes straight down the normal, so it goes straight back up. Angle in 0°, angle out 0°.";
        if (withSecond)
          t = two
            ? "The beam bounces twice. The mirrors meet at a right angle, so it comes back parallel to the way it went in. Road and bicycle reflectors do this."
            : "This beam misses the second mirror. Make the torch angle bigger and it will hit, bounce again and come back.";
        else if (ghost)
          t =
            "The eye gets light that bounced off the mirror, but it seems to come from behind it. Nothing is really there: the picture torch is as far behind as the real one is in front.";
        S.say(t);
      };
    S.slider("Turn the torch", [0, 80, angle, 1], "°", (v) => {
      angle = v;
      update();
    });
    S.toggle("Show the picture in the mirror", withGhost, (on) => {
      withGhost = on;
      update();
    });
    S.toggle("Add a second mirror", withSecond, (on) => {
      withSecond = on;
      update();
    });
    life4Lift(S);
  },
};

// light going from air into a material, or out of it. n is how strongly the material bends light (1 for air).
const LIGHT_MATERIALS = [
  { name: "Air", n: 1, color: 0xffffff, see: 0 },
  { name: "Water", n: 1.33, color: 0x3a8fd9, see: 0.4 },
  { name: "Oil", n: 1.47, color: 0xe0b83a, see: 0.4 },
  { name: "Glass", n: 1.5, color: 0x6fd9b8, see: 0.4 },
  { name: "Diamond", n: 2.42, color: 0xdff1ff, see: 0.5 },
];
SIMS["rule-of-the-bend"] = {
  title: "The rule of the bend",
  run(S) {
    const { T, scene } = S,
      R = 4,
      L = 4.2,
      incoming = rayBeam(S, 0xffe680, { arrows: true }),
      through = rayBeam(S, 0xffe680, { arrows: true }),
      bounced = rayBeam(S, 0xffe680, { arrows: true }),
      normal = rayBeam(S, 0xb8c4e8, { width: 0.035 }),
      arcs = [rayBeam(S, 0x7be0ff, { width: 0.04 }), rayBeam(S, 0xff9ec8, { width: 0.04 })],
      tags = rayTags(S),
      block = new T.Mesh(
        new T.BoxGeometry(12, 3.6, 1.2),
        new T.MeshStandardMaterial({ transparent: true, depthWrite: false, roughness: 0.2 }),
      ),
      buttons = [];
    rayBench(S, [0, 1.1], 13.8);
    const torchName = life4Name(S, "Torch", [0, 0, 0.3], 0.5),
      inName = life4Name(S, "Light in", [0, 0, 0.3], 0.5),
      outName = life4Name(S, "Light out", [0, 0, 0.3], 0.5),
      backName = life4Name(S, "Bounced back", [0, 0, 0.3], 0.5);
    life4Name(S, "Surface", [5.3, -0.5, 0.3], 0.5);
    block.position.set(0, -1.8, 0);
    block.renderOrder = -1;
    scene.add(block);
    let torch = null,
      angle = 45,
      mat = LIGHT_MATERIALS[1],
      inside = false,
      numbers = false;
    const update = () => {
      const a = (angle * Math.PI) / 180,
        side = inside ? -1 : 1, // the torch is above the surface in air, below it inside the material
        n1 = inside ? mat.n : 1,
        n2 = inside ? 1 : mat.n,
        nrm = [0, side],
        src = [-R * Math.sin(a), side * R * Math.cos(a)],
        d = [Math.sin(a), -side * Math.cos(a)],
        t = rayRefract(d, nrm, n1, n2),
        back = rayReflect(d, nrm),
        into = rayArc([0, 0], [0, side], [-d[0], -d[1]], 1.3, -1);
      block.material.color.setHex(mat.color);
      block.material.opacity = mat.see;
      block.visible = mat.see > 0;
      if (torch) scene.remove(torch);
      torch = rayTorch(S, src, d, false);
      incoming.set([src, [0, 0]]);
      torchName.position.set(src[0] - 0.9, src[1] + side * 0.55, 0.3);
      inName.position.set(src[0] / 2 - 0.9, src[1] / 2 + side * 0.3, 0.3);
      backName.position.set(back[0] * L * 0.7 + 1, back[1] * L * 0.7, 0.3);
      outName.visible = !!t;
      if (t) outName.position.set(t[0] * L * 0.7 + 1.1, t[1] * L * 0.7, 0.3);
      normal.segs(rayDash([0, -3.4], [0, 3.6]), 0.9);
      arcs[0].set(into.pts);
      tags.put("in", `in ${Math.round(angle)}°`, into.name);
      tags.put("normal", "normal", [0.1, 4.0]);
      tags.put("top", "Air", [-5.2, 1]);
      tags.put("bottom", mat.name, [-5.2, -1.2]);
      // a little light always bounces back too: faint, except when it is all the light there is
      bounced.set(
        [
          [0, 0],
          [back[0] * L, back[1] * L],
        ],
        t ? 0.22 : 1,
      );
      let out = 0,
        say;
      if (t) {
        out = Math.round((Math.asin(Math.abs(t[0])) * 180) / Math.PI);
        const outArc = rayArc([0, 0], [0, -side], t, 1.3, 1);
        through.set([
          [0, 0],
          [t[0] * L, t[1] * L],
        ]);
        arcs[1].set(outArc.pts);
        tags.put("out", `out ${out}°`, outArc.name);
        const toward =
          n2 > n1
            ? "slows down and bends towards the normal"
            : n2 < n1
              ? "speeds up and bends away from the normal"
              : "goes straight on";
        say =
          angle === 0
            ? "The beam comes straight down the normal, so it goes straight on and does not bend."
            : `Light going from ${inside ? mat.name.toLowerCase() : "air"} into ${inside ? "air" : mat.name.toLowerCase()} ${toward}. Angle in ${Math.round(angle)}°, out ${out}°, counted from the normal. The faint line is the little light that bounces back.`;
      } else {
        const outArc = rayArc([0, 0], [0, side], back, 1.3, 1);
        through.set(null);
        arcs[1].set(outArc.pts);
        tags.put("out", `back ${Math.round(angle)}°`, outArc.name);
        say = `Total internal reflection! Past ${rayCritical(n1, n2).toFixed(1)}° the light cannot get out of ${mat.name.toLowerCase()} into air, so all of it bounces back. A fish sees the sky only through a round window.`;
      }
      if (numbers && angle > 0 && t)
        say += ` Rule: ${n1.toFixed(2)} × sin ${Math.round(angle)}° = ${n2.toFixed(2)} × sin ${out}° (${(n1 * Math.sin(a)).toFixed(2)} and ${(n2 * Math.sin((out * Math.PI) / 180)).toFixed(2)}).`;
      if (numbers && !t)
        say += ` ${n1.toFixed(2)} × sin ${Math.round(angle)}° is bigger than 1, which no angle out can give.`;
      S.say(say);
      buttons.forEach((b, k) => b.classList.toggle("soft", LIGHT_MATERIALS[k] !== mat));
    };
    S.slider("Angle in", [0, 85, angle, 1], "°", (v) => {
      angle = v;
      update();
    });
    S.buttons(
      LIGHT_MATERIALS.map((m) => [
        m.name,
        (b) => {
          mat = m;
          update();
          b.blur();
        },
      ]),
    );
    buttons.push(...S.gl.domElement.closest(".fxsim").querySelectorAll(".simctl .row:last-child .btn"));
    S.toggle("Light starts inside the material", inside, (on) => {
      inside = on;
      update();
    });
    S.toggle("Show the numbers", numbers, (on) => {
      numbers = on;
      update();
    });
    life4Lift(S);
  },
};
