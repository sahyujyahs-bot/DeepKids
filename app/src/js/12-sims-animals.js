/* 3D scenes about animals and the patterns they follow (list: app/content/3d_sims, batches 1, 3, 5 and 7). Engine and the way a scene is written: 12-sim-engine.js */
// a flat ground disc under a scene
const animalGround = (T, scene, r, color, y = 0) => {
  const g = new T.Mesh(new T.CircleGeometry(r, 48), new T.MeshStandardMaterial({ color, roughness: 1 }));
  g.rotation.x = -Math.PI / 2;
  g.position.y = y;
  scene.add(g);
  return g;
};

SIMS["tripod-walk"] = {
  title: "How an ant walks on six legs",
  run(S) {
    const { T, scene, camera } = S,
      HIP_Y = 0.85,
      UP = 0.9,
      LOW = 1.1,
      STRIDE = 0.45,
      LIFT = 0.55,
      ROW_HIP = [0.5, 0, -0.5],
      ROW_FOOT = [0.95, 0.05, -0.95],
      V = (x, y, z) => new T.Vector3(x, y, z);
    let speed = S.calm ? 0 : 1,
      phase = 0,
      held = -1,
      roll = 0,
      triOn = true,
      lastSay = "";
    S.ambient.intensity = 1.2;
    camera.position.set(1, 6.2, 7.2);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    animalGround(T, scene, 7, 0x3c4b2e);
    // marks on the ground slide backwards so the ant seems to walk forwards (she stays in the middle of the picture)
    const marks = [];
    for (let i = 0; i < 18; i++) {
      const m = new T.Mesh(new T.BoxGeometry(0.4, 0.02, 0.1), new T.MeshStandardMaterial({ color: 0x6b7f4d }));
      m.position.set(-6 + (i * 12) / 18, 0.011, ((i * 7) % 9) * 0.7 - 2.8);
      marks.push(m);
      scene.add(m);
    }
    const body = new T.Group(),
      dark = lifeMat(T, 0x3a2a22),
      ball = new T.SphereGeometry(1, 20, 14);
    body.add(
      lifeMesh(T, ball, dark, [0, 0, 0], [0.8, 0.42, 0.42]),
      lifeMesh(T, ball, dark, [1.05, 0.05, 0], [0.38, 0.36, 0.36]),
      lifeMesh(T, ball, dark, [-1.35, 0, 0], [0.95, 0.55, 0.5]),
      lifeMesh(T, ball, lifeMat(T, 0xffffff), [1.3, 0.2, 0.2], [0.07, 0.07, 0.07]),
      lifeMesh(T, ball, lifeMat(T, 0xffffff), [1.3, 0.2, -0.2], [0.07, 0.07, 0.07]),
    );
    const rodGeo = new T.CylinderGeometry(0.07, 0.07, 1, 8),
      feeler = (z) => {
        const r = new T.Mesh(rodGeo, dark);
        simLay(T, r, V(1.3, 0.25, z * 0.15), V(1.9, 0.6, z * 0.5));
        return r;
      };
    body.add(feeler(1), feeler(-1));
    scene.add(body);
    // six legs: row 0 front, 1 middle, 2 back; side +1 towards us, -1 away. Orange legs step together, then the teal legs
    const legs = [];
    for (let r = 0; r < 3; r++)
      for (const s of [1, -1]) {
        const orange = (r === 1) === (s === -1),
          mat = lifeMat(T, orange ? 0xf59e0b : 0x2dd4bf),
          up = new T.Mesh(rodGeo, mat),
          low = new T.Mesh(rodGeo, mat);
        scene.add(up, low);
        legs.push({ r, s, orange, up, low, foot: V(0, 0, 0) });
      }
    const tri = new T.Mesh(
      new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array(9), 3)),
      new T.MeshBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.55, side: T.DoubleSide }),
    );
    tri.frustumCulled = false;
    const spot = lifeMesh(T, ball, new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0.06, 0], [0.12, 0.05, 0.12]);
    scene.add(tri, spot);
    const orangeName = life4Name(S, "Orange legs", [0, 1.5, 0], 0.75),
      tealName = life4Name(S, "Teal legs", [0, 1.5, 0], 0.75),
      antName = life4Name(S, "Ant", [0, 2.0, 0], 0.75),
      feelerName = life4Name(S, "Feelers", [2.1, 1.2, 0.3], 0.75),
      triName = life4Name(S, "Feet triangle", [0, 0.3, 0], 0.75);
    life4Name(S, "Ground", [-2.8, 0.2, 2.6], 0.75);
    const kneeOf = (hip, foot, bias) => {
      const d = foot.clone().sub(hip),
        l = Math.min(d.length(), UP + LOW - 0.001),
        dir = d.normalize(),
        a = (UP * UP - LOW * LOW + l * l) / (2 * l),
        h = Math.sqrt(Math.max(UP * UP - a * a, 0)),
        perp = bias
          .clone()
          .sub(dir.clone().multiplyScalar(bias.dot(dir)))
          .normalize();
      return hip.clone().addScaledVector(dir, a).addScaledVector(perp, h);
    };
    const pose = () => {
      let grounded = 0;
      const touching = [];
      legs.forEach((lg, i) => {
        const u = (phase + (lg.orange ? 0 : 0.5)) % 1,
          xr = ROW_FOOT[lg.r];
        if (held === i) lg.foot.set(xr + 0.3, 1.5, lg.s * 0.9);
        else {
          const rel = u < 0.5 ? STRIDE * (1 - 4 * u) : -STRIDE + (u - 0.5) * 4 * STRIDE;
          lg.foot.set(xr + rel, u < 0.5 ? 0.04 : 0.04 + LIFT * Math.sin(Math.PI * (u - 0.5) * 2), lg.s * 1.4);
          if (u < 0.5) (grounded += 1), touching.push(lg.foot);
        }
      });
      const missing = held >= 0 && grounded < 3 ? legs[held].s : 0;
      roll += (missing * 0.38 - roll) * 0.2;
      body.rotation.x = roll;
      body.position.y = HIP_Y - Math.abs(roll) * 0.7;
      body.updateMatrixWorld(true);
      legs.forEach((lg) => {
        const hip = body.localToWorld(V(ROW_HIP[lg.r], -0.12, lg.s * 0.28)),
          knee = kneeOf(hip, lg.foot, V(0, 1, lg.s * 0.6));
        simLay(T, lg.up, hip, knee);
        simLay(T, lg.low, knee, lg.foot);
      });
      const A = legs.find((l) => l.orange && l.r === 1),
        B = legs.find((l) => !l.orange && l.r === 1);
      antName.position.set(body.position.x - 0.2, body.position.y + 1.1, 0);
      feelerName.position.set(2.1, body.position.y + 0.35, 0.3);
      orangeName.position.copy(A.foot).add(V(0, 0.5, 0.2));
      tealName.position.copy(B.foot).add(V(0, 0.5, -0.2));
      tri.visible = triName.visible = triOn && touching.length === 3;
      if (tri.visible) {
        const p = tri.geometry.attributes.position;
        touching.forEach((f, k) => p.setXYZ(k, f.x, 0.025, f.z));
        p.needsUpdate = true;
        triName.position.set(
          (touching[0].x + touching[1].x + touching[2].x) / 3,
          0.4,
          (touching[0].z + touching[1].z + touching[2].z) / 3 + 0.5,
        );
      }
      return held < 0 ? "walk" : grounded < 3 ? "tip" : "three";
    };
    const words = {
      walk: "Orange legs step, then teal legs. Three feet are always down, so she does not tip.",
      three: "One leg is up, but three feet are down now. Wait a moment: the other three will step.",
      tip: "One leg is up, so only two feet hold her. She tips! A real ant would change how she steps.",
    };
    S.frame((dt) => {
      phase = (phase + dt * speed * 0.7) % 1;
      marks.forEach((m) => {
        m.position.x -= dt * speed * 0.7 * 4 * STRIDE;
        if (m.position.x < -6) m.position.x += 12;
      });
      const k = pose(),
        say = words[k] + (triOn && k === "walk" ? " Yellow triangle: where three feet hold her." : "");
      if (say !== lastSay) S.say((lastSay = say));
    });
    S.slider("Speed", [0, 2, S.calm ? 0 : 1, 0.1], "", (v) => (speed = v));
    const [step, hold] = S.buttons([
      ["One step", () => (phase = (phase + 0.125) % 1)],
      ["Lift a leg", () => ((held = held < 0 ? 0 : -1), (hold.textContent = held < 0 ? "Lift a leg" : "Put it down"))],
    ]);
    step.title = "Move on a little";
    S.toggle("Show feet triangle", true, (on) => (triOn = on));
    life4Lift(S);
  },
};

