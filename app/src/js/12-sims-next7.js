/* 3D scenes, group "next7": fire (where the wax goes, blue or yellow flame, Davy's lamp, steel wool and paper, a flame is a
   happening, smoke in a room) and cells (why cells stay small, microbes on and in the body). Lists:
   app/content/3d_sims/batch02.md and batch10.md. Engine: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and
   life4Lift (12-sims-life4.js), lifeMat and lifeMesh (12-sims-life.js). Every name tag is made before life4Lift is called. */

// a teardrop shell standing on its base, one unit tall; n7Flame gives { g, set(x, y, z, height, width) } with a bright core
const n7Flame = (T, scene, outer, inner) => {
  const pts = [];
  for (let i = 0; i <= 14; i++) {
    const y = i / 14;
    pts.push(new T.Vector2(0.5 * Math.sin(Math.PI * Math.pow(y, 0.6)) * (1 - 0.45 * y), y));
  }
  const geo = new T.LatheGeometry(pts, 18),
    shell = (color, opacity) =>
      new T.Mesh(
        geo,
        new T.MeshBasicMaterial({ color, transparent: true, opacity, side: T.DoubleSide, depthWrite: false }),
      ),
    g = new T.Group(),
    out = shell(outer, 0.8),
    core = shell(inner, 0.95);
  core.scale.set(0.55, 0.62, 0.55);
  g.add(out, core);
  scene.add(g);
  return {
    g,
    out,
    core,
    set(x, y, z, h, w) {
      g.position.set(x, y, z);
      g.scale.set(w, h, w);
    },
  };
};
// many small dots in one piece: n7Dots(S, count, size) gives { pts, put(i, x, y, z), tint(i, color), done() }
const n7Dots = (S, count, size, color) => {
  const T = S.T,
    pos = new Float32Array(count * 3),
    col = new Float32Array(count * 3),
    geo = new T.BufferGeometry(),
    c = new T.Color(color);
  for (let i = 0; i < count; i++) c.toArray(col, i * 3);
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setAttribute("color", new T.BufferAttribute(col, 3));
  const pts = new T.Points(
    geo,
    new T.PointsMaterial({
      size,
      vertexColors: true,
      transparent: true,
      alphaTest: 0.3,
      map: simFade(T, [
        [0, "#fff"],
        [0.45, "#fff"],
        [0.5, "rgba(255,255,255,0)"],
      ]),
    }),
  );
  pts.frustumCulled = false;
  S.scene.add(pts);
  return {
    pts,
    put: (i, x, y, z) => ((pos[i * 3] = x), (pos[i * 3 + 1] = y), (pos[i * 3 + 2] = z)),
    tint: (i, color2) => c.set(color2).toArray(col, i * 3),
    done() {
      geo.attributes.position.needsUpdate = true;
      geo.attributes.color.needsUpdate = true;
    },
  };
};
const n7Flicker = (S, t, k = 1) => (S.calm ? 1 : 1 + 0.06 * k * Math.sin(t * 11) + 0.04 * k * Math.sin(t * 17.3));

