/* 3D scenes for the deeper topics (list: app/content/3d_sims/MASTER.md): a reaction that goes both ways, polymer chains,
   the proton dam in a mitochondrion, the inside of a laser, tunnelling, jets from a tank, a charge in a magnetic field
   and light knocking electrons out of a metal.
   Engine: 12-sim-engine.js. Borrowed pieces: mechText (12-sims-mechanics.js), spaceDice (12-sims-space.js),
   quantumHue (12-sims-quantum.js). */

// many small balls drawn at once: put(i, x, y, z, size) places one (size 0 hides it), tint(i, colour) colours it, and
// done() is called once all are placed
const deepBalls = (T, n, r, extra = {}) => {
  const mesh = new T.InstancedMesh(
      new T.SphereGeometry(r, 14, 10),
      new T.MeshStandardMaterial({ roughness: 0.5, ...extra }),
      n,
    ),
    m = new T.Matrix4(),
    c = new T.Color();
  mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);
  mesh.frustumCulled = false;
  const balls = {
    mesh,
    put(i, x, y, z, s = 1) {
      mesh.setMatrixAt(i, m.makeScale(s, s, s).setPosition(x, y, z));
    },
    tint(i, color) {
      mesh.setColorAt(i, c.set(color));
    },
    done() {
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    },
  };
  for (let i = 0; i < n; i++) balls.put(i, 0, 0, 0, 0), balls.tint(i, 0xffffff);
  return balls;
};
// runs step(seconds) every frame, and gives the button that pauses it. A child who asked for less motion gets a button
// that moves the scene on by a short time instead.
const deepClock = (S, step) => {
  let on = !S.calm;
  S.frame((dt) => on && step(dt));
  return S.calm
    ? [
        "Step ▸",
        () => {
          for (let i = 0; i < 12; i++) step(0.05);
        },
      ]
    : [
        "⏸ Pause",
        (bt) => {
          on = !on;
          bt.textContent = on ? "⏸ Pause" : "▶ Play";
        },
      ];
};

// ---- A reaction that goes both ways: brown NO2 molecules join into pale N2O4 pairs, and the pairs split again ----------
SIMS["push-the-balance"] = {
  title: "Push the balance",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(7),
      W = 6,
      H = 3,
      D = 2.4,
      MOST = 96, // atoms' worth of gas the box can show: a single is 1, a pair is 2
      mols = [], // { p: place, v: direction, pair, turn: which way a pair lies }
      balls = deepBalls(T, MOST, 0.13),
      haze = simShape(T, new T.BoxGeometry(1, H, D), 0x9a4a12, [0, H / 2, 0], { transparent: true, depthWrite: false }),
      plate = simShape(T, new T.BoxGeometry(W + 0.3, 0.16, D + 0.3), 0x24408f, [0, -0.09, 0]),
      slab = simShape(T, new T.BoxGeometry(0.14, H, D), 0xd8deea, [0, H / 2, 0]),
      rod = simShape(T, new T.CylinderGeometry(0.1, 0.1, 4, 10), 0xd8deea, [0, H / 2, 0]),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(W, H, D)),
        new T.LineBasicMaterial({ color: 0xa9c0f0, transparent: true, opacity: 0.75 }),
      ),
      cold = new T.Color(0x24408f),
      hot = new T.Color(0xff6a2b),
      unit = () => {
        const a = dice() * 6.283,
          y = dice() * 2 - 1,
          r = Math.sqrt(1 - y * y);
        return [r * Math.cos(a), y, r * Math.sin(a)];
      };
    let heat = 2,
      room = 1, // the share of the box the plunger leaves
      fast = 1, // 4 with a catalyst
      joins = 0, // how many each second, smoothed
      splits = 0,
      why = "start";
    const wall = () => -W / 2 + W * room,
      add = (n) => {
        for (let i = 0; i < n; i++)
          mols.push({
            p: [-W / 2 + 0.2 + dice() * (W * room - 0.4), 0.2 + dice() * (H - 0.4), (dice() - 0.5) * (D - 0.4)],
            v: unit(),
            pair: false,
            turn: unit(),
          });
      },
      count = () => mols.filter((m) => !m.pair).length,
      say = () => {
        const text = {
          start:
            "Brown singles keep joining into pale pairs, and pairs keep splitting. When both happen equally often, the amounts hold steady.",
          hot: "Hotter: more pairs split, so more brown singles. Splitting takes heat in, which undoes part of your heating.",
          cool: "Cooler: fewer pairs split, so more pale pairs. Joining gives heat out.",
          squeeze: "Squeezed: singles meet more often and join, so there are more pairs. Watch the join count.",
          release: "More room: singles meet less often, so more pairs stay split.",
          add: "More brown gas: joining speeds up until splitting catches up.",
          catalyst:
            "The catalyst speeds up joining and splitting equally, so the balance comes sooner, at the same place.",
          plain: "No catalyst: both ways slow down equally. The balance stays where it was.",
        }[why];
        S.say(text + " (Molecules drawn far too big.)");
      },
      step = (dt) => {
        const speed = 1.1 * Math.sqrt(heat),
          lim = [wall() - 0.15, H - 0.15, D / 2 - 0.15],
          low = [-W / 2 + 0.15, 0.15, -D / 2 + 0.15];
        let joined = 0,
          split = 0;
        for (const m of mols)
          for (let k = 0; k < 3; k++) {
            m.p[k] += m.v[k] * speed * (m.pair ? 0.7 : 1) * dt;
            if (m.p[k] > lim[k]) (m.p[k] = lim[k]), (m.v[k] = -Math.abs(m.v[k]));
            if (m.p[k] < low[k]) (m.p[k] = low[k]), (m.v[k] = Math.abs(m.v[k]));
          }
        // two singles that touch may join
        for (let i = 0; i < mols.length; i++) {
          const a = mols[i];
          if (a.pair) continue;
          for (let j = mols.length - 1; j > i; j--) {
            const b = mols[j];
            if (b.pair || Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2]) > 0.34) continue;
            if (dice() < 2.5 * fast * dt) {
              a.pair = true;
              mols.splice(j, 1);
              joined++;
              break;
            }
          }
        }
        // a pair may split: far more often when hot
        const chance = 0.11 * Math.exp(3.5 * (1 - 2 / heat)) * fast * dt;
        for (const m of mols.slice())
          if (m.pair && dice() < chance) {
            m.pair = false;
            const v = unit();
            m.v = v;
            mols.push({ p: m.p.map((x, k) => x + v[k] * -0.36), v: v.map((x) => -x), pair: false, turn: unit() });
            split++;
          }
        if (dt) {
          const k = Math.min(1, dt / 3);
          joins += (joined / dt - joins) * k;
          splits += (split / dt - splits) * k;
        }
        let at = 0;
        for (const m of mols) {
          if (m.pair) {
            for (const s of [-1, 1]) {
              balls.put(
                at,
                m.p[0] + m.turn[0] * 0.11 * s,
                m.p[1] + m.turn[1] * 0.11 * s,
                m.p[2] + m.turn[2] * 0.11 * s,
              );
              balls.tint(at++, 0xd9e6ff);
            }
          } else {
            balls.put(at, m.p[0], m.p[1], m.p[2]);
            balls.tint(at++, 0xb5561a);
          }
        }
        for (; at < MOST; at++) balls.put(at, 0, 0, 0, 0);
        balls.done();
        const singles = count(),
          x = wall();
        haze.scale.x = W * room;
        haze.position.x = -W / 2 + (W * room) / 2;
        haze.material.opacity = Math.min(0.45, (singles / (W * room * H * D)) * 0.22); // more singles in less room: browner
        slab.position.x = x + 0.07;
        rod.position.x = x + 2.1;
        plate.material.color.copy(cold).lerp(hot, (heat - 1) / 4);
        names.single.userData.set(`brown: ${singles} singles`);
        names.pair.userData.set(`pale: ${mols.length - singles} pairs`);
        names.rate.userData.set(`${joins.toFixed(1)} join, ${splits.toFixed(1)} split a second`);
        names.plunger.position.x = x + 2.3;
      };
    rod.rotation.z = Math.PI / 2;
    glass.position.y = H / 2;
    scene.add(balls.mesh, haze, plate, slab, rod, glass);
    const names = {
      single: life4Name(S, "brown: 20 singles", [-2.3, H + 0.75, 0]),
      pair: life4Name(S, "pale: 14 pairs", [2.3, H + 0.75, 0]),
      rate: life4Name(S, "1.3 join, 1.3 split a second", [0, H + 2.1, 0], 0.5),
      plunger: life4Name(S, "plunger", [W / 2 + 2.3, H / 2 + 0.55, 0]),
    };
    life4Name(S, "hot plate", [1.6, -0.5, 1.4]);
    life4Name(S, "glass box", [-2.4, -0.5, 1.4]);
    camera.position.set(0.4, 3.0, 12.4);
    S.orbit.target.set(0.4, 1.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    add(20);
    for (let i = 0; i < 14; i++) add(1), (mols[mols.length - 1].pair = true);
    joins = splits = 1.3;
    let ready = false;
    S.slider("Heat", [1, 5, 2, 0.5], "", (v) => {
      if (ready) why = v > heat ? "hot" : "cool";
      heat = v;
      say();
      step(0);
    });
    S.slider("Squeeze", [0, 60, 0, 5], "%", (v) => {
      if (ready) why = 1 - v / 100 < room ? "squeeze" : "release";
      room = 1 - v / 100;
      say();
      step(0);
    });
    ready = true;
    S.toggle("Catalyst", false, (on) => {
      if (ready && (on || fast > 1)) why = on ? "catalyst" : "plain";
      fast = on ? 4 : 1;
      say();
    });
    S.buttons([
      [
        "Add brown gas",
        () => {
          add(Math.min(8, MOST - mols.length - (mols.length - count())));
          why = "add";
          say();
          step(0);
        },
      ],
      deepClock(S, step),
    ]);
  },
};