SIMS["why-small"] = {
  title: "Why small animals can breathe through their skin",
  run(S) {
    const { T, scene, camera } = S,
      TICK = 1 / 30,
      DENSITY = 0.12, // oxygen dots per lattice spot in the water around the body
      NEED = 0.08, // how much of its fuel a cell uses each second
      GIVE = 0.35, // fuel one oxygen dot gives
      LOW = 0.3,
      RED = new T.Color(0xe0583a),
      GREEN = new T.Color(0x3fbf6a),
      group = new T.Group(),
      colour = new T.Color();
    let n = 6,
      cut = true,
      nums = false,
      play = !S.calm,
      acc = 0,
      sayAt = 0,
      fuel,
      cells,
      px,
      py,
      pz,
      dots,
      playBtn;
    scene.add(group);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 40;
    const airName = life4Name(S, "Oxygen dots", [0, 0, 0]),
      cellName = life4Name(S, "Cells: red = short", [0, 0, 0]),
      LOOK = new T.Vector3(5, 6, 11).normalize();
    const lo = -3,
      hiOf = () => n + 2,
      put = (k) =>
        dots.geometry.attributes.position.setXYZ(k, px[k] - (n - 1) / 2, py[k] - (n - 1) / 2, pz[k] - (n - 1) / 2),
      inside = (x, y, z) => x >= 0 && y >= 0 && z >= 0 && x < n && y < n && z < n,
      respawn = (k) => {
        const hi = hiOf(),
          rnd = () => lo + Math.floor(Math.random() * (hi - lo + 1)),
          face = Math.floor(Math.random() * 6),
          at = [rnd(), rnd(), rnd()];
        at[face >> 1] = face % 2 ? hi : lo;
        [px[k], py[k], pz[k]] = at;
        put(k);
      },
      place = () => {
        const half = Math.ceil(n / 2),
          m = new T.Matrix4();
        let i = 0;
        for (let x = 0; x < n; x++)
          for (let y = 0; y < n; y++)
            for (let z = 0; z < n; z++) {
              const hide = cut && x >= half && z >= half;
              m.makeScale(hide ? 0 : 0.88, hide ? 0 : 0.88, hide ? 0 : 0.88).setPosition(
                x - (n - 1) / 2,
                y - (n - 1) / 2,
                z - (n - 1) / 2,
              );
              cells.setMatrixAt(i++, m);
            }
        cells.instanceMatrix.needsUpdate = true;
      },
      paint = () => {
        for (let i = 0; i < fuel.length; i++) {
          colour.copy(RED).lerp(GREEN, Math.min(1, fuel[i] / 0.6));
          cells.setColorAt(i, colour);
        }
        cells.instanceColor.needsUpdate = true;
      },
      build = (size) => {
        n = size;
        for (const o of [...group.children]) o.geometry?.dispose(), o.material?.dispose(), group.remove(o);
        fuel = new Float32Array(n ** 3).fill(0.8);
        cells = new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), new T.MeshStandardMaterial({ roughness: 0.6 }), n ** 3);
        const N = Math.round(DENSITY * (n + 6) ** 3);
        [px, py, pz] = [new Int16Array(N), new Int16Array(N), new Int16Array(N)];
        dots = new T.Points(
          new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array(N * 3), 3)),
          new T.PointsMaterial({ color: 0xfff2a8, size: 0.32 }),
        );
        dots.frustumCulled = false;
        for (let k = 0; k < N; k++) {
          do respawn(k);
          while (inside(px[k], py[k], pz[k]));
        }
        group.add(cells, dots);
        place();
        paint();
        // the view is as far as the body is big, with the body lifted clear of the text panel
        const d = 8 + 1.8 * n,
          k = d / 10.5;
        S.orbit.target.set(0, -0.145 * d, 0);
        camera.position.copy(LOOK).multiplyScalar(d).add(S.orbit.target);
        for (const [tag, y] of [
          [airName, n / 2 + 1.2],
          [cellName, -n / 2 - 1.8],
        ]) {
          tag.userData.k = tag.userData.k || 1;
          tag.scale.multiplyScalar(k / tag.userData.k);
          tag.userData.tw *= k / tag.userData.k;
          tag.userData.k = k;
          tag.position.set(0, y, 0);
        }
      },
      tick = () => {
        const hi = hiOf(),
          N = px.length;
        for (let k = 0; k < N; k++) {
          const a = Math.floor(Math.random() * 6),
            d = a % 2 ? 1 : -1,
            at = [px[k], py[k], pz[k]];
          at[a >> 1] += d;
          if (at.some((v) => v < lo || v > hi)) continue;
          [px[k], py[k], pz[k]] = at;
          if (inside(...at)) {
            const c = (at[0] * n + at[1]) * n + at[2];
            if (fuel[c] < 0.95) {
              fuel[c] = Math.min(1, fuel[c] + GIVE);
              respawn(k);
              continue;
            }
          }
          put(k);
        }
        for (let c = 0; c < fuel.length; c++) fuel[c] = Math.max(0, fuel[c] - NEED * TICK);
        dots.geometry.attributes.position.needsUpdate = true;
      },
      words = () => {
        const hungry = fuel.filter((f) => f < LOW).length,
          main =
            hungry === 0
              ? "Every cell gets enough oxygen: a small body has plenty of skin for its few cells."
              : `${hungry} of ${n ** 3} cells are short of oxygen (red): the ones in the middle are far from the skin.`;
        S.say(
          `${main} ${nums ? `Skin squares: ${6 * n * n}. Cells: ${n ** 3}. Skin per cell: ${(6 / n).toFixed(1)}.` : "Dots and cells are drawn huge, not to scale."}`,
        );
      };
    S.frame((dt) => {
      if (play) {
        acc += dt;
        for (let i = 0; i < 3 && acc >= TICK; i++, acc -= TICK) tick();
        acc = Math.min(acc, TICK);
        paint();
      }
      sayAt -= dt;
      if (sayAt <= 0) words(), (sayAt = 0.5);
    });
    S.slider("Side of the body", [1, 8, 6, 1], " cells", (v) => (build(v), (sayAt = 0)));
    playBtn = S.buttons([
      [play ? "Pause" : "Play", () => ((play = !play), (playBtn[0].textContent = play ? "Pause" : "Play"))],
      [
        "Let time pass",
        () => {
          for (let i = 0; i < 90; i++) tick();
          paint();
          sayAt = 0;
        },
      ],
    ]);
    S.toggle("Cut it open", true, (on) => ((cut = on), place()));
    S.toggle("Show the numbers", false, (on) => ((nums = on), (sayAt = 0)));
  },
};