/* ---------- Where does the wax go? ---------- */
const n7Atom = { C: [0x475569, 0.34], H: [0xf1f5f9, 0.22], O: [0xef4444, 0.3] };
SIMS["where-wax-goes"] = {
  title: "Where does the wax go?",
  run(S) {
    const { T, scene, camera } = S,
      atoms = [],
      bonds = [],
      rods = Array.from(
        { length: 22 },
        () => new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 8), simMat(T, 0xcbd5e1)),
      ),
      V = (x, y) => new T.Vector3(x, y, 0),
      rnd = simRandom(7),
      add = (el, at) => {
        const [color, r] = n7Atom[el],
          mesh = new T.Mesh(new T.SphereGeometry(r, 18, 12), simMat(T, color, 0.45));
        scene.add(mesh);
        atoms.push({
          el,
          mesh,
          from: at,
          to: at.clone(),
          kick: new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).multiplyScalar(3.2),
        });
        return atoms.length - 1;
      },
      slot = (s) => V(1.4 + 1.6 * (s % 4), 2.2 - 1.5 * Math.floor(s / 4)),
      C = [],
      H = [],
      O = [];
    scene.add(...rods);
    // before: two small fuel molecules (2 carbon, 6 hydrogen each) and seven pairs of oxygen
    for (const cx of [-5.4, -3]) {
      const ci = [add("C", V(cx - 0.45, 2.2)), add("C", V(cx + 0.45, 2.2))];
      C.push(...ci);
      for (const [side, dx, dy] of [
        [0, -0.65, 0.75],
        [0, -0.65, -0.75],
        [0, -1, 0],
        [1, 0.65, 0.75],
        [1, 0.65, -0.75],
        [1, 1, 0],
      ])
        H.push(add("H", V(cx + (side ? 0.45 : -0.45) + dx, 2.2 + dy)));
      bonds.push([ci[0], ci[1]], ...H.slice(-6).map((h, k) => [ci[k < 3 ? 0 : 1], h]));
    }
    for (let m = 0; m < 7; m++) {
      const x = -6 + 1.6 * (m % 4),
        y = 0.3 - 1.4 * Math.floor(m / 4);
      O.push(add("O", V(x - 0.3, y)), add("O", V(x + 0.3, y)));
      bonds.push([O[2 * m], O[2 * m + 1]]);
    }
    const place = (i, x, y) => atoms[i].to.set(x, y, 0),
      fullBonds = [],
      sootBonds = [];
    // after, with plenty of air: 4 carbon dioxide and 6 water. With little air: black soot and 6 water
    const water = (j, s, oi) => {
      const p = slot(s);
      place(oi, p.x, p.y);
      place(H[2 * j], p.x - 0.5, p.y - 0.4);
      place(H[2 * j + 1], p.x + 0.5, p.y - 0.4);
      return [
        [oi, H[2 * j]],
        [oi, H[2 * j + 1]],
      ];
    };
    for (let k = 0; k < 4; k++) {
      const p = slot(k);
      place(C[k], p.x, p.y);
      place(O[2 * k], p.x - 0.65, p.y);
      place(O[2 * k + 1], p.x + 0.65, p.y);
      fullBonds.push([C[k], O[2 * k]], [C[k], O[2 * k + 1]]);
    }
    for (let j = 0; j < 6; j++) fullBonds.push(...water(j, 4 + j, O[8 + j]));
    atoms.forEach((a) => (a.full = a.to.clone()));
    const sootAt = slot(0);
    C.forEach((c, k) => place(c, sootAt.x - 0.35 + 0.7 * (k % 2), sootAt.y - 0.35 + 0.7 * Math.floor(k / 2)));
    sootBonds.push([C[0], C[1]], [C[2], C[3]], [C[0], C[2]], [C[1], C[3]]);
    for (let j = 0; j < 6; j++) sootBonds.push(...water(j, 1 + j, O[j]));
    atoms.forEach((a) => (a.soot = a.to.clone()));
    let t = 0,
      sooty = false,
      auto = !S.calm,
      moving = false;
    const counts = [
        ["Carbon", 0x475569, -7],
        ["Hydrogen", 0xf1f5f9, -2.7],
        ["Oxygen", 0xef4444, 2.6],
      ].map(([name, color, x]) => {
        scene.add(simShape(T, new T.SphereGeometry(0.3, 16, 10), color, [x, 4.8, 0]));
        return [name, life4Name(S, `${name} 14`, [x + 2.5, 4.8, 0], 0.7)];
      }),
      verdict = life4Name(S, "Same atoms: none lost", [3.4, 3.4, 0], 0.8);
    life4Name(S, "Before", [-4.2, -2.7, 0], 0.9);
    life4Name(S, "After", [4.2, -2.7, 0], 0.9);
    life4Name(S, "Tiny stand-in for wax", [-4.2, 3.6, 0], 0.7);
    camera.position.set(0, 2.1, 15);
    S.orbit.target.set(0, 2.1, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const draw = () => {
      const mix = simEase(t, 0.1, 0.9),
        swirl = Math.sin(Math.PI * simSpan(t, 0.1, 0.9)),
        usedO = sooty ? 6 : 14;
      atoms.forEach((a, i) => {
        const end = sooty ? a.soot : a.full,
          show = a.el !== "O" || O.indexOf(i) < usedO;
        a.mesh.visible = show;
        a.mesh.position.lerpVectors(a.from, end, mix).addScaledVector(a.kick, swirl);
      });
      const list = t < 0.1 ? bonds : t > 0.9 ? (sooty ? sootBonds : fullBonds) : [];
      rods.forEach((rod, k) => {
        const b = list[k];
        rod.visible = !!b && atoms[b[0]].mesh.visible && atoms[b[1]].mesh.visible;
        if (rod.visible && t < 0.1 && b[1] >= 0 && O.includes(b[0]) && O.indexOf(b[0]) >= usedO) rod.visible = false;
        if (rod.visible) simLay(T, rod, atoms[b[0]].mesh.position, atoms[b[1]].mesh.position);
      });
      const n = { Carbon: 4, Hydrogen: 12, Oxygen: usedO };
      for (const [name, tag] of counts) tag.userData.set(`${name} ${n[name]}`);
      verdict.userData.set(t > 0.9 ? "Same atoms: none lost" : t < 0.1 ? "" : "Atoms swap partners");
      S.say(
        t < 0.1
          ? "Before: wax and oxygen from the air. Slide Burn to watch the atoms move."
          : t < 0.9
            ? "The atoms come apart and join in new ways. Look: the counts do not change."
            : sooty
              ? "Little air: black soot is left, and water. Every atom is still here."
              : "After: carbon dioxide and water, both invisible gases. Every atom is still here.",
      );
    };
    const burn = S.slider("Burn", [0, 1, 0, 0.01], "", (v) => {
      if (!moving) auto = false;
      t = v;
      draw();
    });
    S.toggle("Little air", false, (on) => {
      sooty = on;
      auto = false;
      draw();
    });
    S.frame((dt) => {
      if (!auto) return;
      moving = true;
      burn.set(Math.min(1, t + dt * 0.1));
      moving = false;
      if (t >= 1) auto = false;
    });
  },
};