// ---- Polymers: long chains, and the ties that turn them into one net ---------------------------------------------------
const CHAIN_BEADS = 11; // beads drawn in each chain (a real chain has thousands of units)
const CHAIN_COUNT = 8;
const CHAIN_BOND = 0.34; // from one bead to the next
SIMS["tangled-chains"] = {
  title: "Tangled chains and ties",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(23),
      N = CHAIN_COUNT * CHAIN_BEADS,
      pos = new Float32Array(N * 3),
      prev = new Float32Array(N * 3),
      home = new Float32Array(N * 3),
      pin = new Int8Array(N), // -1 held by the left grip, 1 by the right one, 0 free
      balls = deepBalls(T, N, 0.15),
      hues = [0x6fb7ff, 0xff9d6b, 0x8fe08a, 0xf08ad0, 0x9a8cff, 0xffd166, 0x5fd6c8, 0xff7a7a],
      tieMat = new T.MeshStandardMaterial({ color: 0xfff06a, emissive: 0x6b5a00, roughness: 0.4 }),
      rods = Array.from({ length: 16 }, () => new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 8), tieMat)),
      grips = [-1, 1].map((s) => simShape(T, new T.BoxGeometry(0.5, 2.5, 2.1), 0x8b93a8, [s * 1.7, 0, 0])),
      a = new T.Vector3(),
      b = new T.Vector3();
    let ties = [], // { i, j, on }
      wanted = 0,
      pull = 0;
    for (let c = 0; c < CHAIN_COUNT; c++) {
      // each chain starts in one grip and wanders across towards the other
      const side = c % 2 ? 1 : -1,
        p = [side * 1.55, (dice() - 0.5) * 1.5, (dice() - 0.5) * 1.3],
        d = [-side, 0, 0];
      for (let k = 0; k < CHAIN_BEADS; k++) {
        const i = c * CHAIN_BEADS + k;
        pos.set(p, i * 3);
        pin[i] = side * p[0] > 1.3 ? side : 0;
        balls.tint(i, hues[c]);
        d[0] += (dice() - 0.5) * 2 - side * 0.22;
        d[1] += (dice() - 0.5) * 1.8;
        d[2] += (dice() - 0.5) * 1.8;
        if (Math.abs(p[1]) > 0.75) d[1] = -Math.sign(p[1]) * Math.abs(d[1]);
        if (Math.abs(p[2]) > 0.65) d[2] = -Math.sign(p[2]) * Math.abs(d[2]);
        const len = Math.hypot(...d);
        for (let q = 0; q < 3; q++) (d[q] /= len), (p[q] += d[q] * CHAIN_BOND);
      }
    }
    prev.set(pos);
    home.set(pos);
    const gap = (i, j) =>
        Math.hypot(pos[i * 3] - pos[j * 3], pos[i * 3 + 1] - pos[j * 3 + 1], pos[i * 3 + 2] - pos[j * 3 + 2]),
      // moves beads i and j so that they are `want` apart (a held bead does not move); share is how much of the way to go
      settle = (i, j, want, share) => {
        const d = gap(i, j) || 0.001,
          wi = pin[i] ? 0 : 1,
          wj = pin[j] ? 0 : 1;
        if (!wi && !wj) return;
        const f = ((d - want) / d / (wi + wj)) * share;
        for (let q = 0; q < 3; q++) {
          const dq = (pos[j * 3 + q] - pos[i * 3 + q]) * f;
          pos[i * 3 + q] += dq * wi;
          pos[j * 3 + q] -= dq * wj;
        }
      },
      chainOf = (i) => Math.floor(i / CHAIN_BEADS),
      // ties join beads of different chains that lie close: the closest pairs first, no bead twice
      tie = () => {
        const near = [],
          used = new Set();
        for (let i = 0; i < N; i++)
          for (let j = i + 1; j < N; j++)
            if (chainOf(i) !== chainOf(j) && !pin[i] && !pin[j] && gap(i, j) < 0.7)
              near.push([gap(i, j) + ((chainOf(i) + chainOf(j)) % 2 ? 0 : 0.3), i, j]); // chains from opposite grips first
        near.sort((x, y) => x[0] - y[0]);
        ties = [];
        for (const [, i, j] of near) {
          if (ties.length >= wanted) break;
          if (used.has(i) || used.has(j)) continue;
          used.add(i).add(j);
          ties.push({ i, j, on: true });
        }
      },
      // is the block still one piece? Follow the ties from the chains in the left grip to those in the right grip
      whole = () => {
        const group = Array.from({ length: CHAIN_COUNT }, (_, c) => c),
          find = (c) => (group[c] === c ? c : (group[c] = find(group[c])));
        for (const t of ties) if (t.on) group[find(chainOf(t.i))] = find(chainOf(t.j));
        for (let l = 0; l < CHAIN_COUNT; l += 2)
          for (let r = 1; r < CHAIN_COUNT; r += 2) if (find(l) === find(r)) return true;
        return false;
      },
      step = (dt) => {
        const shake = S.calm || !dt ? 0 : 0.006;
        for (let i = 0; i < N; i++)
          for (let q = 0; q < 3; q++) {
            const k = i * 3 + q;
            if (pin[i]) pos[k] = home[k] + (q ? 0 : (pin[i] * pull) / 2);
            else {
              const v = (pos[k] - prev[k]) * 0.8;
              prev[k] = pos[k];
              pos[k] += v + (dice() - 0.5) * shake;
            }
          }
        for (let round = 0; round < 6; round++) {
          for (let i = 0; i < N - 1; i++) if (chainOf(i) === chainOf(i + 1)) settle(i, i + 1, CHAIN_BOND, 1);
          for (const t of ties) if (t.on && gap(t.i, t.j) > 0.45) settle(t.i, t.j, 0.45, 0.4); // a tie gives more easily than a chain
          // beads cannot sit inside each other, so chains get in each other's way
          for (let i = 0; i < N; i++)
            for (let j = i + 2; j < N; j++) {
              if (Math.abs(pos[i * 3] - pos[j * 3]) > 0.27) continue;
              if (gap(i, j) < 0.27) settle(i, j, 0.27, 0.5);
            }
        }
        for (const t of ties) if (t.on && gap(t.i, t.j) > 0.62) t.on = false; // pulled too hard: this tie lets go
        for (let i = 0; i < N; i++) balls.put(i, pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]);
        balls.done();
        rods.forEach((rod, k) => {
          const t = ties[k];
          rod.visible = !!t && t.on;
          if (rod.visible) simLay(T, rod, a.fromArray(pos, t.i * 3), b.fromArray(pos, t.j * 3));
        });
        grips.forEach((g, k) => (g.position.x = (k ? 1 : -1) * (1.7 + pull / 2)));
        const held = ties.filter((t) => t.on).length,
          one = whole(),
          shown = rods.findIndex((r) => r.visible);
        names.count.userData.set(`ties holding: ${held} of ${ties.length}`);
        names.tie.visible = shown >= 0;
        if (shown >= 0) names.tie.position.fromArray(pos, ties[shown].i * 3).y += 0.55;
        names.left.position.x = -1.7 - pull / 2;
        names.right.position.x = 1.7 + pull / 2;
        S.say(
          (!ties.length
            ? pull > 0.4
              ? "No ties, so the chains slide past each other and the block comes apart, like runny glue. Add ties."
              : "Each coloured line of beads is one long chain. Pull, and see what the chains do with no ties."
            : !one
              ? held < ties.length
                ? "Too much pull: ties let go and the net tore. Let go of the pull, then tie again."
                : "These few ties do not yet join the two grips' chains, so the block comes apart. Add more ties."
              : pull > 0.4
                ? "Yellow ties (like borax in slime) join the chains into one net. Pulled, the chains line up and hold."
                : "Yellow ties join chain to chain into one net, as borax does in slime. Now pull.") +
            " (Real chains have thousands of beads, these 11.)",
        );
      };
    scene.add(balls.mesh, ...rods, ...grips);
    const names = {
      left: life4Name(S, "left grip", [-1.7, 2.0, 0]),
      right: life4Name(S, "right grip", [1.7, 2.0, 0]),
      count: life4Name(S, "ties holding: 0 of 0", [0, 3.3, 0]),
      tie: life4Name(S, "yellow tie", [0, 0, 0]),
    };
    life4Name(S, "each colour is one chain of beads", [0, -1.9, 0]);
    camera.position.set(0, 1.4, 12);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    S.slider("Ties", [0, 16, 6, 1], "", (v) => {
      wanted = v;
      tie();
      step(0);
    });
    S.slider("Pull", [0, 4.5, 0.6, 0.1], "", (v) => {
      pull = v;
      for (let i = 0; i < (S.calm ? 30 : 1); i++) step(0);
    });
    S.buttons([
      [
        "Tie again",
        () => {
          tie();
          step(0);
        },
      ],
    ]);
    S.frame((dt) => S.calm || step(dt));
  },
};