SIMS["frog-cycle"] = {
  title: "From frogspawn to frog",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 20, 14),
      rod = new T.CylinderGeometry(0.1, 0.1, 1, 8),
      V = (x, y, z) => new T.Vector3(x, y, z),
      skin = lifeMat(T, 0x6b7a2f),
      belly = lifeMat(T, 0xc9d28a),
      gillMat = lifeMat(T, 0xe0524a);
    let week = 0,
      wiggle = 0;
    camera.position.set(1, 5.2, 9.6);
    S.orbit.target.set(1, 1.4, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    // a pond: water you can see into, a muddy bed and a stone to climb out onto
    const water = new T.Mesh(
      new T.BoxGeometry(8, 1.9, 4),
      new T.MeshStandardMaterial({ color: 0x2f7fb8, transparent: true, opacity: 0.35, roughness: 0.2 }),
    );
    water.position.set(0, 0.95, 0);
    const bed = lifeMesh(T, new T.BoxGeometry(8, 0.2, 4), lifeMat(T, 0x5b4a33), [0, -0.1, 0]),
      stone = lifeMesh(T, new T.CylinderGeometry(0.8, 1.1, 1.7, 14), lifeMat(T, 0x8a8f96), [3.2, 0.85, 0]);
    scene.add(bed, water, stone);
    // frogspawn: eggs in jelly (each black dot is a tiny frog growing)
    const spawn = new T.Group(),
      eggs = [];
    for (let i = 0; i < 34; i++) {
      const a = i * 2.4,
        r = 0.12 * Math.sqrt(i + 1) * 1.6,
        pos = [Math.cos(a) * r, 0.2 + ((i * 37) % 10) * 0.035, Math.sin(a) * r];
      spawn.add(lifeMesh(T, ball, lifeMat(T, 0xdff4ff, 0.45), pos, [0.2, 0.2, 0.2]));
      const core = lifeMesh(T, ball, lifeMat(T, 0x151515), pos, [0.08, 0.08, 0.08]);
      eggs.push(core);
      spawn.add(core);
    }
    spawn.position.set(-1, 0.1, 0);
    scene.add(spawn);
    // the animal: one body that changes
    const frog = new T.Group(),
      body = lifeMesh(T, ball, skin, [0, 0, 0], [1, 0.6, 0.7]),
      tail = lifeMesh(T, ball, lifeMat(T, 0x7c8a3c), [-1, 0, 0], [1, 0.25, 0.05]),
      eyes = [1, -1].map((s) => lifeMesh(T, ball, lifeMat(T, 0x111111), [0.6, 0.35, s * 0.3], [0.1, 0.1, 0.1])),
      gills = [1, -1].map((s) => {
        const g = new T.Group();
        for (let k = 0; k < 3; k++)
          g.add(lifeMesh(T, ball, gillMat, [0.3, 0.1 * (k - 1), s * 0.1 * k], [0.05, 0.05, 0.28]));
        return g;
      }),
      hind = [1, -1].map((s) => ({ s, up: new T.Mesh(rod, skin), low: new T.Mesh(rod, skin) })),
      front = [1, -1].map((s) => ({ s, up: new T.Mesh(rod, skin), low: new T.Mesh(rod, skin) }));
    gills.forEach((g, i) => g.position.set(0.55, 0.05, (i ? -1 : 1) * 0.5));
    frog.add(body, tail, lifeMesh(T, ball, belly, [0.15, -0.18, 0], [0.8, 0.35, 0.55]), ...eyes, ...gills);
    for (const l of [...hind, ...front]) frog.add(l.up, l.low);
    scene.add(frog);
    const name = life4Name(S, "Frogspawn", [0, 2.8, 0], 0.8),
      jellyName = life4Name(S, "Tiny frogs in jelly", [0.6, 1.6, 1], 0.7),
      // the names of the body parts stand at the sides of the animal
      partName = (text, dx, dy) => Object.assign(life4Name(S, text, [0, 0, 1], 0.7), { dx, dy }),
      parts = [
        partName("Gills", 1.9, 0.5),
        partName("Front legs", 2.1, -0.5),
        partName("Tail", -1.9, 0.3),
        partName("Back legs", -2.1, -0.6),
      ];
    life4Name(S, "Water", [-3.2, 1.7, 2.1], 0.7);
    life4Name(S, "Mud", [-3.2, -0.5, 2.1], 0.7);
    life4Name(S, "Stone", [3.2, 0.25, 1.4], 0.7);
    const legs = (set, hip, size, bend) =>
      set.forEach(({ s, up, low }) => {
        const h = V(hip[0], hip[1], s * hip[2]),
          knee = h.clone().add(V(-bend * size, -0.1 * size, s * 0.9 * size)),
          foot = knee.clone().add(V(bend * 0.5 * size, -0.8 * size, s * 0.3 * size));
        simLay(T, up, h, knee);
        simLay(T, low, knee, foot);
        up.visible = low.visible = size > 0.05;
      });
    const stage = (w) =>
      w < 1
        ? ["Frogspawn", "The eggs are in jelly. Each black dot is a tiny frog, starting to grow."]
        : w < 2.5
          ? ["Hatchling", "The tadpole has hatched. They breathe with feathery gills on the outside."]
          : w < 5
            ? ["Tadpole", "Gills are inside now. They swim with their tail and eat water plants."]
            : w < 10
              ? ["Tadpole with legs", "Back legs grow first, then front legs. Lungs begin to grow inside."]
              : w < 13
                ? ["Froglet", "Their tail is shrinking. The body takes it back in. It does not fall off."]
                : ["Frog", "A young frog breathes air with lungs and climbs out. Times differ for each kind of frog."];
    const draw = () => {
      const m = simSpan(week, 8, 14),
        size = 0.3 + 0.5 * simSpan(week, 1, 10),
        out = simSpan(week, 12.5, 14);
      spawn.visible = week < 1.15;
      eggs.forEach((e) => e.scale.setScalar(0.08 + 0.06 * Math.min(1, week)));
      frog.visible = week >= 1;
      frog.scale.setScalar(size * (0.8 + 0.2 * simSpan(week, 1, 1.4)));
      body.scale.set(1 - 0.1 * m, 0.6 + 0.2 * m, 0.7 + 0.2 * m);
      const tailLen = 1.5 * (1 - simSpan(week, 10.5, 13.5));
      tail.visible = tailLen > 0.03;
      tail.scale.set(Math.max(tailLen, 0.01) * 0.7, 0.3 * Math.min(1, tailLen), 0.05);
      tail.position.set(-0.8 - tailLen * 0.65, 0, 0);
      tail.rotation.y = Math.sin(wiggle) * 0.35;
      eyes.forEach((e, i) => e.position.set(0.55, 0.35 + 0.15 * m, (i ? -1 : 1) * (0.3 + 0.1 * m)));
      gills.forEach((g) => g.scale.setScalar(0.001 + Math.max(0, 1 - simSpan(week, 2, 3.5)) * Math.min(1, week - 0.9)));
      legs(hind, [-0.5, -0.2, 0.45], 0.9 * simSpan(week, 5, 9), 1);
      legs(front, [0.35, -0.2, 0.4], 0.55 * simSpan(week, 9, 10.5), -0.5);
      frog.position.set(
        week < 1.15 ? -1 : -1 + 1.2 * Math.min(1, (week - 1.15) / 3) + 3 * out,
        0.9 + 1.5 * out - 0.25 * (1 - out) * Math.sin(week),
        1.2 * Math.sin(week * 0.6) * (1 - out),
      );
      frog.rotation.y = Math.sin(week * 0.6) * 0.3;
      const [label, words] = stage(week);
      name.userData.set(label);
      name.position.set(frog.visible ? frog.position.x : -1, 3.2, 0);
      jellyName.visible = spawn.visible;
      const there = [gills[0].scale.x > 0.3, front[0].up.visible, tail.visible, hind[0].up.visible];
      parts.forEach((t, i) => {
        t.visible = frog.visible && there[i];
        t.position.set(frog.position.x + t.dx, frog.position.y + t.dy, 1);
      });
      S.say(`Week ${+week.toFixed(1)}: ${words} Drawn simply; real frogs differ.`);
    };
    S.frame((dt) => {
      if (!S.calm) wiggle += dt * 7;
      if (frog.visible && !S.calm) tail.rotation.y = Math.sin(wiggle) * 0.35;
    });
    const time = S.slider("Time", [0, 14, 0, 0.1], " weeks", (v) => ((week = v), draw()));
    S.buttons([
      ["Hatch", () => time.set(1.2)],
      ["Back legs", () => time.set(7)],
      ["Frog", () => time.set(14)],
    ]);
    life4Lift(S);
  },
};