/* ---------- Blue or yellow flame ---------- */
SIMS["blue-or-yellow"] = {
  title: "Blue or yellow flame",
  run(S) {
    const { T, scene, camera } = S,
      flame = n7Flame(T, scene, 0xffc83a, 0xfff1a8),
      hole = simShape(T, new T.BoxGeometry(0.5, 0.22, 0.2), 0x0a0a10, [0, 0.7, 1.02]),
      pan = new T.Mesh(new T.CylinderGeometry(1.9, 1.7, 0.4, 28), simMat(T, 0xb8c0cc, 0.4, { metalness: 0.5 })),
      handle = simShape(T, new T.BoxGeometry(1.8, 0.18, 0.3), 0x334155, [2.6, 0.1, 0]),
      soot = n7Dots(S, 36, 0.14, 0x20202a),
      rnd = simRandom(3),
      seeds = Array.from({ length: 36 }, () => [rnd(), rnd() * 6.28, rnd()]),
      yellow = new T.Color(0xffc83a),
      blue = new T.Color(0x3b9bff);
    let air = 0.15,
      black = 0;
    pan.add(handle);
    pan.position.y = 4.5;
    scene.add(
      simShape(T, new T.CylinderGeometry(0.95, 1.1, 0.5, 24), 0x64748b, [0, 0.25, 0]),
      simShape(T, new T.CylinderGeometry(1, 1, 0.34, 24), 0x94a3b8, [0, 0.7, 0]),
      simShape(T, new T.CylinderGeometry(0.55, 0.7, 0.3, 20), 0x475569, [0, 1.05, 0]),
      hole,
      pan,
    );
    life4Name(S, "Gas pipe", [-3, 0.2, 0], 0.8);
    life4Name(S, "Air hole", [-3, 1.1, 0], 0.8);
    life4Name(S, "Pan", [3.5, 4.9, 0], 0.8);
    const flameTag = life4Name(S, "Yellow flame", [3.3, 2.2, 0], 0.85),
      sootTag = life4Name(S, "Soot on the pan", [-3.4, 3.6, 0], 0.8);
    camera.position.set(0, 2.4, 14);
    S.orbit.target.set(0, 2.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const sootLevel = () => simSpan(0.55 - air, 0, 0.5);
    const draw = (t = 0) => {
      const k = simEase(air, 0.15, 0.65),
        h = simMix(3.3, 2.1, k) * n7Flicker(S, t, 1 - k),
        w = simMix(1.4, 1, k);
      flame.set(0, 1.2, 0, h, w);
      flame.out.material.color.copy(yellow).lerp(blue, k);
      flame.core.material.color.set(k > 0.5 ? 0x9be0ff : 0xfff1a8);
      flame.core.visible = k > 0.15;
      flame.core.scale.set(0.5, 0.45, 0.5);
      hole.scale.set(0.5 + air * 2.2, 0.4 + air * 2, 1);
      pan.material.color.set(0xb8c0cc).lerp(new T.Color(0x16161c), black);
      flameTag.userData.set(k > 0.5 ? "Blue flame" : "Yellow flame");
      flameTag.position.y = k > 0.5 ? 2.2 : 3.2;

      sootTag.userData.set(black > 0.35 ? "Soot on the pan" : "Clean pan");

      soot.pts.visible = k < 0.5;
      seeds.forEach(([a, b, c], i) => {
        const up = S.calm ? a : (a + t * 0.25 * (0.5 + c)) % 1;
        soot.put(i, Math.cos(b) * 0.6 * (0.3 + up), 1.6 + up * 2.6, Math.sin(b) * 0.4 * up);
      });
      soot.done();
    };
    S.slider("Air hole", [0, 1, 0.15, 0.01], "", (v) => {
      air = v;
      black = Math.max(black, S.calm ? sootLevel() : 0);
      if (S.calm) black = sootLevel();
      draw();
      S.say(
        air > 0.6
          ? "Plenty of air: all the carbon burns. The flame is blue and the pan stays clean."
          : air > 0.3
            ? "Part-way: a little yellow is left. Open the air hole more."
            : "Little air: bits of carbon glow yellow, then land on the pan as soot. Carbon monoxide has no colour or smell.",
      );
    });
    S.frame((dt, t) => {
      if (!S.calm) black = simClamp(black + (sootLevel() - black) * dt * 0.25);
      draw(t);
    });
  },
};

/* ---------- Davy's lamp ---------- */
SIMS["davy-lamp"] = {
  title: "Davy's lamp in a coal mine",
  run(S) {
    const { T, scene, camera } = S,
      flame = n7Flame(T, scene, 0xffb02e, 0xfff1a8),
      halo = n7Flame(T, scene, 0x5aa9ff, 0x5aa9ff),
      mesh = new T.Mesh(
        new T.CylinderGeometry(1.15, 1.15, 2.6, 16, 10, true),
        new T.MeshBasicMaterial({ color: 0x9aa4b2, wireframe: true }),
      ),
      cap = new T.Mesh(
        new T.SphereGeometry(1.15, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0x9aa4b2, wireframe: true }),
      ),
      glow = new T.Mesh(
        new T.SphereGeometry(1, 20, 14),
        new T.MeshBasicMaterial({ color: 0xff8a2a, transparent: true, opacity: 0.16, depthWrite: false }),
      ),
      gas = n7Dots(S, 160, 0.3, 0x6ee7c8),
      rnd = simRandom(11),
      seeds = Array.from({ length: 160 }, () => [rnd() * 8 - 4, rnd() * 5 - 0.6, rnd() * 4 - 2, rnd() * 6.28]),
      cool = new T.Color(0x9aa4b2),
      hot = new T.Color(0xff4a1c);
    let amount = 0.5,
      wind = 0.2,
      on = true;
    mesh.position.y = 2.2;
    cap.position.y = 3.5;
    glow.position.y = 2;
    scene.add(
      mesh,
      cap,
      glow,
      simShape(T, new T.CylinderGeometry(1.2, 1.4, 1, 20), 0x6b7280, [0, 0.5, 0]),
      simShape(T, new T.CylinderGeometry(0.1, 0.1, 0.7, 8), 0x1f2937, [0, 1.25, 0]),
    );
    life4Name(S, "Flame", [-2.9, 2.0, 0], 0.8);
    const meshTag = life4Name(S, "Mesh too hot!", [3.3, 3.2, 0], 0.8),
      status = life4Name(S, "Gas outside catches fire", [0, 6.1, 0], 0.8);
    life4Name(S, "Mine gas", [-5.2, 4.2, 0], 0.8);
    camera.position.set(0, 2.4, 12.5);
    S.orbit.target.set(0, 2.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = (t = 0) => {
      const heat = 0.15 + 0.4 * amount + 0.45 * wind * (0.4 + amount),
        failed = on && heat > 0.88,
        lit = (!on || failed) && amount > 0.15,
        flick = n7Flicker(S, t);
      mesh.visible = cap.visible = on;
      mesh.material.color.copy(cool).lerp(hot, simSpan(heat, 0.3, 1));
      cap.material.color.copy(mesh.material.color);
      flame.set(0, 1.45, 0, (1.8 + 0.8 * amount) * flick, 0.95);
      halo.g.visible = amount > 0.15;
      halo.set(0, 1.4, 0, (2.4 + 1.4 * amount) * flick, 1.3);
      halo.out.material.opacity = 0.35;
      halo.core.visible = false;
      glow.visible = lit;
      glow.scale.set(3.7, 3, 2.2);
      gas.pts.material.color.set(lit ? 0xffb347 : 0xffffff);
      const n = Math.round(160 * amount);
      seeds.forEach(([x, y, z, ph], i) => {
        const d = S.calm ? 0 : Math.sin(t * 0.8 + ph) * (0.25 + wind * 0.9);
        let px = x + d,
          py = y + (S.calm ? 0 : Math.cos(t * 0.6 + ph) * 0.2);
        // gas that meets the mesh reaches the flame inside, but is not lit outside
        if (i % 7 === 0 && on) (px *= 0.25), (py = 1.4 + (py % 1.6));
        gas.put(i, px, i < n ? py : -99, z);
      });
      gas.done();
      meshTag.userData.set(failed ? "Mesh too hot!" : "Metal mesh");
      meshTag.visible = on;
      status.userData.set(
        !on
          ? amount > 0.15
            ? "Gas outside catches fire"
            : "Add some gas"
          : failed
            ? "Gas lights outside"
            : "Gas outside is safe",
      );
      S.say(
        !on
          ? "No mesh: the flame touches the mine gas and the gas catches fire. This is why miners were in danger."
          : failed
            ? "A strong draught and lots of gas heat the mesh until it is glowing. Then it fails. Lamps were not perfectly safe."
            : "The metal mesh carries the heat away, so the gas outside stays cool. The gas still burns inside.",
      );
    };
    S.slider("Mine gas", [0, 1, 0.5, 0.01], "", (v) => ((amount = v), draw()));
    S.slider("Draught", [0, 1, 0.2, 0.01], "", (v) => ((wind = v), draw()));
    S.toggle("Mesh on", true, (v) => ((on = v), draw()));
    S.frame((dt, t) => draw(t));
  },
};

/* ---------- Steel wool and paper on a balance ---------- */
SIMS["wool-paper-balance"] = {
  title: "Lighter or heavier after burning?",
  run(S) {
    const { T, scene, camera } = S,
      beam = new T.Group(),
      pans = [new T.Group(), new T.Group()],
      wool = new T.Group(),
      paper = new T.Mesh(new T.SphereGeometry(0.62, 7, 5), simMat(T, 0xf5f0e1, 0.9)),
      woolMat = simMat(T, 0xa0a6b0, 0.6, { emissive: 0xff5a10, emissiveIntensity: 0 }),
      oxy = n7Dots(S, 36, 0.2, 0x7dd3fc),
      fumes = n7Dots(S, 36, 0.2, 0xcbd5e1),
      rnd = simRandom(5),
      seeds = Array.from({ length: 36 }, () => [rnd(), rnd() * 6.28, rnd()]);
    let burn = 0,
      showGas = true,
      auto = !S.calm,
      moving = false;
    for (let i = 0; i < 6; i++)
      wool.add(
        simAt(
          new T.Mesh(new T.SphereGeometry(0.5, 7, 5), woolMat),
          (rnd() - 0.5) * 0.8,
          0.5 + rnd() * 0.4,
          (rnd() - 0.5) * 0.6,
        ),
      );
    beam.add(simShape(T, new T.BoxGeometry(6.4, 0.18, 0.3), 0x94a3b8, [0, 0, 0]));
    for (const k of [0, 1]) {
      const pan = pans[k];
      pan.add(
        simShape(T, new T.CylinderGeometry(1.5, 1.3, 0.14, 24), 0xcbd5e1, [0, -1.5, 0]),
        simRod(T, [0, 0, 0], [-1.1, -1.5, 0], 0.025, simMat(T, 0x94a3b8)),
        simRod(T, [0, 0, 0], [1.1, -1.5, 0], 0.025, simMat(T, 0x94a3b8)),
      );
      scene.add(pan);
    }
    pans[0].add(simAt(wool, 0, -1.43, 0));
    pans[1].add(simAt(paper, 0, -1.0, 0));
    scene.add(
      beam,
      simShape(T, new T.CylinderGeometry(0.1, 0.1, 3.6, 10), 0x64748b, [0, 1.2, 0]),
      simShape(T, new T.CylinderGeometry(1.5, 1.8, 0.3, 20), 0x475569, [0, -0.6, 0]),
    );
    beam.position.y = 3;
    const woolTag = life4Name(S, "Steel wool", [-3, -4.4, 0], 0.85),
      paperTag = life4Name(S, "Paper", [3, -4.4, 0], 0.85),
      leftTag = life4Name(S, "Same weight", [-3, -2.4, 0], 0.85),
      rightTag = life4Name(S, "Same weight", [3, -2.4, 0], 0.85),
      airTag = life4Name(S, "Air joins in", [-3.3, 4.4, 0], 0.8),
      fumeTag = life4Name(S, "Gases leave", [3.3, 6, 0], 0.8);
    camera.position.set(0, 3.2, 14.5);
    S.orbit.target.set(0, 3.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const draw = () => {
      // the steel wool gains the oxygen that joins it; the paper loses most of itself as gases
      const gain = 0.35 * simEase(burn, 0.1, 1),
        loss = 0.95 * simEase(burn, 0.1, 1),
        tilt = simClamp((gain + loss) * 0.4, -0.3, 0.3),
        ends = [-1, 1].map((s) => [s * 3 * Math.cos(tilt), 3 - s * 3 * Math.sin(tilt)]);
      beam.rotation.z = tilt;
      pans.forEach((p, k) => p.position.set(ends[k][0], ends[k][1], 0));
      woolMat.emissiveIntensity = 1.4 * Math.sin(Math.PI * simSpan(burn, 0.05, 0.6));
      woolMat.color.set(0xa0a6b0).lerp(new T.Color(0x2b3140), simEase(burn, 0.4, 1));
      wool.scale.setScalar(1 + 0.12 * simEase(burn, 0.1, 1));
      paper.scale.setScalar(1 - 0.65 * simEase(burn, 0.1, 0.8));
      paper.position.y = -1.43 + 0.62 * paper.scale.y;
      paper.material.color.set(0xf5f0e1).lerp(new T.Color(0x3a3a3a), simEase(burn, 0.1, 0.7));
      leftTag.userData.set(burn < 0.1 ? "Same weight" : "Heavier");
      rightTag.userData.set(burn < 0.1 ? "Same weight" : "Lighter");
      woolTag.position.set(ends[0][0], ends[0][1] - 2.6, 0);
      paperTag.position.set(ends[1][0], ends[1][1] - 2.6, 0);
      leftTag.position.set(ends[0][0], ends[0][1] - 3.6, 0);
      rightTag.position.set(ends[1][0], ends[1][1] - 3.6, 0);
      airTag.visible = showGas && burn > 0.05 && burn < 0.95;
      fumeTag.visible = showGas && burn > 0.2;
      seeds.forEach(([a, b, c], i) => {
        const f = simSpan(burn, a * 0.5, a * 0.5 + 0.45),
          wx = ends[0][0],
          px = ends[1][0];
        oxy.put(
          i,
          simMix(wx + Math.cos(b) * 2.6, wx, f),
          simMix(ends[0][1] - 1.2 + Math.sin(b) * 1.6 + c, ends[0][1] - 1.3, f),
          Math.sin(b) * 1,
        );
        fumes.put(
          i,
          px + Math.cos(b) * 0.5 * (1 + f * 2),
          simMix(ends[1][1] - 1.3, ends[1][1] + 2.4 + c * 1.5, f),
          Math.sin(b) * 0.6,
        );
      });
      oxy.pts.visible = showGas && burn > 0.02 && burn < 0.97;
      fumes.pts.visible = showGas && burn > 0.1;
      oxy.done();
      fumes.done();
      S.say(
        burn < 0.1
          ? "Equal weights of steel wool and paper. Slide Burn to burn both."
          : showGas
            ? "The steel wool takes air (oxygen) into itself, so she gets heavier. The paper turns into gases that float away, so it gets lighter."
            : "The steel wool ends heavier and the paper lighter. Show the gases to see why.",
      );
    };
    const sl = S.slider("Burn", [0, 1, 0, 0.01], "", (v) => {
      if (!moving) auto = false;
      burn = v;
      draw();
    });
    S.toggle("Show gases", true, (v) => ((showGas = v), draw()));
    S.frame((dt) => {
      if (!auto) return;
      moving = true;
      sl.set(Math.min(1, burn + dt * 0.08));
      moving = false;
      if (burn >= 1) auto = false;
    });
  },
};

/* ---------- A flame is a happening ---------- */
SIMS["flame-happening"] = {
  title: "A flame is a happening",
  run(S) {
    const { T, scene, camera } = S,
      N = 70,
      flame = n7Flame(T, scene, 0xffc83a, 0xfff1a8),
      stream = new T.Mesh(
        new T.CylinderGeometry(0.5, 0.26, 4.4, 18, 1, true),
        new T.MeshBasicMaterial({
          color: 0x5aa9ff,
          transparent: true,
          opacity: 0.3,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      fl = n7Dots(S, N, 0.28, 0xbfe6ff),
      wa = n7Dots(S, N, 0.28, 0xffffff),
      rnd = simRandom(9),
      phase = Array.from({ length: N }, (_, i) => i / N),
      jitter = Array.from({ length: N }, () => [rnd() - 0.5, rnd() - 0.5]),
      pink = [new Array(N).fill(false), new Array(N).fill(false)];
    let speed = 0.5;
    stream.position.set(3.2, 3, 0);
    scene.add(
      stream,
      simShape(T, new T.CylinderGeometry(0.18, 0.3, 0.5, 12), 0x64748b, [-3.2, -0.25, 0]),
      simShape(T, new T.BoxGeometry(1.4, 0.4, 0.5), 0x64748b, [2.6, 5.4, 0]),
      simShape(T, new T.CylinderGeometry(0.9, 0.9, 0.12, 20), 0x5aa9ff, [3.2, 0.6, 0], {
        transparent: true,
        opacity: 0.5,
      }),
    );
    scene.add(simShape(T, new T.SphereGeometry(0.3, 12, 8), 0xff2bd6, [-4.5, 6.3, 0]));
    life4Name(S, "Gas comes in", [-3.2, -1, 0], 0.8);
    life4Name(S, "Flame", [-1, 2.4, 0], 0.8);
    life4Name(S, "Tap water", [3.3, 6.3, 0], 0.8);
    life4Name(S, "Water stream", [3.3, -0.4, 0], 0.8);
    life4Name(S, "Marked dots", [-2.8, 6.3, 0], 0.8);
    camera.position.set(0, 3.8, 15);
    S.orbit.target.set(0, 3.8, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const base = () => Math.max(0, (speed - 0.55) * 3);
    const draw = (t = 0) => {
      const gap = base(),
        flick = n7Flicker(S, t);
      flame.set(-3.2, 0.4 + gap, 0, 2.8 * flick, 1.2);
      phase.forEach((p, i) => {
        // gas rises and is burned inside the flame; water falls and narrows
        const y = p * 5,
          inFlame = y > 0.4 + gap && y < 0.4 + gap + 2.8,
          spread = inFlame
            ? 0.55 * Math.sin(Math.PI * simSpan(y, 0.4 + gap, 3.2 + gap)) + 0.1
            : 0.12 + (y > 3.2 ? (y - 3.2) * 0.25 : 0);
        fl.put(i, -3.2 + jitter[i][0] * 2 * spread, y, jitter[i][1] * spread);
        fl.tint(i, pink[0][i] ? 0xff2bd6 : inFlame ? 0xfff1a8 : y > 3.2 ? 0xcbd5e1 : 0xbfe6ff);
        const wy = 5.2 - p * 4.6,
          r = simMix(0.4, 0.2, p);
        wa.put(i, 3.2 + jitter[i][1] * 2 * r, wy, jitter[i][0] * r);
        wa.tint(i, pink[1][i] ? 0xff2bd6 : 0xdbeafe);
      });
      fl.done();
      wa.done();
    };
    S.slider("Speed", [0.15, 1, 0.5, 0.01], "", (v) => {
      speed = v;
      draw();
      S.say(
        speed > 0.8
          ? "Fast gas: the flame lifts off the burner and the gas can blow it out."
          : "Both shapes stay the same while their bits keep changing. Mark some dots and watch them leave.",
      );
    });
    S.buttons([
      [
        "Mark dots",
        () => {
          phase.forEach((p, i) => {
            pink[0][i] = p > 0.3 && p < 0.6;
            pink[1][i] = p > 0.3 && p < 0.6;
          });
          draw();
        },
      ],
    ]);
    S.say("Both shapes stay the same while their bits keep changing. Mark some dots and watch them leave.");
    S.frame((dt, t) => {
      if (!S.calm)
        phase.forEach((p, i) => {
          const q = p + dt * speed * 0.22;
          if (q >= 1) pink[0][i] = pink[1][i] = false;
          phase[i] = q % 1;
        });
      draw(t);
    });
  },
};

/* ---------- Smoke in a room: crawl low ---------- */
SIMS["smoke-crawl-low"] = {
  title: "Smoke in a room: stay low",
  run(S) {
    const { T, scene, camera } = S,
      room = new T.Group(),
      layers = Array.from(
        { length: 6 },
        () =>
          new T.Mesh(
            new T.BoxGeometry(8, 1, 3.8),
            new T.MeshBasicMaterial({ color: 0x9ca3af, transparent: true, opacity: 0.2, depthWrite: false }),
          ),
      ),
      flame = n7Flame(T, scene, 0xffb02e, 0xfff1a8),
      person = new T.Group(),
      body = lifeMesh(T, new T.CapsuleGeometry(0.3, 1.2, 4, 10), lifeMat(T, 0x38bdf8, 1), [0, 1.2, 0]),
      head = lifeMesh(T, new T.SphereGeometry(0.34, 14, 10), lifeMat(T, 0xe0a97a, 1), [0, 2.3, 0]),
      windowGlass = simShape(T, new T.BoxGeometry(1.6, 1.2, 0.08), 0x7dd3fc, [-1.6, 2.8, -1.88], {
        transparent: true,
        opacity: 0.45,
      });
    let smoke = 0.65,
      pose = "stand",
      open = false;
    person.add(body, head);
    scene.add(
      room,
      person,
      ...layers,
      windowGlass,
      simShape(T, new T.BoxGeometry(8, 0.2, 3.8), 0x7c5e3c, [0, -0.1, 0]),
      simShape(T, new T.BoxGeometry(8, 5, 0.1), 0x334155, [0, 2.5, -1.95], { transparent: true, opacity: 0.55 }),
      simShape(T, new T.BoxGeometry(0.1, 5, 3.8), 0x334155, [-4, 2.5, 0], { transparent: true, opacity: 0.25 }),
      simShape(T, new T.BoxGeometry(0.1, 5, 3.8), 0x334155, [4, 2.5, 0], { transparent: true, opacity: 0.25 }),
      simShape(T, new T.BoxGeometry(8, 0.1, 3.8), 0x475569, [0, 5.05, 0], { transparent: true, opacity: 0.5 }),
      simShape(T, new T.BoxGeometry(1.3, 3.2, 0.08), 0x92400e, [2.8, 1.6, -1.88]),
      simShape(T, new T.CylinderGeometry(0.5, 0.4, 0.7, 14), 0x475569, [-3, 0.35, 0.2]),
    );
    flame.set(-3, 0.6, 0.2, 0.9, 0.55);
    life4Name(S, "Small fire", [-3, -0.8, 0], 0.8);
    life4Name(S, "Window", [-1.6, 2.8, -1.8], 0.75);
    life4Name(S, "Door", [2.8, 0.6, -1.8], 0.8);
    const smokeTag = life4Name(S, "Smoke", [-3, 4.6, 0], 0.85),
      who = life4Name(S, "Clear air here", [0, 3.2, 0], 0.8);
    camera.position.set(0, 2.9, 13.5);
    S.orbit.target.set(0, 2.9, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const draw = () => {
      const depth = 4.4 * simEase(smoke, 0, 1) * (open ? 0.55 : 1),
        floor = 5 - depth;
      layers.forEach((m, i) => {
        const h = Math.max(0.001, depth / 6);
        m.visible = depth > 0.05;
        m.scale.set(1, h, 1);
        m.position.set(0, 5 - h * (i + 0.5), 0);
        m.material.opacity = (0.2 + 0.05 * (5 - i)) * (open ? 0.7 : 1);
      });
      smokeTag.position.y = 4.5;
      smokeTag.visible = depth > 0.05;
      const crawl = pose === "crawl" || pose === "out";
      person.position.set(pose === "out" ? 2.8 : 0.8, 0, pose === "out" ? -1.4 : 0.6);
      body.rotation.z = crawl ? 1.45 : 0;
      body.position.set(crawl ? -0.7 : 0, crawl ? 0.55 : 1.2, 0);
      head.position.set(crawl ? 0.55 : 0, crawl ? 0.85 : 2.3, 0);
      const headY = crawl ? 0.85 : 2.3,
        inSmoke = headY > floor;
      who.position.set(person.position.x, crawl ? 1.9 : 3.3, 0.5);
      who.userData.set(pose === "out" ? "Safe outside" : inSmoke ? "Smoke here" : "Clear air here");
      S.say(
        pose === "out"
          ? "Crawl low to the door, then go out. Keep the door closed behind you."
          : inSmoke
            ? "Hot smoke rises and fills the room from the ceiling down. Their head is in it. Get low."
            : open
              ? "The open window lets some smoke out. The air near the floor stays clearest."
              : "Hot smoke rises, so the air near the floor stays clear longest. Crawl low to the door and go out.",
      );
    };
    S.slider("Time passes", [0, 1, 0.65, 0.01], "", (v) => ((smoke = v), draw()));
    S.buttons([
      ["Stand", () => ((pose = "stand"), draw())],
      ["Crawl", () => ((pose = "crawl"), draw())],
      ["Out", () => ((pose = "out"), draw())],
    ]);
    S.toggle("Window open", false, (v) => ((open = v), draw()));
    S.frame((dt, t) => {
      if (!S.calm) flame.set(-3, 0.6, 0.2, 0.9 * n7Flicker(S, t, 2), 0.55);
    });
  },
};

/* ---------- Why cells stay small ---------- */
SIMS["cells-stay-small"] = {
  title: "Why cells stay small",
  run(S) {
    const { T, scene, camera } = S,
      cells = Array.from({ length: 8 }, () => ({
        skin: new T.Mesh(
          new T.BoxGeometry(1, 1, 1),
          new T.MeshStandardMaterial({
            color: 0x4ade80,
            transparent: true,
            opacity: 0.42,
            roughness: 0.4,
            depthWrite: false,
          }),
        ),
        core: new T.Mesh(new T.BoxGeometry(1, 1, 1), simMat(T, 0x3b0764, 0.8)),
      })),
      bars = [0x4ade80, 0xc084fc].map((color, k) =>
        simShape(T, new T.BoxGeometry(0.9, 1, 0.9), color, [3.9 + k * 2.1, 0, 0]),
      );
    let size = 6,
      split = false;
    cells.forEach((c) => scene.add(c.skin, c.core));
    scene.add(...bars);
    const ratio = life4Name(S, "Skin per inside: 6.0", [5.2, 6.2, 0], 0.8),
      skinTag = life4Name(S, "Skin: food in", [-1, 4, 0], 0.8),
      coreTag = life4Name(S, "No food here", [-1, 2, 0], 0.7);
    life4Name(S, "Skin", [3.9, -0.8, 0], 0.75);
    life4Name(S, "Inside", [6, -0.8, 0], 0.75);
    camera.position.set(1.2, 3.3, 14.5);
    S.orbit.target.set(1.2, 3.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    const draw = () => {
      // food soaks in about one step through the skin, so only the middle of a big cell stays unfed
      const count = split ? 8 : 1,
        side = split ? size / 2 : size,
        k = 0.5,
        cube = side * k,
        deep = Math.max(0, side - 2),
        skinArea = 6 * side * side * count,
        volume = side ** 3 * count;
      cells.forEach((c, i) => {
        const x = (split ? ((i & 1) - 0.5) * (cube + 0.25) : 0) - 1,
          y = split ? (((i >> 1) & 1) - 0.5) * (cube + 0.25) : 0,
          z = split ? (((i >> 2) & 1) - 0.5) * (cube + 0.25) : 0;
        c.skin.visible = i < count;
        c.core.visible = i < count && deep > 0;
        c.skin.scale.setScalar(cube);
        c.core.scale.setScalar(deep * k);
        c.skin.position.set(x, cube / 2 + y + (split ? cube / 2 : 0), z);
        c.core.position.copy(c.skin.position);
      });
      const top = split ? cube * 2 + 0.15 : cube;
      coreTag.visible = deep > 0;
      coreTag.position.set(-1, top / 2, 0.5 + top / 2);
      skinTag.position.set(-1, top + 0.9, 0);
      const maxSkin = 1200,
        maxIn = 1000;
      bars[0].scale.y = Math.max(0.02, (skinArea / maxSkin) * 4.5);
      bars[1].scale.y = Math.max(0.02, (volume / maxIn) * 4.5);
      bars[0].position.y = bars[0].scale.y / 2;
      bars[1].position.y = bars[1].scale.y / 2;
      ratio.userData.set(`Skin per inside: ${(skinArea / volume).toFixed(1)}`);
      S.say(
        deep <= 0
          ? "Small cell: food and air soak in through her skin and reach every part."
          : split
            ? "Eight smaller cells have more skin for the same inside, so food reaches more of each one."
            : "Bigger cell: the inside grows faster than the skin, so food runs out before the middle. Try Split.",
      );
    };
    S.slider("Cell size", [1, 10, 6, 0.5], "", (v) => ((size = v), draw()));
    S.toggle("Split in 8", false, (v) => ((split = v), draw()));
  },
};

/* ---------- Microbes on and in the body ---------- */
const n7Places = [
  {
    name: "Teeth",
    at: [0, 4.35, 0.75],
    n: 46,
    color: 0xfbbf24,
    says: "Teeth: bacteria form a soft coat. Brushing wipes it away.",
  },
  { name: "Nose", at: [0, 4.65, 0.75], n: 22, color: 0x34d399, says: "Nose: a few kinds live in the warm, damp air." },
  {
    name: "Skin",
    at: [1.35, 3.3, 0.3],
    n: 28,
    color: 0xf472b6,
    says: "Skin: many kinds live here. Most do us no harm, and some keep harmful ones away.",
  },
  {
    name: "Hands",
    at: [1.35, 1.7, 0.3],
    n: 34,
    color: 0x60a5fa,
    says: "Hands: they pick up microbes from everything touched. Soap washes many off.",
  },
  {
    name: "Gut",
    at: [0, 2.6, 0.5],
    n: 70,
    color: 0xa78bfa,
    says: "Gut: the most microbes of all. Many help us use our food.",
  },
];
SIMS["microbe-map"] = {
  title: "Where microbes live on you",
  run(S) {
    const { T, scene, camera } = S,
      skin = lifeMat(T, 0xe0a97a, 0.5),
      bubble = new T.Mesh(new T.SphereGeometry(2.1, 28, 18), lifeMat(T, 0xdbeafe, 0.16, { depthWrite: false })),
      mark = new T.Mesh(
        new T.SphereGeometry(0.28, 14, 10),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9 }),
      ),
      bugs = Array.from({ length: 70 }, (_, i) => {
        const rod = i % 2 === 0,
          m = new T.Mesh(
            rod ? new T.CapsuleGeometry(0.1, 0.3, 4, 8) : new T.SphereGeometry(0.16, 10, 8),
            new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.5 }),
          );
        scene.add(m);
        return m;
      }),
      rnd = simRandom(17),
      // spread through the ball; the first few sit near the middle, so some are in view even when zoomed right in
      spots = bugs.map((_, i) => {
        let v;
        do v = [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1];
        while (Math.hypot(...v) > 1);
        return [...v.map((x) => x * (i < 8 ? 0.4 : 1)), rnd() * 3];
      }),
      tagLines = [0, 1].map(() => {
        const ln = new T.Line(
          new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]),
          new T.LineBasicMaterial({ color: 0xffffff }),
        );
        ln.frustumCulled = false;
        scene.add(ln);
        return ln;
      });
    let place = n7Places[4],
      zoom = 1.1;
    scene.add(
      bubble,
      mark,
      lifeMesh(T, new T.SphereGeometry(0.75, 20, 14), skin, [-2.4, 4.6, 0]),
      lifeMesh(T, new T.CapsuleGeometry(0.85, 1.7, 6, 14), lifeMat(T, 0xe0a97a, 0.42), [-2.4, 2.6, 0]),
      lifeMesh(T, new T.CapsuleGeometry(0.28, 1.5, 4, 10), skin, [-1.05, 2.7, 0]),
      lifeMesh(T, new T.CapsuleGeometry(0.28, 1.5, 4, 10), skin, [-3.75, 2.7, 0]),
      lifeMesh(T, new T.CapsuleGeometry(0.34, 1.9, 4, 10), skin, [-1.9, 0.0, 0]),
      lifeMesh(T, new T.CapsuleGeometry(0.34, 1.9, 4, 10), skin, [-2.9, 0.0, 0]),
      lifeMesh(T, new T.SphereGeometry(0.3, 12, 8), skin, [-1.05, 1.65, 0.1]),
      lifeMesh(T, new T.SphereGeometry(0.3, 12, 8), skin, [-3.75, 1.65, 0.1]),
      simTube(
        T,
        [
          [-3, 3.2, 0.3],
          [-1.8, 3, 0.3],
          [-3, 2.6, 0.3],
          [-1.8, 2.3, 0.3],
          [-3, 1.9, 0.3],
          [-2.4, 1.5, 0.3],
        ],
        0.17,
        lifeMat(T, 0xf9a8d4, 1),
      ),
    );
    bubble.position.set(3.1, 3.2, 0);
    life4Name(S, "A person", [-2.4, -1.4, 0], 0.8);
    const placeTag = life4Name(S, "", [-2.4, 6.1, 0], 0.85);
    life4Name(S, "Magnified", [3.1, 5.8, 0], 0.8);
    const rodTag = life4Name(S, "Rod bacteria", [0.4, 0.2, 0.6], 0.75),
      ballTag = life4Name(S, "Round bacteria", [5.9, 0.2, 0.6], 0.75);
    camera.position.set(0.4, 3.2, 15);
    S.orbit.target.set(0.4, 3.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const draw = (t = 0) => {
      const [x, y, z] = place.at,
        pulse = S.calm ? 1 : 1 + 0.25 * Math.sin(t * 5);
      mark.position.set(x - 2.4, y, z + 0.2);
      mark.scale.setScalar(pulse);
      bugs.forEach((m, i) => {
        const [a, b, c, d] = spots[i],
          fits = i < place.n && Math.hypot(a, b, c) * 1.8 * zoom < 1.8;
        m.visible = fits;
        m.position.set(3.1 + a * 1.8 * zoom, 3.2 + b * 1.8 * zoom, c * 1.8 * zoom);
        m.rotation.z = d * 2;
        m.scale.setScalar(zoom * 1.5);
        m.material.color.set(i % 2 ? 0xffffff : place.color).lerp(new T.Color(place.color), i % 2 ? 0.7 : 0);
      });
      // each name tag has a line to the first microbe of its shape that is in view
      [rodTag, ballTag].forEach((tag, odd) => {
        const i = bugs.findIndex((m, k) => m.visible && k % 2 === odd),
          line = tagLines[odd];
        tag.visible = line.visible = i >= 0;
        if (i < 0) return;
        const at = line.geometry.attributes.position;
        at.setXYZ(0, tag.position.x, tag.position.y + 0.5, 0.6);
        at.setXYZ(1, ...bugs[i].position.toArray());
        at.needsUpdate = true;
      });
    };
    const pick = (p) => {
      place = p;
      placeTag.userData.set(p.name);
      S.say(p.says);
      draw();
    };
    S.buttons(n7Places.slice(0, 3).map((p) => [p.name, () => pick(p)]));
    S.buttons(n7Places.slice(3).map((p) => [p.name, () => pick(p)]));
    S.slider("Zoom", [0.8, 2.2, 1.1, 0.05], "", (v) => ((zoom = v), draw()));
    pick(place);
    S.frame((dt, t) => draw(t));
  },
};