// ---- ATP: the dam of protons, and ATP synthase turning as they flow back --------------------------------------------
const DAM_PROTONS = 64;
const DAM_RING = 10; // steps in one turn of the ring drawn here (real rings have 8 to 15)
SIMS["proton-dam"] = {
  title: "The dam of protons",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(31),
      SYN = 2.5, // where ATP synthase stands along the membrane
      PUMPS = [-3, -1.7, -0.4],
      protons = Array.from({ length: DAM_PROTONS }, (_, i) => ({
        side: i < 46 ? 1 : -1,
        p: [0, 0, 0],
        v: [0, 0, 0],
        go: null, // on the way through the membrane: { from, x, z, t }
      })),
      balls = deepBalls(T, DAM_PROTONS, 0.085, { color: 0xff5a4f, emissive: 0x5a0f0a }),
      atps = deepBalls(T, 6, 0.16, { color: 0x6fe27a, emissive: 0x14501c }),
      atpAge = new Float32Array(6).fill(9),
      spark = simShape(T, new T.SphereGeometry(0.11, 12, 8), 0xffe45c, [0, 0, 1.3], { emissive: 0x8a6a00 }),
      ring = new T.Group(),
      names = {
        high: life4Name(S, "crowded side: 46 protons", [-1.8, 2.9, 0]),
        low: life4Name(S, "other side: 18 protons", [-2.2, -2.0, 0]),
        made: life4Name(S, "green: ATP made 0", [-2.2, -2.9, 0]),
        spark: life4Name(S, "electron (yellow)", [0, 0.9, 1.3], 0.5),
      };
    let food = 6,
      air = true,
      owedUp = 0,
      owedDown = 0,
      through = 0, // protons that have passed ATP synthase
      turn = 0,
      sparkAt = 0,
      made = 0;
    scene.add(
      simShape(T, new T.BoxGeometry(8, 0.6, 2.4), 0xd9a441, [0, 0, 0], {
        transparent: true,
        opacity: 0.5,
        depthWrite: false,
      }),
    );
    for (const x of PUMPS) scene.add(simShape(T, new T.CapsuleGeometry(0.42, 0.5, 6, 14), 0x9a7be0, [x, 0, 0]));
    for (let k = 0; k < DAM_RING; k++) {
      const an = (k / DAM_RING) * 6.283;
      ring.add(
        simShape(T, new T.BoxGeometry(0.2, 0.7, 0.2), k % 2 ? 0x4fb6c9 : 0x2f7f96, [
          Math.cos(an) * 0.42,
          0,
          Math.sin(an) * 0.42,
        ]),
      );
    }
    // the stalk turns with the ring; its bent foot shows the turning inside the head, which stays still
    ring.add(
      simShape(T, new T.CylinderGeometry(0.09, 0.09, 1.5, 10), 0xe9eef7, [0, -0.75, 0]),
      simShape(T, new T.BoxGeometry(0.34, 0.14, 0.14), 0xe9eef7, [0.14, -1.5, 0]),
    );
    ring.position.x = SYN;
    scene.add(ring, balls.mesh, atps.mesh, spark);
    for (let k = 0; k < 6; k++) {
      const an = (k / 6) * 6.283;
      scene.add(
        simShape(T, new T.SphereGeometry(0.3, 14, 10), k % 2 ? 0xffb14a : 0xe07a2a, [
          SYN + Math.cos(an) * 0.36,
          -1.35,
          Math.sin(an) * 0.36,
        ]),
      );
    }
    scene.add(simShape(T, new T.BoxGeometry(0.12, 1.9, 0.12), 0x8b93a8, [SYN + 0.78, -0.55, 0])); // the arm that holds the head still
    for (const p of protons) p.p = [(dice() - 0.5) * 7.4, p.side * (0.6 + dice() * 1.5), (dice() - 0.5) * 2];
    life4Name(S, "proton pumps", [-2.2, -1.05, 1.2]);
    life4Name(S, "membrane", [0.7, -0.75, 1.2]);
    life4Name(S, "red dots: protons", [3, 2.9, 0], 0.55);
    life4Name(S, "turning ring", [SYN + 0.2, 0.95, 0], 0.5);
    life4Name(S, "ATP synthase", [SYN, -3.5, 0]);
    camera.position.set(0, 1.2, 12.6);
    S.orbit.target.set(0, -0.3, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const up = () => protons.filter((p) => p.side > 0).length,
      // sends one resting proton from one side through the membrane at x
      send = (side, x, z) => {
        const rest = protons.filter((p) => p.side === side && !p.go);
        if (!rest.length) return false;
        const p = rest.reduce((best, q) => (Math.abs(q.p[0] - x) < Math.abs(best.p[0] - x) ? q : best));
        p.go = { from: p.p.slice(), x, z, t: 0 };
        return true;
      },
      say = () =>
        S.say(
          (!air
            ? "No oxygen: nothing takes the electrons at the end, so the pumps stop. The crowd drains away and ATP synthase slows to a stop."
            : !food
              ? "No food: no electrons run along the pumps. The crowd drains away and ATP synthase slows to a stop."
              : "The pumps push protons to one side, like water behind a dam. They flow back through ATP synthase: its ring turns and presses out ATP, 3 per full turn.") +
            " (Not to scale.)",
        ),
      step = (dt) => {
        const high = up(),
          pumping = air ? food * 1.8 * (1 - high / DAM_PROTONS) : 0, // a big crowd pushes back on the pumps
          flowing = 0.22 * Math.max(0, high - DAM_PROTONS / 2);
        owedUp += pumping * dt;
        owedDown += flowing * dt;
        while (owedUp >= 1) owedUp--, send(-1, PUMPS[Math.floor(dice() * 3)], 0);
        while (owedDown >= 1) owedDown--, send(1, SYN, 0.42);
        protons.forEach((p, i) => {
          const g = p.go;
          if (g) {
            g.t += dt / 0.9;
            const s = Math.min(1, g.t),
              near = [g.x, p.side * 0.4, g.z], // the mouth of the pump or the ring, on the side the proton starts from
              k = Math.min(1, s * 2);
            if (s < 0.5) p.p = g.from.map((v, q) => v + (near[q] - v) * k);
            else p.p = [g.x, p.side * 0.4 * (1 - (s - 0.5) * 4), g.z];
            if (s >= 1) {
              if (p.side > 0) through++;
              p.side = -p.side;
              p.go = null;
              p.v = [(dice() - 0.5) * 0.6, p.side * 0.5, (dice() - 0.5) * 0.6];
            }
          } else if (dt && !S.calm) {
            for (let q = 0; q < 3; q++) {
              p.v[q] = p.v[q] * 0.97 + (dice() - 0.5) * 0.3;
              p.p[q] += p.v[q] * dt;
            }
            const lim = [3.8, 0, 1.05];
            for (const q of [0, 2])
              if (Math.abs(p.p[q]) > lim[q]) (p.p[q] = Math.sign(p.p[q]) * lim[q]), (p.v[q] *= -1);
            const y = p.p[1] * p.side;
            if (y < 0.5) (p.p[1] = p.side * 0.5), (p.v[1] = p.side * Math.abs(p.v[1]));
            if (y > 2.2) (p.p[1] = p.side * 2.2), (p.v[1] = -p.side * Math.abs(p.v[1]));
          }
          balls.put(i, p.p[0], p.p[1], p.p[2]);
        });
        balls.done();
        // the ring moves one step for each proton, and every full turn makes 3 ATP
        turn += ((through / DAM_RING) * 6.283 - turn) * Math.min(1, dt * 6 || 1);
        ring.rotation.y = -turn;
        const atp = Math.floor((through * 3) / DAM_RING);
        if (atp > made) (atpAge[atp % 6] = 0), (made = atp);
        for (let k = 0; k < 6; k++) {
          atpAge[k] += dt;
          const age = atpAge[k],
            an = k * 2.1;
          atps.put(
            k,
            SYN + Math.cos(an) * (0.5 + age * 0.5),
            -1.5 - age * 0.35,
            Math.sin(an) * (0.5 + age * 0.5),
            age < 2.4 ? 1 : 0,
          );
        }
        atps.done();
        // an electron runs along the pumps while there is food and oxygen
        sparkAt = (sparkAt + dt * pumping * 0.12) % 1;
        spark.visible = pumping > 0.05;
        spark.position.x = -3.4 + sparkAt * 3.4;
        names.high.userData.set(`crowded side: ${high} protons`);
        names.low.userData.set(`other side: ${DAM_PROTONS - high} protons`);
        names.made.userData.set(`green: ATP made ${made}`);
        names.spark.visible = spark.visible;
        names.spark.position.x = spark.position.x;
      };
    S.slider("Food", [0, 10, 6, 1], "", (v) => {
      food = v;
      say();
      step(0);
    });
    S.toggle("Oxygen", true, (on) => {
      air = on;
      say();
    });
    S.buttons([deepClock(S, step)]);
  },
};