SIMS["butterfly-cycle"] = {
  title: "A Common Lime butterfly grows up",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 20, 14),
      disc = new T.CircleGeometry(1, 28),
      V = (x, y, z) => new T.Vector3(x, y, z),
      green = lifeMat(T, 0x4f8f3a),
      EGG = 4,
      GROWN = 24,
      EMERGE = 36;
    let day = 0,
      inside = false,
      flap = 0,
      lastSay = "";
    camera.position.set(0, 2.2, 7.4);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 12;
    S.ambient.intensity = 1.3;
    // a lime twig with leaves
    const twig = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1, 8), lifeMat(T, 0x6b4a2b));
    simLay(T, twig, V(-3.4, 0.7, 0), V(3.4, 1.1, 0));
    scene.add(twig);
    for (const [x, z, a] of [
      [-2.2, 0.6, 0.2],
      [-0.4, -0.7, -0.3],
      [1.8, 0.7, 0.1],
      [2.9, -0.5, -0.2],
    ]) {
      const leaf = lifeMesh(T, ball, green, [x, 0.9 + x * 0.05, z], [0.8, 0.04, 0.4]);
      leaf.rotation.y = a;
      scene.add(leaf);
    }
    const onTwig = (x, lift) => V(x, 0.7 + ((x + 3.4) / 6.8) * 0.4 + lift, 0);
    // egg
    const egg = lifeMesh(T, ball, lifeMat(T, 0xf3e9a6), [-2.3, 1.05, 0.6], [0.14, 0.14, 0.14]);
    // caterpillar: a chain of rings
    const rings = [],
      cat = new T.Group();
    for (let i = 0; i < 9; i++) {
      const r = lifeMesh(T, ball, lifeMat(T, 0x5a4a2e), [0, 0, 0]);
      rings.push(r);
      cat.add(r);
    }
    // chrysalis hanging from the twig, with a see-through shell and the parts being built inside
    const chrys = new T.Group(),
      shellMat = lifeMat(T, 0x8aa05a, 0.99),
      shell = lifeMesh(T, ball, shellMat, [0, -0.5, 0], [0.26, 0.55, 0.26]),
      thread = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 0.25, 6), lifeMat(T, 0x555555)),
      innerBody = lifeMesh(T, ball, lifeMat(T, 0xf0e2a0), [0, -0.55, 0], [0.14, 0.4, 0.14]),
      buds = [1, -1].map((s) => lifeMesh(T, ball, lifeMat(T, 0xf59e0b), [s * 0.12, -0.5, 0.05], [0.02, 0.3, 0.12])),
      inner = new T.Group();
    thread.position.y = 0.12;
    inner.add(innerBody, ...buds);
    chrys.add(shell, thread, inner);
    chrys.position.copy(onTwig(1, -0.05));
    // butterfly: body along x, wings out to both sides
    const bf = new T.Group(),
      black = lifeMat(T, 0x1c1c1c),
      wings = [1, -1].map((s) => {
        const w = new T.Group(),
          part = (rx, rz, x, z, mat, y) => {
            const m = new T.Mesh(disc, mat);
            m.rotation.x = -Math.PI / 2;
            m.scale.set(rx, rz, 1);
            m.position.set(x, y, s * z);
            return m;
          };
        w.add(
          part(0.55, 0.9, 0.15, 0.75, new T.MeshStandardMaterial({ color: 0x1c1c1c, side: T.DoubleSide }), 0),
          part(0.4, 0.55, -0.55, 0.45, new T.MeshStandardMaterial({ color: 0x242424, side: T.DoubleSide }), 0.005),
          part(0.14, 0.2, 0.2, 0.9, new T.MeshStandardMaterial({ color: 0xf3e08a, side: T.DoubleSide }), 0.01),
          part(0.12, 0.17, 0.35, 0.55, new T.MeshStandardMaterial({ color: 0xf3e08a, side: T.DoubleSide }), 0.01),
          part(0.12, 0.15, -0.55, 0.6, new T.MeshStandardMaterial({ color: 0xf59e0b, side: T.DoubleSide }), 0.012),
        );
        w.userData.s = s;
        return w;
      });
    bf.add(
      lifeMesh(T, ball, black, [0, 0, 0], [0.45, 0.09, 0.09]),
      lifeMesh(T, ball, black, [0.5, 0.02, 0], [0.12, 0.1, 0.1]),
      lifeMesh(T, ball, black, [-0.55, 0, 0], [0.4, 0.07, 0.07]),
      ...wings,
    );
    bf.setRotationFromMatrix(new T.Matrix4().makeBasis(V(0, 1, 0), V(0, 0, 1), V(1, 0, 0)));
    scene.add(egg, cat, chrys, bf);
    const name = life4Name(S, "Egg", [0, 2.8, 0], 0.9),
      wingName = life4Name(S, "Wings", [0, 0, 0], 0.8),
      budName = life4Name(S, "Growing wings", [0, 0, 0], 0.8);
    life4Name(S, "Lime twig", [3, 0.3, 0.5], 0.8);
    life4Name(S, "Lime leaf", [-2.2, 0.4, 0.9], 0.8);
    const buttons = [];
    const stageOf = (d) => (d < EGG ? 0 : d < GROWN ? 1 : d < EMERGE ? 2 : 3);
    const SAY = [
      "A Common Lime butterfly lays a tiny egg on a lime leaf. The egg is drawn much bigger than real.",
      "The caterpillar eats leaves and grows, shedding their skin. Young ones look like bird droppings.",
      "Inside the chrysalis the body is taken apart and built again. Small groups of waiting cells grow into wings, legs and eyes.",
      "The butterfly crawls out, pumps up their wings and lets them dry. Then they fly off to find nectar.",
    ];
    const draw = () => {
      const st = stageOf(day),
        g = simSpan(day, EGG, GROWN),
        p = simSpan(day, GROWN, EMERGE),
        fly = simSpan(day, EMERGE, EMERGE + 3),
        x = -2.3 + 3.3 * g;
      egg.visible = st === 0;
      cat.visible = st === 1;
      chrys.visible = st === 2;
      bf.visible = st === 3;
      const size = 0.08 + 0.2 * g;
      rings.forEach((r, i) => {
        const bump = 1 + 0.1 * Math.sin(i + (S.calm ? 0 : flap * 3));
        r.position.copy(onTwig(x - i * size * 1.25, size * 0.9 * bump));
        r.scale.setScalar(size * (i === 0 ? 1.05 : 1) * (i === 0 ? 1 : 0.95));
        r.material.color.setHex(i === 0 ? 0x2b2b2b : g > 0.6 ? 0x6faa3f : i % 2 ? 0x5a4a2e : 0xe8e2d0);
      });
      shellMat.opacity = inside ? 0.25 : 1 - 0.7 * simSpan(p, 0.8, 1);

      shell.visible = true;
      inner.visible = inside || p > 0.8;
      innerBody.scale.set(0.14, 0.4 - 0.1 * p, 0.14);
      buds.forEach(
        (b, i) =>
          b.scale.set(0.02 + 0.07 * p, 0.12 + 0.28 * p, 0.04 + 0.1 * p) &&
          (b.position.x = (i ? -1 : 1) * (0.1 + 0.05 * p)),
      );
      bf.position.set(1.1 + 0.9 * fly, 1.4 + 0.4 * fly + (S.calm ? 0 : 0.12 * Math.sin(flap * 0.7) * fly), 0.4 * fly);
      bf.scale.setScalar(0.35 + 0.65 * simSpan(day, EMERGE, EMERGE + 1.5));
      wings.forEach((w) => (w.rotation.x = w.userData.s * (0.3 + (S.calm ? 0.4 : 0.55 + 0.55 * Math.sin(flap * 2.2)))));
      name.userData.set(["Egg", "Caterpillar", "Chrysalis", "Butterfly"][st]);
      const at = [egg.position, rings[0].position, chrys.position, bf.position][st];
      name.position.set(at.x, at.y + (st === 3 ? 1.6 : 1.1), at.z);
      wingName.visible = st === 3;
      wingName.position.set(bf.position.x + 1.7, bf.position.y - 0.3, bf.position.z + 0.7);
      budName.visible = st === 2 && inside;
      budName.position.set(chrys.position.x + 1.5, chrys.position.y + 0.3, 0.5);
      const say = `${SAY[st]} Day ${Math.round(day)}.`;
      if (say !== lastSay) S.say((lastSay = say));
      buttons.forEach((b, i) => b?.setAttribute("aria-pressed", i === st));
    };
    S.frame((dt) => {
      if (!S.calm) flap += dt;
      draw();
    });
    const time = S.slider("Time", [0, 46, 0, 0.5], " days", (v) => (day = v));
    buttons.push(
      ...S.buttons(
        [
          ["Egg", 1],
          ["Caterpillar", 14],
          ["Chrysalis", 30],
          ["Butterfly", 42],
        ].map(([label, d]) => [label, () => time.set(d)]),
      ),
    );
    S.toggle("See inside the chrysalis", false, (on) => (inside = on));
    life4Lift(S);
  },
};