// ---- Inside a laser: atoms on two steps, light that is copied or swallowed, two mirrors ---------------------------------
const LASER_COLS = 8; // columns of atoms along the tube, 5 atoms in each
const LASER_LIGHT = 150; // the most packets of light drawn inside the tube
SIMS["inside-a-laser"] = {
  title: "Inside a laser",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(41),
      N = LASER_COLS * 5,
      atomX = (i) => -3.15 + Math.floor(i / 5) * 0.9,
      atomYZ = (i) => (i % 5 ? [Math.cos((i % 5) * 1.571) * 0.5, Math.sin((i % 5) * 1.571) * 0.5] : [0, 0]),
      isUp = Array.from({ length: N }, (_, i) => i % 3 !== 0),
      atoms = deepBalls(T, N, 0.17),
      light = [], // { p: place, v: velocity, kind: "in" (between the mirrors), "out" (the beam), "side" (lost through the wall) }
      dots = deepBalls(T, LASER_LIGHT + 80, 0.1, { color: 0xff4a3d, emissive: 0xff2a1a, emissiveIntensity: 1.5 }),
      lamp = simShape(T, new T.CylinderGeometry(0.16, 0.16, 7, 12), 0xffffff, [0, 1.75, 0], { emissive: 0xfff2c0 });
    let pump = 6,
      three = true,
      leak = 0.1;
    lamp.rotation.z = Math.PI / 2;
    const tube = simShape(T, new T.CylinderGeometry(0.95, 0.95, 8, 24, 1, true), 0xbcd2ff, [0, 0, 0], {
      transparent: true,
      opacity: 0.13,
      depthWrite: false,
      side: T.DoubleSide,
    });
    tube.rotation.z = Math.PI / 2;
    const mirrors = [-1, 1].map((s) => {
      const m = simShape(T, new T.CylinderGeometry(1, 1, 0.1, 28), 0xdfe6f2, [s * 4.05, 0, 0], {
        metalness: 0.6,
        roughness: 0.25,
        transparent: s > 0,
        opacity: s > 0 ? 0.55 : 1,
      });
      m.rotation.z = Math.PI / 2;
      return m;
    });
    scene.add(atoms.mesh, dots.mesh, lamp, tube, ...mirrors);
    const names = {
      up: life4Name(S, "yellow atoms up: 27", [-2.2, -1.5, 0]),
      light: life4Name(S, "red light: 10", [3.2, -1.5, 0]),
      down: life4Name(S, "grey atoms down: 13", [-2.2, -2.2, 0]),
    };
    life4Name(S, "pump lamp", [0, 2.4, 0]);
    life4Name(S, "mirror", [-4.05, 1.35, 0]);
    life4Name(S, "leaky mirror", [3.3, 1.35, 0]);
    life4Name(S, "beam out", [5.6, 0.45, 0]);
    camera.position.set(0.8, 2, 12.6);
    S.orbit.target.set(0.8, 0.2, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const inside = () => light.filter((l) => l.kind === "in").length,
      shine = (x, dir) => {
        const an = dice() * 6.283,
          r = Math.sqrt(dice()) * 0.75;
        light.push({ p: [x, Math.cos(an) * r, Math.sin(an) * r], v: [dir * 4, 0, 0], kind: "in" });
      },
      say = () => {
        const ups = isUp.filter(Boolean).length,
          n = inside();
        S.say(
          (!three
            ? "Two steps: the lamp knocks atoms down as often as it lifts them, so never more than half are up. Light is swallowed as fast as it is copied. No beam."
            : !pump
              ? "No pump: the atoms drop to the grey step and swallow any light that passes."
              : ups > N / 2 && n < 20
                ? "More are up, yet the light cannot build: the right mirror lets too much out, or none has started. Tap Light in."
                : "More atoms up than down, so passing light meets more atoms that add a copy than swallow it. The light grows, and a little leaves as the beam.") +
            " (Just a picture: atoms and light are not balls.)",
        );
      },
      step = (dt) => {
        const lift = pump * 0.25 * dt;
        for (let i = 0; i < N; i++) {
          if (!isUp[i]) isUp[i] = dice() < lift;
          else if (!three && dice() < lift)
            isUp[i] = false; // with two steps the pump light also sets off the atoms it lifted
          else if (dice() < 0.12 * dt) {
            // an atom lets go by itself, in a direction nobody can predict: mostly out through the side
            isUp[i] = false;
            const [y, z] = atomYZ(i),
              an = dice() * 6.283;
            if (dice() < 0.15) shine(atomX(i), dice() < 0.5 ? -1 : 1);
            else
              light.push({
                p: [atomX(i), y, z],
                v: [(dice() - 0.5) * 3, Math.cos(an) * 3, Math.sin(an) * 3],
                kind: "side",
              });
          }
        }
        for (let k = light.length - 1; k >= 0; k--) {
          const l = light[k],
            before = l.p[0];
          for (let q = 0; q < 3; q++) l.p[q] += l.v[q] * dt;
          if (l.kind !== "in") {
            if (l.p[0] > 6 || Math.hypot(l.p[1], l.p[2]) > 2.6) light.splice(k, 1);
            continue;
          }
          // passing a column of atoms: one of them may add a copy (if up) or swallow the light (if down), equally likely
          const col = Math.floor((Math.max(before, l.p[0]) + 3.15) / 0.9);
          if (col >= 0 && col < LASER_COLS && Math.min(before, l.p[0]) < -3.15 + col * 0.9 && dice() < 0.07) {
            const i = col * 5 + Math.floor(dice() * 5);
            if (!isUp[i]) {
              isUp[i] = true;
              light.splice(k, 1);
              continue;
            }
            isUp[i] = false;
            if (inside() < LASER_LIGHT) shine(l.p[0], Math.sign(l.v[0]));
          }
          if (l.p[0] < -3.95) l.v[0] = 4;
          if (l.p[0] > 3.95) {
            if (dice() < leak) l.kind = "out";
            else (l.p[0] = 3.95), (l.v[0] = -4);
          }
        }
        for (let i = 0; i < N; i++) {
          const [y, z] = atomYZ(i);
          atoms.put(i, atomX(i), y, z, isUp[i] ? 1.25 : 0.85);
          atoms.tint(i, isUp[i] ? 0xffe14a : 0x7d8aa8);
        }
        atoms.done();
        for (let k = 0; k < LASER_LIGHT + 80; k++) {
          const l = light[k];
          dots.put(k, ...(l ? l.p : [0, 0, 0]), l ? (l.kind === "side" ? 0.6 : 1) : 0);
        }
        dots.done();
        lamp.material.emissiveIntensity = pump / 8;
        const up = isUp.filter(Boolean).length;
        names.up.userData.set(`yellow atoms up: ${up}`);
        names.down.userData.set(`grey atoms down: ${N - up}`);
        names.light.userData.set(`red light: ${inside()}`);
        if (dt) say();
      };
    for (let k = 0; k < 10; k++) shine(-3.5 + k * 0.7, k % 2 ? 1 : -1);
    S.slider("Pump", [0, 10, 6, 1], "", (v) => {
      pump = v;
      say();
      step(0);
    });
    S.slider("Mirror lets out", [0, 60, 10, 5], "%", (v) => {
      leak = v / 100;
      mirrors[1].material.opacity = 0.8 - v / 100;
      say();
    });
    S.toggle("Three steps", true, (on) => {
      three = on;
      say();
    });
    S.buttons([
      [
        "Light in",
        () => {
          shine(-3.9, 1);
          step(0);
        },
      ],
      deepClock(S, step),
    ]);
  },
};

// ---- Tunnelling: an electron's wave meets a wall the electron has too little energy to climb ---------------------------
// The wave is worked out with Schrödinger's equation on a line of 400 points (units in which the electron's mass and
// Planck's constant are 1): a packet with wave number 3, so energy 4.5, starts 5 to the left of the wall.
const TUNNEL_N = 400;
const TUNNEL_DX = 0.05;
const TUNNEL_DT = 0.001;
const TUNNEL_STEPS = 3200; // by then the two parts of the wave are well clear of the wall
const TUNNEL_ENERGY = 4.5;
const TUNNEL_WIDE = 0.45; // scene units for one unit along the line
SIMS["tunnel-wall"] = {
  title: "Through the wall",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(53),
      N = TUNNEL_N,
      COLS = N / 2,
      re = new Float32Array(N),
      im = new Float32Array(N),
      V = new Float32Array(N),
      xAt = (i) => -10 + i * TUNNEL_DX,
      chanceAt = (i) => re[i] * re[i] + im[i] * im[i],
      geo = new T.BufferGeometry(),
      spots = new Float32Array(COLS * 12),
      hill = new T.Mesh(
        geo,
        new T.MeshStandardMaterial({ color: 0x4fd6c4, emissive: 0x0d4a44, roughness: 0.5, side: T.DoubleSide }),
      ),
      wall = simShape(T, new T.BoxGeometry(1, 1, 1.5), 0xc9a36b, [0, 0, 0], { transparent: true, opacity: 0.7 }),
      level = simShape(T, new T.BoxGeometry(3, 0.05, 0.08), 0xffe45c, [0, 1.1, 0.78], { emissive: 0x7a6800 }),
      found = [], // where electrons were found: [x, z]
      dots = deepBalls(T, 240, 0.07),
      wallName = life4Name(S, "wall", [0, 2, 0]),
      names = {
        before: life4Name(S, "orange: found before", [-2.6, -0.4, 1.4]),
        past: life4Name(S, "green: found past", [2.6, -0.4, 1.4]),
      };
    let tall = 1.3, // the wall's height, as a multiple of the electron's energy
      thick = 0.8,
      done = 0, // steps of the wave worked out so far
      chance = 0,
      past = 0;
    const index = [];
    for (let c = 0; c < COLS - 1; c++) {
      const k = c * 4;
      index.push(k, k + 4, k + 1, k + 1, k + 4, k + 5, k + 2, k + 6, k + 3, k + 3, k + 6, k + 7);
    }
    geo.setIndex(index);
    geo.setAttribute("position", new T.BufferAttribute(spots, 3));
    const load = () => {
        let sum = 0;
        for (let i = 0; i < N; i++) {
          const x = xAt(i),
            g = Math.exp(-((x + 5) ** 2) / 4);
          re[i] = g * Math.cos(3 * x);
          im[i] = g * Math.sin(3 * x);
          sum += chanceAt(i) * TUNNEL_DX;
          V[i] = x >= 0 && x < thick - 0.001 ? tall * TUNNEL_ENERGY : 0;
        }
        const k = 1 / Math.sqrt(sum);
        for (let i = 0; i < N; i++) (re[i] *= k), (im[i] *= k);
        done = 0;
      },
      // moves the wave on by n small steps of time
      run = (n) => {
        const k = (0.5 * TUNNEL_DT) / TUNNEL_DX ** 2;
        for (let s = 0; s < n; s++) {
          for (let i = 1; i < N - 1; i++) re[i] += -k * (im[i + 1] - 2 * im[i] + im[i - 1]) + TUNNEL_DT * V[i] * im[i];
          for (let i = 1; i < N - 1; i++) im[i] -= -k * (re[i + 1] - 2 * re[i] + re[i - 1]) + TUNNEL_DT * V[i] * re[i];
        }
        done += n;
      },
      draw = () => {
        for (let c = 0; c < COLS; c++) {
          const x = xAt(c * 2) * TUNNEL_WIDE,
            h = 0.01 + chanceAt(c * 2) * 4;
          spots.set([x, 0, 0.6, x, h, 0.6, x, h, 0.6, x, h, -0.6], c * 12);
        }
        geo.attributes.position.needsUpdate = true;
        geo.computeVertexNormals();
        for (let k = 0; k < 240; k++) {
          const f = found[found.length - 1 - k];
          dots.put(k, f ? f[0] : 0, 0.06, f ? f[1] : 0, f ? 1 : 0);
          dots.tint(k, f && f[0] > 0 ? 0x7dff9a : 0xffb347);
        }
        dots.done();
        names.before.userData.set(`orange: ${found.length - past} found before`);
        names.past.userData.set(`green: ${past} found past`);
      },
      // where the wave ends up, and from that the chance of finding the electron past the wall
      finish = () => {
        run(TUNNEL_STEPS - done);
        let far = 0,
          all = 0;
        for (let i = 0; i < N; i++) (all += chanceAt(i)), xAt(i) >= thick && (far += chanceAt(i));
        chance = far / all;
      },
      // one electron is found, whole, in one place: the wave gives only the chance of where
      detect = () => {
        const over = dice() < chance,
          mine = (i) => xAt(i) >= thick === over;
        let sum = 0;
        for (let i = 0; i < N; i++) if (mine(i)) sum += chanceAt(i);
        let pick = dice() * sum,
          at = 0;
        for (let i = 0; i < N && pick > 0; i++) if (mine(i)) (pick -= chanceAt(i)), (at = i);
        found.push([xAt(at) * TUNNEL_WIDE, 0.7 + dice() * 0.5]);
        past += over;
      },
      say = () =>
        S.say(
          (tall > 1
            ? `Too little energy to climb, yet the wave leaks through: the electron is found past the wall about ${chance < 0.01 ? "0" : Math.round(chance * 100)} in 100 times.`
            : "Enough energy to go over, yet part of the wave still bounces back, so some electrons are found before the wall.") +
            " (Hill: chance of finding it. Not to scale.)",
        ),
      fresh = () => {
        load();
        finish();
        found.length = past = 0;
        wall.scale.set(thick * TUNNEL_WIDE, 1.1 * tall, 1);
        wall.position.set((thick * TUNNEL_WIDE) / 2, 0.55 * tall, 0);
        wallName.position.y = Math.max(1.1 * tall, 1.3) + 0.4;
        say();
        draw();
      };
    let playing = false,
      ready = false;
    scene.add(hill, wall, level, dots.mesh, simShape(T, new T.BoxGeometry(9.4, 0.1, 2.2), 0x1b2238, [0, -0.06, 0.2]));
    life4Name(S, "electron's energy", [3.9, 1.1, 0.78]);
    life4Name(S, "green hill: where it may be", [-2.4, 4.2, 0]);
    camera.position.set(0, 4, 12.6);
    S.orbit.target.set(0, 2.1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    S.slider("Wall height", [0.5, 3, 1.3, 0.1], "×", (v) => {
      tall = v;
      playing = false;
      if (ready) fresh();
    });
    S.slider("Wall thickness", [1, 15, 8, 1], "", (v) => {
      thick = v / 10;
      playing = false;
      if (ready) fresh();
    });
    ready = true;
    fresh();
    const sendOne = () => {
      if (S.calm) return detect(), draw();
      load();
      playing = true;
    };
    S.buttons([
      ["Send one", sendOne],
      [
        "Send 100",
        () => {
          playing = false;
          finish();
          for (let k = 0; k < 100; k++) detect();
          draw();
        },
      ],
    ]);
    sendOne();
    S.frame(() => {
      if (!playing) return;
      run(Math.min(28, TUNNEL_STEPS - done));
      if (done >= TUNNEL_STEPS) (playing = false), detect();
      draw();
    });
  },
};