SIMS["shell-grower"] = {
  title: "How a snail's shell grows",
  run(S) {
    const { T, scene, camera } = S,
      TURNS = 4.5,
      SEG = 220,
      RING = 16,
      R0 = 0.3,
      V = (x, y, z) => new T.Vector3(x, y, z),
      group = new T.Group(),
      shellMat = new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, side: T.DoubleSide }),
      ball = new T.SphereGeometry(1, 16, 12),
      skin = lifeMat(T, 0xc9a99a),
      blob = lifeMesh(T, ball, skin, [0, 0, 0]),
      stalks = [1, -1].map(() => new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), skin));
    let growth = 2,
      rise = 0.8,
      equal = false,
      shell,
      snailName,
      oldName,
      shellName,
      spots = [V(0, 0, 0), V(0, 0, 0), V(0, 0, 0)]; // where each name stands, on the shell (turns with it)
    group.add(blob, ...stalks);
    scene.add(group);
    camera.position.set(4, 5, 9);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 20;
    const build = () => {
      if (shell) group.remove(shell), shell.geometry.dispose();
      const pos = [],
        col = [],
        idx = [],
        a = new T.Color(0xe9c48d),
        b = new T.Color(0xb98550);
      let end, ender, endR, mid;
      for (let i = 0; i <= SEG; i++) {
        const th = (i / SEG) * TURNS * 2 * Math.PI,
          R = equal ? R0 * (1 + ((growth - 1) * th) / (2 * Math.PI)) : R0 * growth ** (th / (2 * Math.PI)),
          rho = equal ? 0.5 * R0 * (growth - 1) + 0.05 : 0.3 * R,
          er = V(Math.cos(th), 0, Math.sin(th)),
          c = er
            .clone()
            .multiplyScalar(R)
            .add(V(0, rise * R, 0));
        for (let j = 0; j <= RING; j++) {
          const f = (j / RING) * 2 * Math.PI,
            p = c
              .clone()
              .addScaledVector(er, rho * Math.cos(f))
              .add(V(0, rho * Math.sin(f), 0));
          pos.push(p.x, p.y, p.z);
          const k = Math.floor((i / SEG) * TURNS * 6) % 2 ? a : b;
          col.push(k.r, k.g, k.b);
        }
        if (i)
          for (let j = 0; j < RING; j++) {
            const q = (i - 1) * (RING + 1) + j;
            idx.push(q, q + RING + 1, q + 1, q + 1, q + RING + 1, q + RING + 2);
          }
        (end = c), (ender = V(-Math.sin(th), 0, Math.cos(th))), (endR = rho);
        if (i === Math.floor(SEG * 0.6)) mid = c.clone().add(V(0, rho * 1.1, 0));
      }
      const g = new T.BufferGeometry();
      g.setAttribute("position", new T.Float32BufferAttribute(pos, 3));
      g.setAttribute("color", new T.Float32BufferAttribute(col, 3));
      g.setIndex(idx);
      g.computeVertexNormals();
      shell = new T.Mesh(g, shellMat);
      group.add(shell);
      // the snail: a soft body in the open end, with two feelers
      const body = end.clone().addScaledVector(ender, endR * 0.9);
      blob.position.copy(body);
      blob.scale.set(endR * 0.9, endR * 0.7, endR * 0.7);
      stalks.forEach((s, i) => {
        const base = body.clone().add(V(0, endR * 0.6, (i ? -1 : 1) * endR * 0.3));
        simLay(T, s, base, base.clone().add(V(endR * 0.25, endR * 0.9, (i ? -1 : 1) * endR * 0.2)));
        s.scale.x = s.scale.z = endR * 2;
      });
      g.computeBoundingBox();
      const centre = g.boundingBox.getCenter(V(0, 0, 0)),
        size = g.boundingBox.getSize(V(0, 0, 0)).length();
      group.scale.setScalar(9 / size);
      group.position.copy(centre).multiplyScalar(-9 / size);
      spots[0] = body.clone().add(V(0, endR * 2.2, 0));
      spots[1] = V(R0, rise * R0, 0);
      spots[2] = mid;
    };
    snailName = life4Name(S, "Snail", [0, 0, 0], 0.8);
    oldName = life4Name(S, "Oldest turn", [0, 0, 0], 0.8);
    shellName = life4Name(S, "Shell", [0, 0, 0], 0.8);
    const say = () => {
      const flat = rise < 0.15 ? " Flat, like a pond snail's coil." : rise > 0.9 ? " Tall, like a spire." : "";
      S.say(
        equal
          ? "Equal gaps: the tube stays the same width, so this is a coiled rope, not a shell."
          : `Every turn is the same shape, only bigger: the snail adds the same fraction each turn, and never leaves their shell.${flat}`,
      );
      shellName.userData.set(equal ? "Rope coil" : "Shell");
    };
    S.slider("Grows each turn", [1.2, 3, 1.7, 0.1], "×", (v) => ((growth = v), build(), say()));
    S.slider("Flat or tall", [0, 1.2, 0.8, 0.05], "", (v) => ((rise = v), build(), say()));
    S.toggle("Equal gaps (not a shell)", false, (on) => ((equal = on), build(), say()));
    S.frame((dt) => {
      if (!S.calm) group.rotation.y += dt * 0.25;
      group.updateMatrixWorld(true);
      [snailName, oldName, shellName].forEach((tag, i) =>
        tag.position.copy(group.localToWorld(spots[i].clone())).add(V(0, [0.6, 0.4, 1.1][i], 0)),
      );
    });
    life4Lift(S);
  },
};