// ---- Liquids: three jets from a tank on a stool. Depth decides the push, not the amount of water -------------------------
const JET_HOLES = [20, 12, 4]; // height of each hole above the base of the tank, in centimetres (top, middle, low)
const JET_STOOL = 40; // height of the stool, in centimetres
// how far from the tank a jet lands (cm): water leaves a hole at the speed something would gain falling from the water
// line to the hole (Torricelli), then falls to the floor
const jetReach = (depth, hole) => (depth > hole ? 2 * Math.sqrt((depth - hole) * (hole + JET_STOOL)) : 0);
SIMS["three-jets"] = {
  title: "Three jets from a tank",
  run(S) {
    const { T, scene, camera } = S,
      water = simShape(T, new T.BoxGeometry(1, 1, 1.6), 0x3d8bff, [0, 0, 0], {
        transparent: true,
        opacity: 0.55,
        depthWrite: false,
      }),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(1, 3.2, 1.6)),
        new T.LineBasicMaterial({ color: 0xcfe0ff }),
      ),
      jetMat = new T.MeshStandardMaterial({ color: 0x6fb2ff, roughness: 0.3, transparent: true, opacity: 0.85 }),
      jets = JET_HOLES.map(() => new T.Mesh(new T.BufferGeometry(), jetMat)),
      pools = JET_HOLES.map(() => {
        const m = simShape(T, new T.CircleGeometry(0.32, 20), 0x6fb2ff, [0, 0.02, 0]);
        m.rotation.x = -Math.PI / 2;
        return m;
      }),
      drops = deepBalls(T, 15, 0.075, { color: 0xbfe0ff }),
      arrows = new T.Group(),
      names = {
        tank: life4Name(S, "glass tank", [-1, 7.8, 0], 0.5),
        water: life4Name(S, "water", [-1, 6.5, 0], 0.5),
        push: life4Name(S, "push arrows", [-4.3, 5.6, 0], 0.5),
        land: ["top jet", "middle jet", "low jet"].map((n, k) =>
          life4Name(S, `${n}: 100 cm`, [0, 1.6 + k * 1.15, 0], 0.62),
        ),
      },
      ruler = document.createElement("canvas"),
      g = ruler.getContext("2d");
    let depth = 28,
      wide = 20,
      pushes = true,
      flow = 0;
    ruler.width = 1024;
    ruler.height = 96;
    g.fillStyle = "#f4ead2";
    g.fillRect(0, 0, 1024, 96);
    g.fillStyle = "#222";
    g.font = "600 52px sans-serif";
    g.textAlign = "center";
    for (let cm = 0; cm <= 90; cm += 10) {
      const x = (cm / 90) * 1024;
      g.fillRect(x - 3, 0, 6, cm % 20 ? 20 : 34);
      if (cm && cm % 20 === 0) g.fillText(`${cm} cm`, x, 84);
    }
    const board = new T.Mesh(
      new T.PlaneGeometry(9, 0.84),
      new T.MeshBasicMaterial({ map: new T.CanvasTexture(ruler) }),
    );
    board.position.set(4.5, 0.42, -1);
    scene.add(
      water,
      glass,
      ...jets,
      ...pools,
      drops.mesh,
      arrows,
      board,
      simShape(T, new T.BoxGeometry(13.5, 0.2, 4), 0x2a3350, [2.6, -0.1, 0]),
      simShape(T, new T.BoxGeometry(3.4, 0.2, 2), 0x9a6b3f, [-1.55, 3.9, 0]),
    );
    for (const x of [-3.05, -0.05])
      for (const z of [-0.8, 0.8]) scene.add(simShape(T, new T.BoxGeometry(0.2, 3.8, 0.2), 0x9a6b3f, [x, 1.9, z]));
    life4Name(S, "stool", [-1.55, 2.6, 1], 0.55);
    life4Name(S, "ruler on the floor", [6.5, -0.45, -1], 0.55);
    camera.position.set(2.4, 4.4, 17.5);
    S.orbit.target.set(2.4, 3.6, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 26;
    life4Lift(S);
    // the place of a drop that left a hole a share s of its fall ago (scene units: 1 is 10 cm)
    const along = (hole, s) => {
        const fall = Math.sqrt((2 * (hole + JET_STOOL)) / 981) * s; // seconds
        return new T.Vector3(
          (Math.sqrt(2 * 981 * (depth - hole)) * fall) / 10,
          (hole + JET_STOOL - 490.5 * fall * fall) / 10,
          0,
        );
      },
      put = () => {
        const w = wide / 10,
          reach = JET_HOLES.map((h) => jetReach(depth, h));
        water.scale.set(w, depth / 10, 1);
        water.position.set(-w / 2, 4 + depth / 20, 0);
        glass.scale.x = w;
        glass.position.set(-w / 2, 5.6, 0);
        JET_HOLES.forEach((hole, k) => {
          jets[k].visible = pools[k].visible = reach[k] > 0;
          if (!reach[k]) return;
          jets[k].geometry.dispose();
          jets[k].geometry = new T.TubeGeometry(
            new T.CatmullRomCurve3(Array.from({ length: 14 }, (_, i) => along(hole, i / 13))),
            28,
            0.055,
            8,
          );
          pools[k].position.x = reach[k] / 10;
        });
        arrows.clear();
        if (pushes)
          for (let k = 0; k < 5; k++) {
            const deep = (depth * (k + 0.5)) / 5; // cm below the water line
            arrows.add(
              new T.ArrowHelper(
                new T.Vector3(1, 0, 0),
                new T.Vector3(-0.06 - deep * 0.05, 4 + (depth - deep) / 10, 0.84),
                deep * 0.05,
                0xffe45c,
                Math.min(0.28, deep * 0.025),
                0.2,
              ),
            );
          }
        names.tank.position.x = names.water.position.x = -w / 2;
        names.push.position.x = -w - 2.4;
        names.water.position.y = 4 + Math.max(depth, 5) / 20;
        names.push.visible = pushes;
        names.land.forEach((tag, k) => {
          tag.visible = reach[k] > 0;
          tag.userData.set(`${["top", "middle", "low"][k]} jet: ${Math.round(reach[k])} cm`);
          tag.position.x = Math.max(reach[k] / 10, 1.8);
        });
        S.say(
          (reach[0]
            ? "The lowest hole has the most water above it, so its jet is pushed hardest and lands farthest."
            : reach[2]
              ? "The water is below a hole, so it is dry. The other jets are weaker: less water stands above them."
              : "The water is below every hole, so nothing runs out.") +
            " Change the width: the jets stay put. Depth decides the push. (A tap keeps it full.)",
        );
      };
    S.slider("Water depth", [2, 30, 28, 1], " cm", (v) => {
      depth = v;
      put();
    });
    S.slider("Tank width", [10, 30, 20, 1], " cm", (v) => {
      wide = v;
      put();
    });
    S.toggle("Push arrows", true, (on) => {
      pushes = on;
      put();
    });
    S.frame((dt) => {
      if (!S.calm) flow = (flow + dt * 0.9) % 1;
      JET_HOLES.forEach((hole, k) => {
        for (let i = 0; i < 5; i++) {
          const p = along(hole, ((flow + i) / 5) % 1);
          drops.put(k * 5 + i, p.x, p.y, p.z, depth > hole ? 1 : 0);
        }
      });
      drops.done();
    });
  },
};

// ---- Plasma: a charged particle circles a magnetic field line and slides along it --------------------------------------
SIMS["charge-spiral"] = {
  title: "A charge in a magnetic field",
  run(S) {
    const { T, scene, camera } = S,
      lineMat = new T.MeshBasicMaterial({ color: 0x7fb4ff, transparent: true, opacity: 0.6 }),
      path = new T.Mesh(new T.BufferGeometry(), new T.MeshStandardMaterial({ color: 0xffe45c, emissive: 0x6b5a00 })),
      charge = simShape(T, new T.SphereGeometry(0.2, 18, 12), 0xff5a4f, [0, 0, 0], { emissive: 0x400808 }),
      name = life4Name(S, "+ charge", [-3.6, 2.2, 0]),
      pathName = life4Name(S, "yellow: the charge's path", [0, 3.2, 0]);
    let field = 2,
      across = 1.5,
      forward = 1,
      sign = 1,
      numbers = false,
      time = 0;
    for (const y of [-1.3, 0, 1.3])
      for (const z of [-1.3, 0, 1.3]) {
        const line = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 10, 6), lineMat),
          tip = new T.Mesh(new T.ConeGeometry(0.1, 0.3, 10), lineMat);
        line.rotation.z = tip.rotation.z = -Math.PI / 2;
        line.position.set(0, y, z);
        tip.position.set(5.1, y, z);
        scene.add(line, tip);
      }
    scene.add(path, charge);
    life4Name(S, "blue arrows: magnetic field", [2.2, -2.4, 1.3]);
    camera.position.set(-7.8, 4.1, 10.3);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    // The field points along x. Its push on the charge is sideways to the motion and to the field (charge × velocity ×
    // field), so the charge goes round the line; t seconds after the start the charge is here:
    const rate = () => field * 1.2, // how fast it goes round (radians a second): stronger field, faster
      radius = () => across / rate(),
      spot = (t) => {
        const a = rate() * t;
        return new T.Vector3(forward ? -4.5 + forward * t : 0, radius() * Math.sin(a), sign * radius() * Math.cos(a));
      },
      trip = () => (forward ? 9 / forward : 6.283 / rate()), // seconds for the whole path drawn
      put = () => {
        path.geometry.dispose();
        path.geometry = new T.TubeGeometry(
          new T.CatmullRomCurve3(Array.from({ length: 240 }, (_, i) => spot((trip() * i) / 239))),
          480,
          0.035,
          6,
        );
        charge.material.color.set(sign > 0 ? 0xff5a4f : 0x4f9bff);
        name.userData.set(sign > 0 ? "+ charge" : "− charge");
        pathName.userData.set(
          numbers
            ? `circle ${(radius() * 2).toFixed(1)} wide, ${(rate() / 6.283).toFixed(2)} turns a second`
            : "yellow: the charge's path",
        );
        S.say(
          (!across
            ? "Moving straight along a field line, the charge feels no push at all."
            : !forward
              ? "With no speed along the line, the charge only circles it."
              : "The field pushes a moving charge sideways, so it circles the line while sliding along it: a spiral.") +
            ` ${sign > 0 ? "A negative charge circles the other way" : "Earth's field steers charges from the Sun like this, to light the aurora"}. (Lines are a drawing: the field fills space.)`,
        );
        follow(S.calm ? trip() / 2 : time);
      },
      follow = (t) => {
        charge.position.copy(spot(t));
        name.position.copy(charge.position).y += 0.7;
      };
    S.slider("Field", [1, 5, 2, 0.5], "", (v) => {
      field = v;
      put();
    });
    S.slider("Speed across", [0, 3, 1.5, 0.1], "", (v) => {
      across = v;
      put();
    });
    S.slider("Speed along", [0, 3, 1, 0.1], "", (v) => {
      forward = v;
      put();
    });
    S.toggle("Negative charge", false, (on) => {
      sign = on ? -1 : 1;
      put();
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      put();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time = (time + dt) % trip();
      follow(time);
    });
  },
};

// ---- Light in packets: light knocks electrons out of a caesium plate, one packet for one electron -----------------------
const PLATE_COST = 3.4; // energy an electron needs to leave caesium, in units of 10⁻¹⁹ joule (about 2.1 electron volts)
const packetEnergy = (nm) => 1986 / nm; // energy of one packet of light of this wavelength, in the same units (h × c ÷ wavelength)
SIMS["knock-out-plate"] = {
  title: "Light knocks electrons out",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(67),
      packets = [], // on the way to the plate: { p, to, nm }
      electrons = [], // freed: { p, v, age }
      light = deepBalls(T, 60, 0.1),
      freed = deepBalls(T, 60, 0.06, { color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 0.8 }),
      bulb = simShape(T, new T.SphereGeometry(0.42, 18, 12), 0xffffff, [-4, 0.4, 0]),
      names = {
        count: life4Name(S, "packets 0 · electrons freed 0", [-2.2, 4.6, 0]),
        cost: life4Name(S, "one packet 4.4, cost to leave 3.4 (×10⁻¹⁹ J)", [-2.2, 3.8, 0], 0.55),
      };
    let nm = 450,
      rate = 12,
      owed = 0,
      sent = 0,
      out = 0,
      numbers = false;
    const shade = simShape(T, new T.ConeGeometry(0.7, 0.9, 20, 1, true), 0x59627a, [-4.25, 0.4, 0], {
      side: T.DoubleSide,
    });
    shade.rotation.z = -Math.PI / 2;
    scene.add(
      light.mesh,
      freed.mesh,
      bulb,
      shade,
      simShape(T, new T.BoxGeometry(0.3, 3.2, 3.2), 0xd9c88a, [2.65, 0.4, 0], { metalness: 0.5, roughness: 0.35 }),
      simShape(T, new T.BoxGeometry(9, 0.15, 4), 0x1b2238, [-0.5, -1.4, 0]),
    );
    life4Name(S, "lamp", [-4.3, 1.4, 0]);
    life4Name(S, "caesium plate", [2.7, 2.3, 0]);
    life4Name(S, "light packets (coloured)", [-0.2, 1.4, 0]);
    life4Name(S, "freed electrons (white)", [-0.3, -1.1, 1.4]);
    camera.position.set(-1.2, 2.2, 11.2);
    S.orbit.target.set(-0.6, 0.4, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const enough = () => packetEnergy(nm) >= PLATE_COST,
      // a packet reaches the plate: if it is big enough, it may free one electron, who leaves with what is left over
      land = (to) => {
        sent++;
        if (!enough() || dice() > 0.6) return;
        out++;
        const v = [-1, (dice() - 0.5) * 0.9, (dice() - 0.5) * 0.9],
          len = Math.hypot(...v),
          speed = 0.7 + 1.8 * Math.sqrt((packetEnergy(nm) - PLATE_COST) / 1.6),
          far = S.calm ? 0.5 + dice() * 2.5 : 0;
        electrons.push({ p: to.map((x, q) => x + (v[q] / len) * far), v: v.map((x) => (x / len) * speed), age: 0 });
        if (electrons.length > 60) electrons.shift();
      },
      fire = () => {
        const to = [2.45, 0.4 + (dice() - 0.5) * 2.6, (dice() - 0.5) * 2.6];
        if (S.calm) return land(to);
        if (packets.length < 60) packets.push({ p: [-3.6, 0.4, 0], to });
      },
      draw = () => {
        const [r, gr, b] = quantumHue(nm),
          colour = new T.Color(r, gr, b);
        bulb.material.color.copy(colour);
        for (let k = 0; k < 60; k++) {
          const l = packets[k],
            e = electrons[k];
          light.put(k, ...(l ? l.p : [0, 0, 0]), l ? 1 : 0);
          light.tint(k, colour);
          freed.put(k, ...(e ? e.p : [0, 0, 0]), e ? 1 : 0);
        }
        light.done();
        freed.done();
        names.count.userData.set(`packets ${sent} · electrons freed ${out}`);
        names.cost.visible = numbers;
        names.cost.userData.set(`one packet ${packetEnergy(nm).toFixed(1)}, cost to leave ${PLATE_COST} (×10⁻¹⁹ J)`);
      },
      say = () =>
        S.say(
          (enough()
            ? "Each packet has enough energy to free one electron. Brighter light sends more packets, so more electrons; bluer light makes each leave faster."
            : "These packets are too small to pay the cost of leaving. However bright the lamp, no electron leaves: it takes one whole packet or none.") +
            " (A model: light is not little balls; really far fewer packets free one.)",
        ),
      step = (dt) => {
        owed += rate * dt;
        while (owed >= 1) owed--, fire();
        for (let k = packets.length - 1; k >= 0; k--) {
          const l = packets[k],
            d = l.to.map((x, q) => x - l.p[q]),
            left = Math.hypot(...d),
            go = 7 * dt;
          if (go >= left) packets.splice(k, 1), land(l.to);
          else l.p = l.p.map((x, q) => x + (d[q] / left) * go);
        }
        for (let k = electrons.length - 1; k >= 0; k--) {
          const e = electrons[k];
          e.age += dt;
          e.p = e.p.map((x, q) => x + e.v[q] * dt);
          if (e.age > 2.2) electrons.splice(k, 1);
        }
        draw();
      };
    S.slider("Colour", [400, 700, 450, 10], " nm", (v) => {
      nm = v;
      sent = out = 0;
      electrons.length = 0;
      say();
      draw();
    });
    S.slider("Brightness", [0, 40, 12, 1], "", (v) => {
      rate = v;
      bulb.scale.setScalar(0.6 + v / 50);
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      draw();
    });
    S.buttons([
      [
        "One packet",
        () => {
          fire();
          draw();
        },
      ],
      deepClock(S, step),
    ]);
    if (S.calm) for (let k = 0; k < 12; k++) fire();
    draw();
  },
};