SIMS["sunflower-packing"] = {
  title: "Packing seeds in a sunflower",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 700,
      SIZE = 0.16,
      seeds = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), new T.MeshStandardMaterial({ roughness: 0.6 }), MAX),
      m = new T.Matrix4(),
      c = new T.Color();
    let angle = 137.5,
      count = 420,
      arms = 0;
    camera.position.set(0, 15.5, 7);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 26;
    animalGround(T, scene, 4.4, 0x4a3320, -0.05);
    scene.add(seeds);
    // petals round the edge
    const petals = new T.InstancedMesh(
      new T.SphereGeometry(1, 10, 8),
      new T.MeshStandardMaterial({ color: 0xf5b800, roughness: 0.7 }),
      34,
    );
    for (let i = 0; i < 34; i++) {
      const a = (i / 34) * 2 * Math.PI;
      m.makeRotationY(-a).setPosition(Math.cos(a) * 4.7, -0.1, Math.sin(a) * 4.7);
      m.multiply(new T.Matrix4().makeScale(0.8, 0.05, 0.28));
      petals.setMatrixAt(i, m);
    }
    scene.add(petals);
    life4Name(S, "Petals", [3.8, 0.2, -4.9], 0.9);
    life4Name(S, "Seeds", [0, 0.3, 0.3], 0.9);
    life4Name(S, "Soil", [-4.4, 0.2, 4.2], 0.9);
    const armName = life4Name(S, "Colours: 13 arms", [-2.6, 0.3, -5.6], 0.9);
    const draw = () => {
      const turn = (angle * Math.PI) / 180;
      seeds.count = count;
      for (let i = 0; i < count; i++) {
        const r = SIZE * 1.18 * Math.sqrt(i + 0.5),
          a = i * turn;
        m.makeScale(SIZE, SIZE * 0.55, SIZE).setPosition(Math.cos(a) * r, 0.02, Math.sin(a) * r);
        seeds.setMatrixAt(i, m);
        if (arms) c.setHSL((i % arms) / arms, 0.85, 0.5);
        else c.setHSL(0.1 - 0.05 * (r / 4), 0.8, 0.22 + 0.2 * (i / MAX));
        seeds.setColorAt(i, c);
      }
      seeds.instanceMatrix.needsUpdate = seeds.instanceColor.needsUpdate = true;
      armName.visible = arms > 0;
      armName.userData.set(`Colours: ${arms} arms`);
      let rays = 0;
      for (let q = 1; q <= 10 && !rays; q++)
        if (Math.abs((angle * q) / 360 - Math.round((angle * q) / 360)) < 0.012) rays = q;
      S.say(
        Math.abs(angle - 137.51) < 0.4
          ? "No gaps, no straight rays: the seeds fill the head evenly. Curved arms count 13, 21, 34 (Fibonacci). The plant does not count: a new seed takes the roomiest place."
          : rays
            ? `Only ${rays} straight rays, with big gaps: wasted space. Try 137.5°.`
            : "Gaps and curved arms show. Try 137.5° to see the seeds fill the head evenly.",
      );
    };
    S.slider("Turn between seeds", [90, 180, 137.5, 0.1], "°", (v) => ((angle = v), draw()));
    S.slider("Seeds so far", [30, MAX, count, 10], "", (v) => ((count = v), draw()));
    const btns = S.buttons(
      [
        ["Plain", 0],
        ["13 arms", 13],
        ["21 arms", 21],
        ["34 arms", 34],
      ].map(([label, k]) => [
        label,
        () => {
          arms = k;
          draw();
        },
      ]),
    );
    btns[1].title = "Colour seeds by their number, 13 groups";
    life4Lift(S);
  },
};

// milligrams of oxygen that a litre of fresh water can hold at the surface (sea level), by temperature in °C
const WATER_OXYGEN = [
  [0, 14.6],
  [10, 11.3],
  [20, 9.1],
  [30, 7.5],
  [40, 6.4],
];
const waterOxygen = (c) => {
  let i = 0;
  while (i < WATER_OXYGEN.length - 2 && c > WATER_OXYGEN[i + 1][0]) i++;
  const [t0, o0] = WATER_OXYGEN[i],
    [t1, o1] = WATER_OXYGEN[i + 1];
  return o0 + ((o1 - o0) * (c - t0)) / (t1 - t0);
};