// ---- Antimatter: the track that curved the wrong way (Carl Anderson's cloud chamber, 1932) ------------------------------
SIMS["curved-track"] = {
  title: "The track that curved the wrong way",
  run(S) {
    const { T, scene, camera } = S,
      markMat = new T.MeshBasicMaterial({ color: 0x7fb4ff, transparent: true, opacity: 0.7 }),
      crosses = new T.Group(), // the field points away from you, into the picture
      points = new T.Group(), // the field points towards you
      track = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0xffffff })),
      head = simShape(T, new T.SphereGeometry(0.16, 16, 12), 0xff5a4f, [0, 0, 0.2], { emissive: 0x401010 }),
      fieldName = life4Name(S, "blue dots: field comes out", [0, 3.15, 0], 0.55),
      name = life4Name(S, "", [0, 0, 0.2], 0.6);
    let charge = 1,
      into = true,
      speed = 3,
      path = [],
      at = 0;
    const floor = simShape(T, new T.CylinderGeometry(3, 3, 0.2, 48), 0x10182c, [0, 0, -0.15]);
    floor.rotation.x = Math.PI / 2; // the round floor of the chamber faces you
    scene.add(
      floor,
      simShape(T, new T.TorusGeometry(3, 0.09, 10, 64), 0x8b93a8, [0, 0, 0]),
      simShape(T, new T.BoxGeometry(5.6, 0.2, 0.3), 0x9aa3b5, [0, 0, 0.05], { metalness: 0.4 }),
      crosses,
      points,
      track,
      head,
    );
    for (let x = -2; x <= 2; x++)
      for (let y = -2; y <= 2; y++) {
        if (!y || Math.hypot(x, y) > 2.6) continue;
        for (const turn of [0.785, -0.785]) {
          const bar = new T.Mesh(new T.BoxGeometry(0.3, 0.05, 0.02), markMat);
          bar.position.set(x, y, -0.03);
          bar.rotation.z = turn;
          crosses.add(bar);
        }
        const dot = new T.Mesh(new T.CircleGeometry(0.09, 12), markMat);
        dot.position.set(x, y, -0.03);
        points.add(dot);
      }
    life4Name(S, "lead plate", [2.1, 0.45, 0.1], 0.5);
    life4Name(S, "white line: its track", [-2.6, 1.9, 0.2], 0.5);
    camera.position.set(0, 0, 15);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    // The particle comes in at the bottom, going up. The magnet's push is sideways (charge × velocity × field): with the
    // field pointing into the picture a positive charge turns left. The lead plate takes away more than half of the particle's momentum, so
    // the path curls more tightly after it: that shows which way the particle was going.
    const follow = () => {
        head.position.copy(path[S.calm ? path.length - 1 : Math.min(at, path.length - 1)]);
        name.position.set(head.position.x, head.position.y + 0.65, 0.2);
      },
      put = () => {
        let x = 0,
          y = -2.95,
          th = Math.PI / 2,
          p = speed;
        path = [];
        for (let k = 0; k < 900 && Math.hypot(x, y) < 3; k++) {
          path.push(new T.Vector3(x, y, 0.2));
          const before = y;
          x += Math.cos(th) * 0.02;
          y += Math.sin(th) * 0.02;
          if (before * y < 0) p /= 2.5;
          th += ((charge * (into ? 1 : -1) * 0.4) / p) * 0.02;
        }
        track.geometry.dispose();
        track.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(path), path.length, 0.045, 6);
        crosses.visible = into;
        points.visible = !into;
        head.material.color.set(charge > 0 ? 0xff5a4f : 0x4f9bff);
        fieldName.userData.set(into ? "blue ×: field goes in" : "blue dots: field comes out");
        name.userData.set(charge > 0 ? "positron (+)" : "electron (−)");
        follow();
        const side = charge * (into ? 1 : -1) > 0 ? "left" : "right";
        S.say(
          `${charge > 0 ? "A positron, the electron's antimatter twin, bends the opposite way to an electron" : "An electron's path bends in the magnet"}: here to the ${side}. Past the lead plate the track curls tighter: it slowed, so it was going up. (Drawing after Anderson's 1932 photo.)`,
        );
      };
    S.slider("Speed", [2, 5, 3, 0.1], "", (v) => {
      speed = v;
      put();
    });
    S.toggle("Reverse field", false, (on) => {
      into = !on;
      put();
    });
    S.buttons(
      [
        ["Positron", 1],
        ["Electron", -1],
      ].map(([label, q]) => [
        label,
        () => {
          charge = q;
          at = 0;
          put();
        },
      ]),
    );
    S.frame((dt) => {
      if (S.calm) return;
      at = (at + Math.ceil(dt * 90)) % (path.length + 60);
      follow();
    });
  },
};

// ---- Counting atoms: balance the equation for burning methane (piped cooking gas) --------------------------------------
// each molecule as its atoms: [element, x, y, z]; sizes and colours of the atoms below
const BALANCE_ATOMS = { C: [0.26, 0x4a4f5a], H: [0.15, 0xf2f4f8], O: [0.23, 0xe8483f] };
const BALANCE_PARTS = [
  {
    name: "CH₄ methane",
    x: -3.8,
    atoms: [
      ["C", 0, 0, 0],
      ["H", 0.25, 0.25, 0.25],
      ["H", -0.25, -0.25, 0.25],
      ["H", -0.25, 0.25, -0.25],
      ["H", 0.25, -0.25, -0.25],
    ],
  },
  {
    name: "O₂ oxygen",
    x: -1.5,
    atoms: [
      ["O", -0.2, 0, 0],
      ["O", 0.2, 0, 0],
    ],
  },
  {
    name: "CO₂",
    x: 1.5,
    atoms: [
      ["C", 0, 0, 0],
      ["O", -0.42, 0, 0],
      ["O", 0.42, 0, 0],
    ],
  },
  {
    name: "H₂O water",
    x: 3.6,
    atoms: [
      ["O", 0, 0, 0],
      ["H", -0.24, -0.18, 0],
      ["H", 0.24, -0.18, 0],
    ],
  },
];
SIMS["balance-atoms"] = {
  title: "Balance the equation",
  run(S) {
    const { T, scene, camera } = S,
      balls = deepBalls(T, 4 * 13, 1),
      n = [1, 1, 1, 1], // how many of each molecule
      sums = ["carbon", "hydrogen", "oxygen"].map((el, k) => life4Name(S, el, [(k - 1) * 4, 4.0, 0], 0.8)),
      // atoms of an element on the left (parts 0 and 1) or on the right (parts 2 and 3)
      count = (el, side) =>
        [0, 1].reduce(
          (sum, k) => sum + n[side * 2 + k] * BALANCE_PARTS[side * 2 + k].atoms.filter((a) => a[0] === el).length,
          0,
        ),
      put = () => {
        let at = 0;
        BALANCE_PARTS.forEach((part, k) => {
          for (let m = 0; m < n[k]; m++)
            for (const [el, x, y, z] of part.atoms) {
              balls.put(at, part.x + x, 0.5 + m * 0.85 + y, z, BALANCE_ATOMS[el][0]);
              balls.tint(at++, BALANCE_ATOMS[el][1]);
            }
        });
        for (; at < 4 * 13; at++) balls.put(at, 0, 0, 0, 0);
        balls.done();
        const rows = ["C", "H", "O"].map((el) => [el, count(el, 0), count(el, 1)]),
          wrong = rows.filter((r) => r[1] !== r[2]);
        rows.forEach(([, l, r], k) =>
          sums[k].userData.set(`${["carbon", "hydrogen", "oxygen"][k]} ${l}→${r} ${l === r ? "✓" : "✗"}`),
        );
        S.say(
          (wrong.length
            ? "Not balanced: atoms cannot appear or vanish. Change the molecule counts until every before→after matches."
            : n[0] > 1
              ? "Balanced, but the same recipe made bigger. The smallest whole numbers: CH₄ + 2 O₂ → CO₂ + 2 H₂O."
              : "Balanced: CH₄ + 2 O₂ → CO₂ + 2 H₂O. Every atom that goes in comes out, with new partners: cooking gas burning.") +
            " (Real atoms have no colour; shapes simplified.)",
        );
      };
    scene.add(balls.mesh, simShape(T, new T.BoxGeometry(9.6, 0.12, 2), 0x1b2238, [0, -0.06, 0]));
    BALANCE_PARTS.forEach((part) => life4Name(S, part.name, [part.x, -0.55, 0.6], 0.5));
    life4Name(S, "grey = carbon", [-3.8, -1.25, 0.6], 0.6);
    life4Name(S, "white = hydrogen", [0, -1.25, 0.6], 0.6);
    life4Name(S, "red = oxygen", [3.6, -1.25, 0.6], 0.6);
    S.label("+", [-2.65, 0.5, 0], 0.7);
    S.label("→", [0, 0.5, 0], 1);
    S.label("+", [2.55, 0.5, 0], 0.7);
    camera.position.set(0, 2, 12);
    S.orbit.target.set(0, 1.5, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    ["CH₄", "O₂", "CO₂", "H₂O"].forEach((label, k) =>
      S.slider(label, [1, 4, 1, 1], "", (v) => {
        n[k] = v;
        put();
      }),
    );
  },
};