SIMS["water-air"] = {
  title: "Air hidden in water",
  run(S) {
    const { T, scene, camera } = S,
      W = 5,
      H = 2.6,
      D = 2.2,
      MAX = 110,
      ball = new T.SphereGeometry(1, 16, 12),
      water = new T.Mesh(
        new T.BoxGeometry(W, H, D),
        new T.MeshStandardMaterial({ color: 0x3f8fd0, transparent: true, opacity: 0.28, roughness: 0.2 }),
      ),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(W + 0.1, H + 0.3, D + 0.1)),
        new T.LineBasicMaterial({ color: 0xcfe6ff }),
      ),
      x = new Float32Array(MAX),
      y = new Float32Array(MAX),
      z = new Float32Array(MAX),
      state = new Uint8Array(MAX), // 0 not there, 1 dissolved, 2 rising out as a bubble
      dots = new T.Points(
        new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array(MAX * 3), 3)),
        new T.PointsMaterial({ color: 0xffffff, size: 0.16 }),
      );
    let temp = 20,
      nums = false,
      t = 0,
      fishY = 0.2,
      lastSay = "";
    dots.frustumCulled = false;
    water.position.y = 0;
    scene.add(water, glass, dots);
    camera.position.set(0, 1.6, 10);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    // a thermometer standing beside the tank
    const tube = lifeMesh(T, new T.CylinderGeometry(0.1, 0.1, 3, 10), lifeMat(T, 0xdde8f5, 0.35), [3.5, 0, 0]),
      bar = lifeMesh(T, new T.CylinderGeometry(0.05, 0.05, 1, 8), lifeMat(T, 0xe0343a), [3.5, 0, 0]),
      bulb = lifeMesh(T, ball, lifeMat(T, 0xe0343a), [3.5, -1.55, 0], [0.18, 0.18, 0.18]);
    scene.add(tube, bar, bulb);
    const tempName = life4Name(S, "20 °C", [3.5, 1.9, 0], 0.7);
    life4Name(S, "Thermometer", [3.3, -2.1, 0], 0.7);
    life4Name(S, "Water", [-1.4, -1.55, 1.2], 0.7);
    life4Name(S, "White dots: air", [-1.6, 1.75, 1.2], 0.7);
    // a rohu: a river fish of India
    const fish = new T.Group(),
      silver = lifeMat(T, 0xb7c4a6),
      tail = lifeMesh(T, new T.ConeGeometry(0.3, 0.6, 4), lifeMat(T, 0x8a9a7a), [-0.75, 0, 0], [1, 1, 0.25]);
    tail.rotation.z = Math.PI / 2;
    fish.add(
      lifeMesh(T, ball, silver, [0, 0, 0], [0.8, 0.33, 0.25]),
      tail,
      lifeMesh(T, ball, lifeMat(T, 0x111111), [0.62, 0.08, 0.16], [0.05, 0.05, 0.05]),
    );
    scene.add(fish);
    const fishName = life4Name(S, "Rohu (a fish)", [0, 0, 0], 0.7);
    const rnd = (lo, hi) => lo + Math.random() * (hi - lo),
      add = () => {
        const k = state.indexOf(0);
        if (k < 0) return;
        [x[k], y[k], z[k]] = [
          rnd(-W / 2 + 0.1, W / 2 - 0.1),
          rnd(-H / 2 + 0.1, H / 2 - 0.1),
          rnd(-D / 2 + 0.1, D / 2 - 0.1),
        ];
        state[k] = 1;
      },
      target = () => Math.round((waterOxygen(temp) / 14.6) * 100);
    for (let k = 0; k < target(); k++) add();
    S.frame((dt) => {
      t += S.calm ? 0 : dt;
      const want = target(),
        have = state.reduce((n, s) => n + (s === 1), 0);
      if (have < want) add();
      else if (have > want) {
        const from = state.indexOf(1, Math.floor(Math.random() * MAX)),
          k = from >= 0 ? from : state.indexOf(1);
        if (k >= 0) state[k] = 2;
      }
      const p = dots.geometry.attributes.position;
      for (let k = 0; k < MAX; k++) {
        if (state[k] === 2) {
          y[k] += dt * 1.6;
          if (y[k] > H / 2) state[k] = 0;
        } else if (state[k] === 1 && !S.calm) {
          x[k] += Math.sin(t * 2 + k) * dt * 0.1;
          y[k] += Math.cos(t * 1.7 + k * 2) * dt * 0.1;
        }
        p.setXYZ(k, state[k] ? x[k] : 99, y[k], z[k]);
      }
      p.needsUpdate = true;
      const gasp = waterOxygen(temp) < 7.8;
      fishY += ((gasp ? 0.95 : 0.1) - fishY) * Math.min(1, dt * 1.5);
      fish.position.set(Math.sin(t * 0.5) * 1.3, fishY + 0.05 * Math.sin(t * 2), 0.2);
      fish.rotation.y = Math.cos(t * 0.5) > 0 ? 0 : Math.PI;
      tail.rotation.y = Math.sin(t * (gasp ? 14 : 8)) * 0.5;
      fishName.position.set(fish.position.x, fish.position.y + 0.65, 0.3);
      const o = waterOxygen(temp),
        say = `Water at ${temp} °C, with dots of dissolved air. ${
          o < 7.8
            ? "Little air is left, so the fish comes up to gulp at the top."
            : o > 11
              ? "Cold water holds lots of air, and the fish is at ease."
              : "Warm water lets air bubble out and holds less."
        } ${nums ? `About ${o.toFixed(1)} mg of oxygen in each litre.` : "Dots are drawn huge."}`;
      if (say !== lastSay) S.say((lastSay = say));
    });
    S.slider("Water warmth", [5, 40, 20, 1], " °C", (v) => {
      temp = v;
      const h = 0.3 + (v / 40) * 2.7;
      bar.scale.set(1, h, 1);
      bar.position.y = -1.5 + h / 2;
      tempName.userData.set(`${v} °C`);
      tempName.position.y = -1.5 + h + 0.5;
    });
    S.toggle("Show the numbers", false, (on) => (nums = on));
    life4Lift(S);
  },
};

SIMS["two-mirrors"] = {
  title: "Two mirrors and many copies",
  run(S) {
    const { T, scene, camera } = S,
      ANGLES = [180, 120, 90, 72, 60, 45, 40, 36, 30], // angles that make a whole number of copies (360 ÷ angle)
      MAX = 12,
      D = 2.4,
      rad = Math.PI / 180,
      V = (x, y, z) => new T.Vector3(x, y, z),
      real = lifeMat(T, 0xf59e0b),
      image = lifeMat(T, 0x2dd4bf),
      copies = [];
    let angle = 60,
      where = 0.4,
      formula = false,
      sl;
    camera.position.set(0, 13, 6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    animalGround(T, scene, 6, 0x34406a, -0.01);
    // a small flag that is not the same as its mirror picture: a pole and a pennant pointing one way
    for (let i = 0; i < MAX; i++) {
      const g = new T.Group(),
        flip = new T.Group(),
        mat = i === 0 ? real : image;
      flip.add(
        lifeMesh(T, new T.CylinderGeometry(0.05, 0.05, 1.2, 8), mat, [D, 0.6, 0]),
        lifeMesh(T, new T.BoxGeometry(0.5, 0.3, 0.04), mat, [D, 1.0, 0.27]),
        lifeMesh(T, new T.CylinderGeometry(0.2, 0.25, 0.1, 12), mat, [D, 0.05, 0]),
      );
      g.add(flip);
      g.userData.flip = flip;
      copies.push(g);
      scene.add(g);
    }
    // the two mirrors stand on lines out from the middle
    const mirrors = [0, 1].map(() => {
      const m = new T.Mesh(
        new T.BoxGeometry(4.5, 1.8, 0.05),
        new T.MeshStandardMaterial({
          color: 0xcfe8ff,
          transparent: true,
          opacity: 0.45,
          metalness: 0.6,
          roughness: 0.15,
        }),
      );
      m.geometry.translate(2.25, 0.9, 0);
      scene.add(m);
      return m;
    });
    const name = life4Name(S, "Real flag", [D, 1.7, 0], 0.8),
      copyName = life4Name(S, "Mirror copy", [0, 1.7, 0], 0.8),
      mirrorNames = [0, 1].map(() => life4Name(S, "Mirror", [0, 1.1, 0], 0.8));
    life4Name(S, "Mirrors meet", [0, 0.3, 1.7], 0.8);
    const draw = () => {
      const n = Math.round(360 / angle),
        a0 = where * angle * rad,
        seen = new Set();
      mirrors[0].rotation.y = 0;
      mirrors[1].rotation.y = -angle * rad;
      copies.forEach((g) => (g.visible = false));
      // copies sit at +a0 + 2k·angle (turned, not flipped) and at -a0 + 2k·angle (flipped), k = 0, 1, 2 …
      let used = 0;
      for (let k = 0; k < n && used < MAX; k++)
        for (const s of [1, -1]) {
          const at = (((s * a0 + 2 * k * angle * rad) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI),
            key = Math.round(at * 1000);
          if (seen.has(key)) continue;
          seen.add(key);
          const g = copies[used++];
          g.visible = true;
          g.rotation.y = -at;
          g.userData.flip.scale.z = s;
          g.userData.flip.children.forEach((c) => (c.material = used === 1 ? real : image));
        }
      name.position.copy(V(D * Math.cos(a0), 1.7, D * Math.sin(a0)));
      const second = copies[1].position,
        at1 = -copies[1].rotation.y;
      copyName.position.set(D * Math.cos(at1) + second.x, 1.7, D * Math.sin(at1) + second.z);
      mirrorNames.forEach((t, i) =>
        t.position.set(4.2 * Math.cos(i * angle * rad), 1.1, 4.2 * Math.sin(i * angle * rad) + 0.4),
      );
      S.say(
        `${n} flags: 1 real (orange) and ${n - 1} in the mirrors (teal), each turned the other way round.${formula ? ` 360 ÷ ${angle} = ${n}.` : ""}`,
      );
    };
    sl = S.slider("Angle between mirrors", [30, 180, 60, 1], "°", (v) => {
      const near = ANGLES.reduce((b, a) => (Math.abs(a - v) < Math.abs(b - v) ? a : b));
      if (near !== v) return sl?.set(near);
      angle = v;
      draw();
    });
    S.slider("Move the flag", [0.1, 0.9, where, 0.05], "", (v) => ((where = v), draw()));
    S.toggle("Show the sum", false, (on) => ((formula = on), draw()));
    life4Lift(S);
  },
};

SIMS["fractal-tree"] = {
  title: "A tree from one rule",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 9,
      V = (x, y, z) => new T.Vector3(x, y, z),
      count = 2 ** (MAX + 1) - 1,
      wood = new T.InstancedMesh(
        new T.CylinderGeometry(0.6, 1, 1, 6),
        new T.MeshStandardMaterial({ color: 0x7a5230, roughness: 0.9 }),
        count,
      ),
      leaves = new T.InstancedMesh(
        new T.SphereGeometry(1, 8, 6),
        new T.MeshStandardMaterial({ color: 0x4caf50, roughness: 0.7 }),
        2 ** MAX,
      ),
      m = new T.Matrix4(),
      up = V(0, 1, 0);
    let steps = 6,
      angle = 30,
      shrink = 0.72;
    camera.position.set(0, 4.8, 14);
    S.orbit.target.set(0, 3.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 26;
    animalGround(T, scene, 5, 0x3a4a2e);
    scene.add(wood, leaves);
    life4Name(S, "Trunk: first branch", [2.4, 0.9, 0], 0.8);
    life4Name(S, "Smaller branches", [-2.8, 3, 0], 0.8);
    life4Name(S, "Ground", [3.4, 0.1, 2.4], 0.8);
    const leafName = life4Name(S, "Leaves", [0, 7, 0], 0.8);
    // every branch makes two smaller ones, turned the same angle to each side; each level turns the pair a quarter round
    const grow = () => {
      let nb = 0,
        nl = 0,
        top = 0;
      const branch = (from, dir, len, level, twist) => {
        const to = from.clone().addScaledVector(dir, len),
          r = len * 0.09;
        m.compose(
          from.clone().addScaledVector(dir, len / 2),
          new T.Quaternion().setFromUnitVectors(up, dir),
          V(r, len, r),
        );
        wood.setMatrixAt(nb++, m);
        if (level === steps) {
          m.makeScale(len * 0.3, len * 0.3, len * 0.3).setPosition(to);
          leaves.setMatrixAt(nl++, m);
          top = Math.max(top, to.y);
          return;
        }
        const side = new T.Vector3().crossVectors(dir, Math.abs(dir.y) > 0.95 ? V(1, 0, 0) : up).normalize();
        side.applyAxisAngle(dir, twist);
        for (const s of [1, -1])
          branch(
            to,
            dir.clone().applyAxisAngle(side, s * ((angle * Math.PI) / 180)),
            len * shrink,
            level + 1,
            twist + Math.PI / 2,
          );
      };
      branch(V(0, 0, 0), V(0, 1, 0), 2.2, 0, 0);
      leafName.position.y = top + 0.9;
      wood.count = nb;
      leaves.count = nl;
      wood.instanceMatrix.needsUpdate = leaves.instanceMatrix.needsUpdate = true;
      S.say(
        `Every branch makes two smaller ones: that whole rule, repeated ${steps} times, gives ${nb} branches. Real trees are never this exact.`,
      );
    };
    S.slider("Times the rule repeats", [1, MAX, steps, 1], "", (v) => ((steps = v), grow()));
    S.slider("Angle of the split", [10, 60, angle, 1], "°", (v) => ((angle = v), grow()));
    S.slider("Each branch is this long", [0.5, 0.85, shrink, 0.01], "×", (v) => ((shrink = v), grow()));
    S.frame((dt) => !S.calm && (wood.rotation.y = leaves.rotation.y += dt * 0.2));
    life4Lift(S);
  },
};
