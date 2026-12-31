/* 3D scenes about how plants sense and respond, how they grow from seed to seed, and the senses beyond five (lists:
   app/content/3d_sims/batch08.md). Engine: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift
   (12-sims-life4.js), lifeMat and lifeMesh (12-sims-life.js), PLANT_GREEN and PLANT_ROOT (12-sims-plants.js). */

// a stem or root: the tube `mesh` is laid again along points [[x, y, z], …]
const n29Tube = (T, mesh, pts, r) => simReshape(mesh, simPipe(T, pts, r, pts.length * 4));
// a tube that starts empty, to be laid with n29Tube
const n29TubeMesh = (T, scene, color) => {
  const m = new T.Mesh(new T.BufferGeometry(), lifeMat(T, color));
  scene.add(m);
  return m;
};
// a flat leaf or plate: a squashed ball
const n29Leaf = (T, color, at, size) => lifeMesh(T, new T.SphereGeometry(1, 18, 10), lifeMat(T, color), at, size);
// the colour a fraction k of the way from colour a to colour b
const n29Mix = (T, a, b, k) => new T.Color(a).lerp(new T.Color(b), k);
// a row of round choice buttons where one is chosen: fn(index) is called at the start and at each choice
const n29Choice = (S, names, start, fn) => {
  const pick = (i) => {
    bts.forEach((b, j) => b.setAttribute("aria-pressed", j === i));
    fn(i);
  };
  const bts = S.buttons(names.map((n, i) => [n, () => pick(i)]));
  bts.forEach((b) => (b.className = "chip"));
  pick(start);
};
// an angle (in degrees) turned the short way from a to b
const n29Turn = (a, b) => ((((b - a) % 360) + 540) % 360) - 180;

SIMS["root-feels-down"] = {
  title: "Roots down, shoots up",
  run(S) {
    const { T, scene, camera } = S,
      POT = [-1.6, 0.5, 0], // where the seed sits: the pot turns about it
      CELL = [3.4, 0.5, 0],
      pot = new T.Group(),
      soil = lifeMesh(T, new T.BoxGeometry(3.6, 3.6, 1), lifeMat(T, 0x7a5233, 0.55, { depthWrite: false }), [0, 0, 0]),
      rim = new T.LineSegments(new T.EdgesGeometry(soil.geometry), new T.LineBasicMaterial({ color: 0xe8d9b0 })),
      top = lifeMesh(T, new T.BoxGeometry(1.2, 0.18, 1.05), lifeMat(T, 0xe8554a), [0, 1.85, 0]),
      seed = lifeMesh(T, new T.SphereGeometry(0.22, 14, 10), lifeMat(T, 0xd9b36a), [...POT], [1, 0.8, 0.8]),
      root = n29TubeMesh(T, scene, PLANT_ROOT),
      shoot = n29TubeMesh(T, scene, PLANT_GREEN),
      cell = new T.Group(),
      wall = lifeMesh(T, new T.BoxGeometry(1.8, 2.5, 0.5), lifeMat(T, 0x9fd6f2, 0.3, { depthWrite: false }), [0, 0, 0]),
      grains = Array.from({ length: 8 }, () =>
        lifeMesh(T, new T.SphereGeometry(0.17, 10, 8), lifeMat(T, 0xf59e0b), [0, 0, 0]),
      ),
      down = simArrow(S, 0xffe14d, 0.06),
      tagRoot = life4Name(S, "Root", [0, 0, 0]),
      tagShoot = life4Name(S, "Shoot", [0, 0, 0]),
      tagTop = life4Name(S, "Pot top", [0, 0, 0]),
      tagGrains = life4Name(S, "Heavy grains", [0, 0, 0]),
      tagCell = life4Name(S, "Root-tip cell", [CELL[0], CELL[1] + 1.95, 0]);
    life4Name(S, "Down", [-4.9, -0.6, 0]);
    let turn = 90,
      days = 3,
      zoom = true;
    pot.position.set(...POT);
    pot.add(soil, rim, top);
    cell.position.set(...CELL);
    cell.add(
      wall,
      new T.LineSegments(new T.EdgesGeometry(wall.geometry), new T.LineBasicMaterial({ color: 0xe8f4ff })),
    );
    grains.forEach((g) => cell.add(g));
    scene.add(pot, seed, cell);
    down.set(-4.9, 0.6, 0, 0, -1.3, 0);
    // a path that starts along angle a0 (degrees), goes `old` straight, then `grown` more, bending towards angle a1
    const path = (a0, a1, grown) => {
      const pts = [],
        d = n29Turn(a0, a1) * Math.min(1, days / 1.5),
        rad = (a) => (a * Math.PI) / 180;
      let x = POT[0],
        y = POT[1];
      for (let i = 0; i <= 12; i++) {
        const f = Math.max(0, (i - 5) / 7),
          a = a0 + d * simEase(f, 0, 1),
          len = i < 5 ? 0.18 : (grown * 1.1) / 7;
        if (i) (x += Math.cos(rad(a)) * len), (y += Math.sin(rad(a)) * len);
        pts.push([x, y, 0.05]);
      }
      return pts;
    };
    const redraw = () => {
      const rad = (turn * Math.PI) / 180,
        rp = path(-90 + turn, -90, days / 5 + 0.05),
        sp = path(90 + turn, 90, days / 5 + 0.05),
        r = rp[rp.length - 1],
        s = sp[sp.length - 1],
        tipA = Math.atan2(r[1] - rp[rp.length - 2][1], r[0] - rp[rp.length - 2][0]),
        low = new T.Vector3(0, -1, 0).applyAxisAngle(new T.Vector3(0, 0, 1), -(tipA + Math.PI / 2)); // "down" as the cell sees it
      pot.rotation.z = rad;
      n29Tube(T, root, rp, 0.07);
      n29Tube(T, shoot, sp, 0.09);
      tagRoot.position.set(r[0], r[1] - 0.6, 0);
      tagShoot.position.set(s[0], s[1] + 0.6, 0);
      tagTop.position.set(POT[0] - Math.sin(rad) * 2.4, POT[1] + Math.cos(rad) * 2.4, 0);
      cell.visible = tagCell.visible = tagGrains.visible = zoom;
      cell.rotation.z = tipA + Math.PI / 2;
      grains.forEach((g, i) => {
        const j = ((i * 7) % 8) / 8 - 0.45; // a spread across the wall they rest on
        g.position.set(
          simClamp(low.x * 3 + (low.y ? j * 1.2 : 0), -0.7, 0.7),
          simClamp(low.y * 3 + (low.x ? j * 1.6 : 0), -1.05, 1.05),
          (i % 3) * 0.15 - 0.15,
        );
      });
      const wp = grains[0].getWorldPosition(new T.Vector3());
      tagGrains.position.set(wp.x, wp.y - 0.95, 0);
      S.say(
        (turn < 8
          ? "Upright pot: root down, shoot up."
          : "The pot is turned, yet the root bends down and the shoot up.") +
          (zoom ? " Heavy grains sink in each cell. How that makes the signal is still studied." : ""),
      );
    };
    camera.position.set(0.4, 0.9, 12.6);
    S.orbit.target.set(0.4, 0.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    S.slider("Turn the pot", [0, 180, 90, 15], "°", (v) => ((turn = v), redraw()));
    S.slider("Days after turning", [0, 5, 3, 0.5], "", (v) => ((days = v), redraw()));
    S.toggle("Zoom to a cell", true, (on) => ((zoom = on), redraw()));
  },
};

SIMS["flytrap-two-touches"] = {
  title: "The flytrap and two touches",
  run(S) {
    const { T, scene, camera } = S,
      OPEN = 42, // how wide each lobe opens (degrees)
      FORGET = 20, // seconds until the trap forgets a touch
      HINGE = [-2.2, 0.3, 0],
      lobe = (low) => {
        const g = new T.Group(),
          tooth = (a) => {
            const t = (a * Math.PI) / 180,
              c = lifeMesh(T, new T.ConeGeometry(0.06, 0.4, 6), lifeMat(T, 0x6fbf4a), [
                1.6 + 1.6 * Math.cos(t),
                low ? 0.2 : -0.2,
                1.2 * Math.sin(t),
              ]);
            c.rotation.x = low ? 0 : Math.PI;
            return c;
          };
        g.add(
          n29Leaf(T, 0x78c24f, [1.6, 0, 0], [1.6, 0.05, 1.2]),
          n29Leaf(T, 0xd8584a, [1.6, low ? 0.05 : -0.05, 0], [1.5, 0.02, 1.1]),
          ...[-150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150].map(tooth),
        );
        g.position.set(...HINGE);
        return g;
      },
      top = lobe(false),
      low = lobe(true),
      hairs = [
        [1.3, -0.5],
        [1.9, 0.5],
        [1.7, 0],
      ].map(([x, z]) => {
        const h = new T.Group(),
          stick = lifeMesh(T, new T.CylinderGeometry(0.035, 0.05, 0.5, 6), lifeMat(T, 0xf6f1d8), [0, 0.25, 0]),
          tip = lifeMesh(T, new T.SphereGeometry(0.09, 8, 6), lifeMat(T, 0xf6f1d8), [0, 0.52, 0]);
        h.add(stick, tip);
        h.position.set(x, 0.05, z);
        h.rotation.z = -0.3;
        low.add(h);
        return { h, tip };
      }),
      trap = new T.Group(),
      tipMark = new T.Object3D(),
      insect = new T.Group(),
      stalk = simTube(
        T,
        [
          [HINGE[0] - 0.2, HINGE[1], 0],
          [HINGE[0] - 1.0, HINGE[1] - 1.6, 0],
          [HINGE[0] - 1.6, HINGE[1] - 3.0, 0],
        ],
        0.12,
        lifeMat(T, PLANT_GREEN),
      ),
      frame = lifeMesh(
        T,
        new T.BoxGeometry(0.4, 3, 0.4),
        lifeMat(T, 0xffffff, 0.2, { depthWrite: false }),
        [4, 0.4, 0],
      ),
      fill = lifeMesh(T, new T.BoxGeometry(0.3, 1, 0.3), lifeMat(T, 0xffb020), [4, 0, 0]),
      tagHairs = life4Name(S, "Trigger hairs", [0, 0, 0]),
      tagBug = life4Name(S, "Insect", [0, 0, 0]),
      tagLobe = life4Name(S, "Trap lobe", [0, 0, 0]);
    life4Name(S, "Memory", [4, 2.35, 0]);
    life4Name(S, "Fades in 20 s", [4, -1.4, 0]);
    insect.add(
      ...[0, 0.17, 0.34].map((x, i) =>
        lifeMesh(T, new T.SphereGeometry(0.1 - i * 0.01, 10, 8), lifeMat(T, 0x3a2a20), [x, 0.12, 0]),
      ),
    );
    insect.position.set(2.4, 0.05, 0.25);
    tipMark.position.set(3.2, 0, 0);
    low.add(insect, tipMark);
    trap.add(top, low, stalk);
    trap.position.set(-0.5, 0, 0);
    trap.scale.setScalar(1.2);
    scene.add(trap, frame, fill);
    let gap = 8,
      theta = OPEN,
      glow = 0,
      run = null,
      closed = false;
    const memory = (t) => Math.max(0, 1 - t / FORGET),
      wording = () =>
        closed
          ? `Touches ${gap} s apart: the trap still remembered the first touch, so she closed. The trap does not really count: the memory just fades.`
          : `Touches ${gap} s apart: too slow. The first touch faded away, so the trap stayed open.`,
      draw = () => {
        const m = run ? memory(Math.min(run.t, gap)) : 0;
        top.rotation.z = (theta * Math.PI) / 180;
        low.rotation.z = -(theta * Math.PI) / 180;
        top.position.y = HINGE[1] + 0.07;
        low.position.y = HINGE[1] - 0.07;
        hairs.forEach(({ h, tip }) => {
          h.scale.y = 0.3 + 0.7 * (theta / OPEN);
          tip.material.color.set(glow > 0.1 ? 0xffd23f : 0xf6f1d8);
        });
        fill.scale.y = Math.max(0.01, m * 3);
        fill.position.y = 0.4 - 1.5 + (m * 3) / 2;
        scene.updateMatrixWorld();
        const at = (o) => o.getWorldPosition(new T.Vector3()),
          hp = at(hairs[2].tip),
          bp = at(insect),
          lp = at(tipMark);
        tagHairs.position.set(hp.x - 0.4, hp.y + 1.0, 0);
        tagBug.position.set(bp.x - 1.1, bp.y - 1.0, 0);
        tagLobe.position.set(lp.x + 1.3, lp.y, 0);
      },
      settle = () => {
        closed = memory(gap) > 0;
        run = { t: gap, done: true };
        theta = closed ? 0 : OPEN;
        S.say(wording());
        draw();
      },
      go = () => {
        theta = OPEN;
        closed = false;
        run = { t: 0, done: false };
        if (S.calm) return settle();
        glow = 1;
        S.say("The first touch is felt. A memory fades while the trap waits for a second touch.");
        draw();
      };
    S.slider("Seconds between touches", [1, 40, 8, 1], " s", (v) => {
      gap = v;
      settle();
    });
    S.buttons([
      ["Touch twice", go],
      ["Open again", settle],
    ]);
    S.frame((dt) => {
      glow = Math.max(0, glow - dt * 2.5);
      if (run && !run.done) {
        run.t += dt * 4;
        if (run.t >= gap) {
          run.done = true;
          closed = memory(gap) > 0;
          glow = 1;
          S.say(wording());
        }
      }
      if (run?.done) theta = closed ? Math.max(0, theta - dt * 220) : OPEN;
      draw();
    });
    camera.position.set(0.3, 5, 11.2);
    S.orbit.target.set(0.3, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

SIMS["plant-news-paths"] = {
  title: "News through plants, air and soil",
  run(S) {
    const { T, scene, camera } = S,
      XA = -3.2, // the bitten maize plant
      XB = 2.3, // her neighbour
      GROUND = -1.2,
      BITE = [XA + 1.4, 0.95, 0],
      inside = new T.Group(),
      air = new T.Group(),
      soil = new T.Group(),
      plant = (x, leaves) => {
        scene.add(
          simTube(
            T,
            [
              [x, GROUND, 0],
              [x, 0.4, 0],
              [x, 1.7, 0],
            ],
            0.1,
            lifeMat(T, PLANT_GREEN),
          ),
        );
        return leaves.map(([dx, y, tilt]) => {
          const l = n29Leaf(T, PLANT_GREEN, [x + dx * 0.9, y, 0], [1.0, 0.11, 0.3]);
          l.rotation.z = tilt;
          scene.add(l);
          return l;
        });
      },
      leavesA = plant(XA, [
        [-1, 0.3, 0.35],
        [1, 0.95, -0.35],
        [-1, 1.5, 0.3],
      ]),
      leavesB = plant(XB, [
        [-1, 0.4, 0.35],
        [1, 1.0, -0.35],
        [-1, 1.5, 0.3],
      ]),
      grass = lifeMesh(T, new T.BoxGeometry(11, 0.14, 1.2), lifeMat(T, 0x5a9a3a), [0, GROUND, 0]),
      ground = lifeMesh(T, new T.BoxGeometry(11, 1.9, 0.5), lifeMat(T, 0x6b4a2f), [0, GROUND - 1.0, -0.55]),
      cat = lifeMesh(T, new T.CapsuleGeometry(0.13, 0.55, 4, 8), lifeMat(T, 0xb6d65a), [
        BITE[0] + 0.1,
        BITE[1] + 0.2,
        0.1,
      ]),
      dots = Array.from({ length: 6 }, () =>
        lifeMesh(T, new T.SphereGeometry(0.2, 10, 8), new T.MeshBasicMaterial({ color: 0xffe14d }), [0, 0, 0.2]),
      ),
      PATHS = [
        [BITE, [XA, 0.95, 0], [XA, 1.5, 0], [XA - 0.9, 1.5, 0]],
        [BITE, [XA, 0.95, 0], [XA, GROUND, 0], [XA, -2.4, 0]],
      ],
      N = 46,
      puff = new T.InstancedMesh(new T.SphereGeometry(0.1, 8, 6), new T.MeshBasicMaterial({ color: 0xc58cff }), N),
      rnd = simRandom(29),
      seeds = Array.from({ length: N }, () => ({ u: rnd(), dy: rnd() - 0.5, ph: rnd() * 6.3 })),
      wasp = new T.Group(),
      threads = [-0.9, -0.4, 0.1, 0.5].map((bend, i) => {
        const pts = [0, 1, 2, 3, 4, 5].map((k) => [
          XA + (k * (XB - XA)) / 5,
          -2.25 + Math.sin((k / 5) * Math.PI) * bend * 0.7 - i * 0.1,
          i * 0.1 - 0.15,
        ]);
        soil.add(simTube(T, pts, 0.035, lifeMat(T, 0xf3ead0)));
        return new T.CatmullRomCurve3(pts.map((q) => new T.Vector3(...q)));
      }),
      news = threads.flatMap(() =>
        [0, 1].map(() =>
          lifeMesh(T, new T.SphereGeometry(0.1, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0, 0.2]),
        ),
      ),
      m = new T.Matrix4(),
      tagIn = life4Name(S, "Inside signal", [XA - 1.5, 0.0, 0]),
      tagSmell = life4Name(S, "Smell", [0, -0.1, 0]),
      tagWasp = life4Name(S, "Wasp", [0, 0, 0]),
      tagNear = life4Name(S, "Neighbour", [XB + 2.0, 0.3, 0]);
    life4Name(S, "Caterpillar", [XA - 0.8, 2.5, 0]);
    const tagFungus = life4Name(S, "Fungus news?", [(XA + XB) / 2, -1.55, 0]);
    for (const x of [XA, XB]) {
      for (const dx of [-0.5, 0, 0.5])
        scene.add(
          simTube(
            T,
            [
              [x, GROUND, 0],
              [x + dx * 0.6, -1.9, 0],
              [x + dx, -2.5, 0],
            ],
            0.05,
            lifeMat(T, PLANT_ROOT),
          ),
        );
    }
    wasp.add(
      n29Leaf(T, 0xe08a1e, [0, 0, 0], [0.32, 0.17, 0.17]),
      n29Leaf(T, 0xffffff, [0, 0.2, 0.1], [0.2, 0.03, 0.12]),
    );
    air.add(puff, wasp);
    scene.add(grass, ground, cat, inside, air, soil, ...dots, ...news);
    let p = 0.7,
      mode = 0,
      t = 0;
    const along = (path, s) => {
        const seg = (path.length - 1) * simClamp(s),
          i = Math.min(path.length - 2, Math.floor(seg)),
          k = seg - i;
        return path[i].map((v, j) => simMix(v, path[i + 1][j], k));
      },
      tint = (leaf, k, to) => leaf.material.color.copy(n29Mix(T, PLANT_GREEN, to, k)),
      show = () => {
        const s1 = simSpan(p, 0.02, 0.3),
          reach = 7.2 * simSpan(p, 0.15, 0.8),
          s3 = simSpan(p, 0.1, 0.95),
          w = simEase(p, 0.55, 0.95);
        inside.visible = mode < 2;
        air.visible = mode === 0 || mode === 2;
        soil.visible = mode === 0 || mode === 3;
        news.forEach((n) => (n.visible = soil.visible && s3 > 0));
        tagFungus.visible = soil.visible;
        tagIn.visible = inside.visible;
        tagSmell.visible = tagWasp.visible = tagNear.visible = air.visible;
        dots.forEach((d, i) => {
          d.visible = inside.visible && s1 > 0 && s1 < 1.01;
          d.position.set(...along(PATHS[i % 2], s1 * (1 - Math.floor(i / 2) * 0.12)));
        });
        leavesA.forEach((l, i) => tint(l, simSpan(s1, [0.9, 0.2, 0.9][i] - 0.2, [0.9, 0.2, 0.9][i]), 0xd8c030));
        leavesB.forEach((l) => tint(l, simSpan(p, 0.6, 0.8), 0x2fb59a));
        seeds.forEach((q, i) => {
          const x = XA + 0.5 + q.u * reach;
          m.makeTranslation(x, 1.3 + q.u * 0.9 + q.dy * 0.7 + Math.sin(q.ph + t * 1.5) * 0.12, 0.2);
          m.scale(new T.Vector3(1, 1, 1).multiplyScalar(reach > 0.1 ? 1 : 0));
          puff.setMatrixAt(i, m);
        });
        puff.instanceMatrix.needsUpdate = true;
        wasp.position.set(simMix(4.8, XA + 2.1, w), simMix(3.0, 1.5, w) + Math.sin(t * 3) * 0.05, 0.2);
        wasp.visible = air.visible && p > 0.5;
        tagWasp.visible = wasp.visible && tagWasp.visible;
        tagWasp.position.set(wasp.position.x + 0.2, wasp.position.y + 0.6, 0);
        tagSmell.position.x = XA + 0.5 + reach * 0.5;
        tagSmell.visible = air.visible && reach > 1.5;
        tagNear.visible = air.visible && reach > 4;
        news.forEach((n, i) => n.position.copy(threads[i >> 1].getPoint(simClamp(s3 * (1 - (i % 2) * 0.35)))));
        S.say(
          [
            p < 0.04
              ? "A caterpillar bites a maize leaf. Slide time forward to follow the news."
              : p < 0.35
                ? "First a signal runs inside her body to her other leaves."
                : p < 0.7
                  ? "Then her leaves let out a smell. A neighbour smells it and gets ready."
                  : "A small wasp follows the smell to the caterpillar. Fungus threads may carry news too; scientists debate that.",
            "A signal runs through the plant's own cells, from the bitten leaf to her other leaves.",
            "Her leaves let out a smell. A neighbour smells it and gets ready, and a small wasp comes for the caterpillar. Time is squeezed here.",
            "Fungus threads join roots underground. Do plants really pass news this way? Scientists still debate it.",
          ][mode],
        );
      };
    n29Choice(S, ["All", "Inside", "Air", "Fungus"], 0, (i) => ((mode = i), show()));
    S.slider("Time after the bite", [0, 100, 70, 1], "", (v) => ((p = v / 100), show()));
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      show();
    });
    camera.position.set(-0.3, 0.8, 10.5);
    S.orbit.target.set(-0.3, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 19;
    life4Lift(S);
  },
};

// how much a shoot has grown (1 = a normal 20 minutes) after t minutes, by what happens to it
const N29_GROWTH = [
  (t) => t / 20, // a normal day
  (t) => (t * 1.8) / 20, // warm
  (t) => (t * 0.35) / 20, // cold
  (t) => (t - Math.min(Math.max(t - 6, 0), 3) * 0.9) / 20, // a touch at minute 6 slows growth for 3 minutes
];
SIMS["bose-growth-lever"] = {
  title: "Bose's growth magnifier",
  run(S) {
    const { T, scene, camera } = S,
      F = [-5.6, -0.6], // the lever's pivot
      LONG = 5.4,
      GX = -0.2, // the graph's left edge, bottom, width and height
      GY = -0.6,
      GW = 6,
      GH = 3.4,
      m = 0.25, // how far the shoot's tip rises in a normal 20 minutes (drawn large; the real rise is tiny)
      sheet = simSheet(T, GW, GH, 480, true),
      arm = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 10), lifeMat(T, 0xe8d9b0)),
      shoot = n29TubeMesh(T, scene, PLANT_GREEN),
      leaf = n29Leaf(T, PLANT_GREEN, [0, 0, 0], [0.45, 0.07, 0.2]),
      pen = lifeMesh(T, new T.SphereGeometry(0.14, 10, 8), lifeMat(T, 0xff7a3d), [0, 0, 0.1]),
      tagShoot = life4Name(S, "Shoot", [0, 0, 0]),
      tagGrow = life4Name(S, "Tiny growth", [0, 0, 0]),
      tagLever = life4Name(S, "Lever", [0, 0, 0]),
      tagPen = life4Name(S, "Pen", [0, 0, 0]),
      tagOff = life4Name(S, "Off the paper!", [GX + GW / 2, GY + GH - 0.3, 0]),
      tagTouch = life4Name(S, "Touched", [0, GY + 0.35, 0]);
    sheet.mesh.position.set(GX + GW / 2, GY + GH / 2, 0);
    life4Name(S, "Growth", [GX + 0.8, GY + GH + 0.35, 0]);
    life4Name(S, "Time", [GX + GW - 0.7, GY - 0.35, 0]);
    scene.add(
      sheet.mesh,
      arm,
      leaf,
      pen,
      lifeMesh(T, new T.BoxGeometry(2.2, 0.5, 1), lifeMat(T, 0x7a5233), [-4.4, -2.15, 0]),
      lifeMesh(T, new T.CylinderGeometry(0.16, 0.2, 0.7, 12), lifeMat(T, 0x888fa0), [F[0], F[1] - 0.35, 0]),
    );
    let ratio = 6,
      minutes = 14,
      cond = 0;
    const rise = (t) => ratio * m * N29_GROWTH[cond](t),
      draw = () => {
        const g = sheet.g,
          now = rise(minutes);
        g.clearRect(0, 0, sheet.W, sheet.H);
        g.fillStyle = "rgba(8,14,32,.92)";
        g.fillRect(0, 0, sheet.W, sheet.H);
        g.strokeStyle = "rgba(255,255,255,.18)";
        g.lineWidth = 2;
        for (let i = 1; i < 5; i++) {
          g.beginPath();
          g.moveTo(0, (sheet.H * i) / 5);
          g.lineTo(sheet.W, (sheet.H * i) / 5);
          g.moveTo((sheet.W * i) / 5, 0);
          g.lineTo((sheet.W * i) / 5, sheet.H);
          g.stroke();
        }
        g.strokeStyle = "#ffe14d";
        g.lineWidth = 6;
        g.lineJoin = "round";
        g.beginPath();
        for (let k = 0; k <= 60; k++) {
          const t = (minutes * k) / 60,
            x = (t / 20) * sheet.W,
            y = sheet.H - (Math.min(rise(t), GH) / GH) * sheet.H;
          k ? g.lineTo(x, y) : g.moveTo(x, y);
        }
        g.stroke();
        sheet.done();
        // the lever lies from the pivot to the pen; the shoot pushes it up near the pivot
        const e = [F[0] + LONG, F[1] + Math.min(now, GH + 0.3)],
          c = [F[0] + LONG / ratio, F[1] + Math.min(now, GH + 0.3) / ratio];
        simLay(T, arm, new T.Vector3(F[0], F[1], 0), new T.Vector3(...e, 0));
        pen.position.set(...e, 0.1);
        n29Tube(
          T,
          shoot,
          [
            [c[0], -1.9, 0],
            [c[0], (-1.9 + c[1]) / 2, 0],
            [c[0], c[1] - 0.05, 0],
          ],
          0.1,
        );
        leaf.position.set(c[0] + 0.3, (-1.9 + c[1]) / 2 - 0.1, 0);
        tagShoot.position.set(c[0] - 1.0, -1.35, 0);
        tagGrow.position.set(c[0] + 1.5, c[1] - 0.8, 0);
        tagLever.position.set(F[0] + 2.7, F[1] + (e[1] - F[1]) * 0.5 + 0.7, 0);
        tagPen.position.set(e[0] - 0.9, e[1] - 0.7, 0);
        tagOff.visible = now > GH;
        tagTouch.visible = cond === 3 && minutes > 6;
        tagTouch.position.x = GX + (6 / 20) * GW + 0.5;
        S.say(
          [
            "Normal days: a steady climb, so steady growth.",
            "Warm: a steeper climb, so faster growth.",
            "Cold: a slow, flat climb.",
            "A touch at minute 6: the climb flattens for a while, then goes on.",
          ][cond] + " J. C. Bose and his instrument makers built a far bigger magnifier.",
        );
      };
    n29Choice(S, ["Normal", "Warm", "Cold", "Touch"], 0, (i) => ((cond = i), draw()));
    S.slider("Lever ratio", [2, 12, 6, 1], "×", (v) => ((ratio = v), draw()));
    S.slider("Minutes watched", [1, 20, 14, 1], "", (v) => ((minutes = v), draw()));
    camera.position.set(-0.4, 0.3, 12.8);
    S.orbit.target.set(-0.4, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 15;
    life4Lift(S);
  },
};

SIMS["tendril-coils"] = {
  title: "A tendril finds the pole",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.3, // the pole's radius
      C = [-R, 0.1, 0], // where the tendril first touches the pole
      stem = simTube(
        T,
        [
          [-5, -2.1, 0],
          [-5.1, -1.0, 0],
          [-4.9, 0, 0],
        ],
        0.11,
        lifeMat(T, PLANT_GREEN),
      ),
      pole = lifeMesh(T, new T.CylinderGeometry(R, R, 5.2, 16), lifeMat(T, 0xb08655), [0, 0.5, 0]),
      tendril = n29TubeMesh(T, scene, 0x7ee081),
      near = simArrow(S, 0xffe14d, 0.05),
      far = simArrow(S, 0xff9d3d, 0.05),
      tagNear = life4Name(S, "Touched side", [-2.9, 1.15, 0]),
      tagFar = life4Name(S, "Far side", [-2.9, 2.0, 0]),
      tagPole = life4Name(S, "Pole", [0, 3.35, 0]);
    life4Name(S, "Tendril", [-3.1, -0.65, 0]);
    scene.add(stem, pole, n29Leaf(T, PLANT_GREEN, [-4.3, -0.7, 0], [0.7, 0.1, 0.3]));
    let hours = 14,
      hasPole = true,
      showGrowth = true;
    const draw = () => {
      const k = hasPole ? simEase(hours, 0, 24) : 0,
        turns = 4 * k,
        pts = [[-4.9, 0, 0], [-3.6, 0.7, 0], [-2, 0.45, 0], [-1, 0.2, 0], C];
      if (hasPole && turns > 0.05)
        for (let a = 0.4; a <= turns * 2 * Math.PI; a += 0.4)
          pts.push([-(R + 0.06) * Math.cos(a), C[1] + (0.34 * a) / (2 * Math.PI), (R + 0.06) * Math.sin(a)]);
      else pts.push([-R + 0.15, 0.02, 0.25]); // a tendril with nothing to touch only curls a little at its tip
      n29Tube(T, tendril, pts, 0.055);
      pole.visible = tagPole.visible = hasPole;
      near.set(-R - 0.55, 0.5, 0, 0, 0.45, 0);
      far.set(-R - 1.1, 0.5, 0, 0, 1.0, 0);
      near.g.visible = far.g.visible = tagNear.visible = tagFar.visible = showGrowth && hasPole && hours > 2;
      S.say(
        !hasPole
          ? "With no pole to touch, the tendril does not coil. It only waves a little."
          : hours < 1
            ? "The tendril has just touched the pole. Slide time forward."
            : "The touched side grows less and the far side grows more, so the tendril bends round and holds on.",
      );
    };
    S.slider("Hours since the touch", [0, 24, 14, 1], "", (v) => ((hours = v), draw()));
    S.toggle("Pole there", true, (on) => ((hasPole = on), draw()));
    S.toggle("Show growth", true, (on) => ((showGrowth = on), draw()));
    camera.position.set(-1.2, 0.6, 9.8);
    S.orbit.target.set(-1.2, 0.4, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 15;
    life4Lift(S);
  },
};

SIMS["flower-becomes-fruit"] = {
  title: "A flower becomes a fruit",
  run(S) {
    const { T, scene, camera } = S,
      B = -1.9, // where the flower's base sits
      cutPlane = new T.Plane(new T.Vector3(0, 0, -1), 0), // takes the front half of the fruit away
      podMat = lifeMat(T, 0x78b94a, 1, { side: T.DoubleSide }),
      pod = new T.Mesh(new T.BufferGeometry(), podMat),
      face = new T.Mesh(new T.BufferGeometry(), lifeMat(T, 0xe6f2b8, 1, { side: T.DoubleSide })),
      calyx = new T.Group(),
      style = lifeMesh(T, new T.CylinderGeometry(0.035, 0.05, 1, 8), lifeMat(T, 0xf29bb4), [0, 0, 0]),
      stigma = lifeMesh(T, new T.SphereGeometry(0.1, 10, 8), lifeMat(T, 0xe0457b), [0, 0, 0]),
      pollen = [0, 1, 2].map((i) =>
        lifeMesh(T, new T.SphereGeometry(0.05, 8, 6), lifeMat(T, 0xffd84a), [(i - 1) * 0.07, 0, 0.1]),
      ),
      petals = Array.from({ length: 5 }, (_, i) => {
        const a = (i / 5) * Math.PI * 2,
          petal = lifeMesh(
            T,
            new T.SphereGeometry(1, 16, 10),
            lifeMat(T, 0xfff0b0, 1, { transparent: true }),
            [0, 0, 0],
            [0.6, 0.95, 0.12],
          );
        petal.userData.a = a;
        return petal;
      }),
      seeds = Array.from({ length: 12 }, (_, i) =>
        lifeMesh(T, new T.SphereGeometry(0.09, 8, 6), lifeMat(T, 0xf4f1d4), [i % 2 ? 0.1 : -0.1, 0, 0]),
      ),
      anthers = Array.from({ length: 5 }, () =>
        lifeMesh(T, new T.SphereGeometry(0.1, 8, 6), lifeMat(T, 0xffc928), [0, 0, 0]),
      ),
      tagStamens = life4Name(S, "Stamens", [1.9, B + 0.3, 0]),
      tagPetal = life4Name(S, "Petals", [1.5, B + 1.0, 0]),
      tagPollen = life4Name(S, "Pollen lands", [-1.7, 0, 0]),
      tagFruit = life4Name(S, "Ovary", [1.7, 0, 0]),
      tagDry = life4Name(S, "Dried tip", [-1.5, 0, 0]),
      tagSeeds = life4Name(S, "Seeds", [-1.5, 0, 0]);
    life4Name(S, "Old sepals", [-1.5, B - 0.05, 0]);
    for (let i = 0; i < 5; i++) {
      const sepal = lifeMesh(T, new T.ConeGeometry(0.1, 0.55, 6), lifeMat(T, 0x4c8f35), [0, 0.2, 0]);
      sepal.position.set(Math.sin(i * 1.2566) * 0.2, 0.18, Math.cos(i * 1.2566) * 0.2);
      sepal.rotation.set(Math.cos(i * 1.2566) * 0.5, 0, -Math.sin(i * 1.2566) * 0.5);
      calyx.add(sepal);
    }
    calyx.position.y = B;
    scene.add(
      pod,
      face,
      calyx,
      style,
      stigma,
      ...pollen,
      ...anthers,
      ...petals,
      ...seeds,
      simTube(
        T,
        [
          [0, B, 0],
          [0.15, B - 1.0, 0],
          [0, -3.4, 0],
        ],
        0.1,
        lifeMat(T, PLANT_GREEN),
      ),
    );
    S.gl.localClippingEnabled = true;
    let day = 10,
      cut = false;
    const draw = () => {
      const grow = simEase(day, 5, 24),
        len = 0.35 + 2.9 * grow,
        rBot = 0.2 + 0.13 * grow,
        gone = simSpan(day, 6, 9),
        top = B + len,
        geo = new T.CylinderGeometry(0.09, rBot, len, 5, 1, true).translate(0, len / 2, 0);
      simReshape(pod, geo);
      pod.position.y = B;
      podMat.clippingPlanes = cut ? [cutPlane] : [];
      podMat.color.copy(n29Mix(T, 0x9ccf64, 0x4f9a3c, grow));
      // the flat cut face, as wide as the fruit
      simReshape(
        face,
        new T.BufferGeometry()
          .setAttribute(
            "position",
            new T.Float32BufferAttribute([-rBot, 0, 0, rBot, 0, 0, 0.09, len, 0, -0.09, len, 0], 3),
          )
          .setIndex([0, 1, 2, 0, 2, 3]),
      );
      face.position.y = B;
      face.visible = cut;
      const s = (1 - 0.7 * simEase(day, 3, 8)) * (day < 6 ? 1.1 : 1);
      style.scale.y = s;
      style.position.set(0, top + s / 2, 0);
      stigma.position.set(0, top + s, 0);
      style.material.color.copy(n29Mix(T, 0xf29bb4, 0x6b4a2f, simSpan(day, 6, 14)));
      stigma.material.color.copy(n29Mix(T, 0xe0457b, 0x3a2a20, simSpan(day, 6, 14)));
      pollen.forEach((p, i) => {
        p.visible = day >= 3 && day < 9;
        p.position.set((i - 1) * 0.08, top + s + 0.1, 0.05);
      });
      anthers.forEach((an, i) => {
        an.visible = day < 7;
        an.position.set(Math.sin(i * 1.2566) * 0.2, top + 0.45 + (i % 2) * 0.1, Math.cos(i * 1.2566) * 0.2);
      });
      tagStamens.position.y = top + 0.35;
      tagStamens.visible = day < 7;
      petals.forEach((p) => {
        const a = p.userData.a;
        p.visible = day < 9;
        p.material.opacity = 1 - gone;
        p.material.color.copy(n29Mix(T, 0xfff0b0, 0xa07040, simSpan(day, 4, 7)));
        p.position.set(
          Math.sin(a) * (0.85 + gone * 0.8),
          B + 0.6 - gone * 1.8 - simSpan(day, 4, 6) * 0.15,
          Math.cos(a) * (0.85 + gone * 0.8),
        );
        p.rotation.set(Math.cos(a) * 1.0, 0, -Math.sin(a) * 1.0);
      });
      seeds.forEach((sd, i) => {
        sd.visible = cut && grow > 0.1 && i < Math.ceil(12 * grow);
        sd.position.y = B + 0.15 + (i / 12) * (len - 0.3);
        sd.position.z = -0.03;
        sd.material.color.copy(n29Mix(T, 0xf4f1d4, 0x6e8a3a, grow));
      });
      tagPetal.position.set(1.9, B + 2.0, 0);
      tagPetal.visible = day < 6;
      tagPollen.position.set(-1.7, top + s, 0);
      tagPollen.visible = day >= 3 && day < 9;
      tagFruit.userData.set(day < 8 ? "Ovary" : "Fruit");
      tagFruit.position.set(1.8, B + len * 0.5 - 0.2, 0);
      tagDry.position.set(-1.4, top + s * 0.6, 0);
      tagDry.visible = day >= 9;
      tagSeeds.position.set(-1.5, B + len * 0.5, 0);
      tagSeeds.visible = cut && grow > 0.1;
      S.say(
        day < 3
          ? "An okra flower opens. The ovary waits at its base."
          : day < 6
            ? "Pollen has landed on the sticky tip. The flower's work is nearly done."
            : day < 9
              ? "The petals fall. The ovary starts to swell."
              : cut
                ? "Cut open: the seeds grew from tiny eggs in the ovary. The calyx and dried tip are still on the fruit."
                : "The ovary has grown into the okra fruit. The old calyx and dried tip are still on it.",
      );
    };
    S.slider("Days", [0, 24, 14, 1], "", (v) => ((day = v), draw()));
    S.toggle("Cut open", false, (on) => ((cut = on), draw()));
    camera.position.set(0, 0.3, 9.2);
    S.orbit.target.set(0, -0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

SIMS["ripe-in-a-bag"] = {
  title: "Ripe in a bag",
  run(S) {
    const { T, scene, camera } = S,
      N = 70, // puffs of ethylene gas
      BAG = [1.9, 1.3, 1.0], // half the bag's width, height and depth
      HOME = [-0.1, -0.1, 0], // the bag's middle
      bag = new T.Group(),
      skin = lifeMesh(
        T,
        new T.BoxGeometry(BAG[0] * 2, BAG[1] * 2, BAG[2] * 2),
        lifeMat(T, 0xdfeaff, 0.16, { depthWrite: false }),
        HOME,
      ),
      lid = lifeMesh(T, new T.ConeGeometry(0.9, 0.7, 12), lifeMat(T, 0xdfeaff, 0.3, { depthWrite: false }), [
        HOME[0],
        HOME[1] + BAG[1] + 0.35,
        0,
      ]),
      knot = lifeMesh(T, new T.TorusGeometry(0.2, 0.06, 8, 14), lifeMat(T, 0xe8554a), [
        HOME[0],
        HOME[1] + BAG[1] + 0.65,
        0,
      ]),
      fridge = lifeMesh(T, new T.BoxGeometry(6.6, 4.6, 3), lifeMat(T, 0x8fd0ff, 0.12, { depthWrite: false }), HOME),
      mangoMat = lifeMat(T, 0x5b9a3a),
      mango = lifeMesh(T, new T.SphereGeometry(0.62, 20, 14), mangoMat, [-0.85, -0.55, 0], [1, 0.85, 0.8]),
      banana = simTube(
        T,
        [
          [0.1, -0.8, 0],
          [0.7, -1.0, 0.1],
          [1.3, -0.8, 0.1],
          [1.6, -0.2, 0],
        ],
        0.2,
        lifeMat(T, 0xf5d33a),
      ),
      puffs = new T.InstancedMesh(new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0xc58cff }), N),
      rnd = simRandom(31),
      where = Array.from({ length: N }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 6.3]),
      m = new T.Matrix4(),
      tagMango = life4Name(S, "Raw mango", [-2.0, -1.75, 0]),
      tagBanana = life4Name(S, "Ripe banana", [1.8, -1.75, 0]),
      tagGas = life4Name(S, "Ethylene gas", [0, 2.35, 0]),
      tagBag = life4Name(S, "Bag", [BAG[0] + 0.8, 0.8, 0]),
      tagCold = life4Name(S, "Fridge: cold", [-2.2, 2.65, 0]);
    banana.add(lifeMesh(T, new T.SphereGeometry(0.2, 10, 8), lifeMat(T, 0x4a3a20), [1.6, -0.2, 0]));
    bag.add(skin, lid, knot);
    scene.add(bag, fridge, mango, banana, puffs);
    let days = 3,
      closed = true,
      withBanana = true,
      cold = false,
      t = 0;
    const gas = () => (0.15 + (withBanana ? 0.85 : 0)) * (closed ? 1 : 0.12),
      draw = () => {
        const g = gas(),
          show = Math.max(closed ? 6 : 4, Math.round(N * g)),
          spread = closed ? 1 : 2.6,
          ripe = simClamp((days / 5) * (0.45 + 0.55 * g) * (cold ? 0.25 : 1));
        mangoMat.color.copy(
          ripe < 0.6 ? n29Mix(T, 0x5b9a3a, 0xf2c030, ripe / 0.6) : n29Mix(T, 0xf2c030, 0xf08a2a, (ripe - 0.6) / 0.4),
        );
        mango.scale.set(1, 0.85 - 0.02 * ripe, 0.8);
        banana.visible = tagBanana.visible = withBanana;
        lid.visible = knot.visible = closed;
        fridge.visible = tagCold.visible = cold;
        tagMango.userData.set(ripe < 0.35 ? "Raw mango" : ripe < 0.75 ? "Ripening mango" : "Ripe mango");
        tagGas.visible = show > 5;
        tagBag.visible = closed;
        for (let i = 0; i < N; i++) {
          const [x, y, z, ph] = where[i];
          m.makeTranslation(
            HOME[0] + x * BAG[0] * spread * 0.92 + Math.sin(ph + t) * 0.1,
            HOME[1] + y * BAG[1] * spread * 0.92 + Math.cos(ph + t * 0.8) * 0.1,
            z * BAG[2] * 0.9,
          );
          m.scale(new T.Vector3(1, 1, 1).multiplyScalar(i < show ? 1 : 0));
          puffs.setMatrixAt(i, m);
        }
        puffs.instanceMatrix.needsUpdate = true;
        S.say(
          (withBanana
            ? closed
              ? "Ethylene from the ripe banana stays in the bag, so the mango ripens fast."
              : "In the open the gas drifts away, so the mango ripens slowly."
            : closed
              ? "Only the mango's own small puff of gas stays in the bag."
              : "Only the mango's own small puff of gas, drifting away.") +
            (cold ? " The cold slows ripening." : " Fruit make ethylene themselves, naturally."),
        );
      };
    S.slider("Days", [0, 5, 3, 0.5], "", (v) => ((days = v), draw()));
    S.toggle("Bag shut", true, (on) => ((closed = on), draw()));
    S.toggle("Banana in", true, (on) => ((withBanana = on), draw()));
    S.toggle("Fridge", false, (on) => ((cold = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      draw();
    });
    camera.position.set(0, 0.8, 11.6);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

// fern fronds standing at the origin, each a curved stem with leaflets in pairs; `sori` are the brown spore dots under them.
// Gives { g, sori, mark } (mark is a spore dot to point a name tag at)
const n29Fern = (T, fronds) => {
  const g = new T.Group(),
    PER = 11,
    leaflets = new T.InstancedMesh(new T.SphereGeometry(1, 10, 6), lifeMat(T, 0x3f9c3a), fronds * PER * 2),
    sori = new T.InstancedMesh(new T.SphereGeometry(0.08, 6, 5), lifeMat(T, 0x7a4a22), fronds * PER * 2),
    m = new T.Matrix4(),
    mark = new T.Vector3();
  let n = 0;
  for (let f = 0; f < fronds; f++) {
    const phi = (f / fronds) * Math.PI * 2 + 0.5,
      at = (k) => [
        Math.cos(phi) * [0, 0.4, 1.1, 2.1, 2.9][k],
        [0, 1.2, 2.1, 2.3, 1.7][k],
        Math.sin(phi) * [0, 0.4, 1.1, 2.1, 2.9][k],
      ],
      curve = new T.CatmullRomCurve3([0, 1, 2, 3, 4].map((k) => new T.Vector3(...at(k)))),
      side = new T.Vector3(-Math.sin(phi), 0, Math.cos(phi));
    g.add(new T.Mesh(simPipe(T, [0, 1, 2, 3, 4].map(at), 0.04, 20), lifeMat(T, 0x2f6e2a)));
    for (let i = 0; i < PER; i++) {
      const t = 0.12 + (i / (PER - 1)) * 0.86,
        p = curve.getPoint(t),
        len = 0.6 * (1 - 0.65 * t);
      for (const sgn of [1, -1]) {
        const dir = side.clone().multiplyScalar(sgn),
          q = new T.Quaternion().setFromUnitVectors(new T.Vector3(1, 0, 0), dir),
          c = p.clone().addScaledVector(dir, len);
        leaflets.setMatrixAt(n, m.compose(c, q, new T.Vector3(len, 0.03, 0.12)));
        sori.setMatrixAt(n, m.makeTranslation(c.x, c.y - 0.05, c.z));
        if (!n) mark.set(c.x, c.y - 0.05, c.z);
        n++;
      }
    }
  }
  g.add(leaflets, sori);
  return { g, sori, mark };
};
// a heart-shaped flat body (about 2.4 wide) lying on the ground, notch towards the back
const n29Heart = (T, color) => {
  const h = new T.Shape();
  h.moveTo(0, -1.2);
  h.bezierCurveTo(-0.3, -0.8, -1.2, -0.4, -1.2, 0.35);
  h.bezierCurveTo(-1.2, 1.0, -0.4, 1.2, 0, 0.6);
  h.bezierCurveTo(0.4, 1.2, 1.2, 1.0, 1.2, 0.35);
  h.bezierCurveTo(1.2, -0.4, 0.3, -0.8, 0, -1.2);
  const mesh = new T.Mesh(new T.ExtrudeGeometry(h, { depth: 0.08, bevelEnabled: false }), lifeMat(T, color));
  mesh.rotation.x = -Math.PI / 2;
  mesh.scale.setScalar(1.5);
  return mesh;
};
SIMS["fern-two-bodies"] = {
  title: "A fern's two bodies",
  run(S) {
    const { T, scene, camera } = S,
      heart = n29Heart(T, 0x6fcf5a),
      drop = lifeMesh(
        T,
        new T.SphereGeometry(1, 20, 10),
        lifeMat(T, 0x8fd0ff, 0.35, { depthWrite: false }),
        [0, 0.12, 0.1],
        [2.1, 0.22, 1.9],
      ),
      egg = lifeMesh(T, new T.SphereGeometry(0.11, 10, 8), lifeMat(T, 0xff7aa8), [0, 0.2, -0.4]),
      baby = n29Fern(T, 1),
      grown = n29Fern(T, 5),
      spores = new T.InstancedMesh(new T.SphereGeometry(0.06, 6, 5), lifeMat(T, 0x7a4a22), 50),
      spore = lifeMesh(T, new T.SphereGeometry(0.22, 12, 10), lifeMat(T, 0x7a4a22), [0, 0.22, 0]),
      sperm = Array.from({ length: 7 }, () =>
        lifeMesh(T, new T.SphereGeometry(0.07, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0.2, 0]),
      ),
      rnd = simRandom(11),
      from = sperm.map((_, i) => [Math.cos(i * 0.9) * 1.8, Math.sin(i * 0.9) * 1.4 + 0.2, rnd()]),
      m = new T.Matrix4(),
      tagA = life4Name(S, "", [0, 0, 0]),
      tagB = life4Name(S, "", [0, 0, 0]),
      tagC = life4Name(S, "", [0, 0, 0]),
      SAY = [
        "A fern starts as a spore, as small as dust (drawn big). A spore is not a seed.",
        "The spore grows into a tiny green heart, as wide as a fingernail. Ferns have two bodies, and both are the fern.",
        "In a film of rain, sperm swim to the egg on the heart. Ferns need water for this.",
        "The egg grows into a baby fern, right on the heart.",
        "The grown fern makes spore dots under her leaves. The spores blow away and it begins again.",
      ];
    for (let i = 0; i < 50; i++) {
      const a = rnd() * 6.3,
        r = 1 + rnd() * 3.5;
      spores.setMatrixAt(i, m.makeTranslation(Math.cos(a) * r * 1.2, 0.06, Math.sin(a) * r * 0.9));
    }
    grown.g.scale.setScalar(1.05);
    baby.g.scale.setScalar(0.3);
    baby.g.position.set(0, 0.1, -0.4);
    scene.add(
      lifeMesh(T, new T.CylinderGeometry(5.2, 5.2, 0.2, 40), lifeMat(T, 0x4a3524), [0, -0.1, 0]),
      heart,
      drop,
      egg,
      baby.g,
      grown.g,
      spores,
      spore,
      ...sperm,
    );
    heart.position.y = 0.01;
    let step = 2,
      t = 0;
    const put = (tag, text, x, y, z) => {
        tag.visible = !!text;
        tag.userData.set(text || " ");
        tag.position.set(x, y, z);
      },
      draw = () => {
        const small = step === 0;
        spore.visible = small;
        spores.visible = small;
        heart.visible = step >= 1 && step <= 3;
        drop.visible = step === 2;
        egg.visible = step === 2;
        sperm.forEach((s, i) => {
          s.visible = step === 2;
          const u = (i / 7 + t * 0.12) % 1,
            [fx, fz] = from[i];
          s.position.set(simMix(fx, 0, u) + Math.sin(t * 6 + i) * 0.05, 0.22, simMix(fz, -0.4, u));
        });
        baby.g.visible = step === 3;
        grown.g.visible = step === 4;
        put(
          tagA,
          ["Spore", "Green heart", "Water drop", "Baby fern", "Fern"][step],
          step === 2 ? 2.7 : 0,
          [0.9, 1.2, 0.9, 2.2, 3.5][step],
          step === 2 ? 1.0 : step === 4 ? 0 : 0.2,
        );
        put(
          tagB,
          ["", "", "Sperm", "Green heart", "Spore dots"][step],
          step === 2 ? -2.7 : 0,
          step === 2 ? 0.9 : 0.7,
          step === 3 ? 2.6 : 2.4,
        );
        put(tagC, step === 2 ? "Egg" : "", 0.6, 1.1, -1.5);
        if (step === 4)
          tagB.position.set(grown.mark.x * 1.05 + 1.4, grown.mark.y * 1.05 + 0.45, grown.mark.z * 1.05 + 0.3);
        S.say(SAY[step]);
      };
    S.slider("Step (1 to 5)", [0, 4, 2, 1], "", (v) => ((step = v), draw()));
    S.frame((dt) => {
      if (S.calm || step !== 2) return;
      t += dt;
      draw();
    });
    camera.position.set(0, 6.4, 10);
    S.orbit.target.set(0, 0.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    life4Lift(S);
  },
};

SIMS["bad-year-field"] = {
  title: "The bad year test",
  run(S) {
    const { T, scene, camera } = S,
      YEARS = 20,
      X0 = -2.7,
      DX = 0.36,
      ROWS = [
        { name: "Annual", z: 1.4, color: 0xe8b030, good: 2.5, bad: 0.12 }, // dies after one season: many seeds, a bad year takes most of them
        { name: "Perennial", z: -1.4, color: 0x3aa05a, good: 1.25, bad: 0.7 }, // lives on through a bad year
      ],
      tileGeo = new T.BoxGeometry(DX * 0.9, 0.08, 0.6),
      stalkGeo = new T.CylinderGeometry(0.04, 0.05, 1, 6),
      topGeo = new T.SphereGeometry(1, 10, 8),
      strip = Array.from({ length: YEARS }, (_, i) =>
        lifeMesh(T, tileGeo, lifeMat(T, 0x5a9a3a), [X0 + i * DX, 0, 3.2]),
      ),
      plants = ROWS.map((r) =>
        Array.from({ length: YEARS }, (_, i) => {
          const stalk = lifeMesh(T, stalkGeo, lifeMat(T, 0x6b8f3a), [X0 + i * DX, 0, r.z]),
            top = lifeMesh(T, topGeo, lifeMat(T, r.color), [X0 + i * DX, 0, r.z]);
          return { stalk, top };
        }),
      );
    scene.add(...strip, ...plants.flat().flatMap((p) => [p.stalk, p.top]));
    life4Name(S, "Annual", [-4.3, 0.8, ROWS[0].z], 0.85);
    life4Name(S, "Perennial", [-4.3, 0.8, ROWS[1].z], 0.95);
    life4Name(S, "Good year", [-3.4, 0, 4.4]);
    life4Name(S, "Bad year", [3.4, 0, 4.4]);
    // ten years drawn as ten tiles: how many of them are bad
    const ten = Array.from({ length: 10 }, (_, i) =>
      lifeMesh(T, tileGeo, lifeMat(T, 0x5a9a3a), [-1.9 + i * 0.42, 0, 4.4]),
    );
    scene.add(...ten);
    let years = 12,
      bad = 3,
      seed = 5;
    const draw = () => {
      const rnd = simRandom(seed * 97 + 13),
        die = Array.from({ length: YEARS }, () => 1 + Math.floor(rnd() * 10)),
        pops = ROWS.map(() => [30]);
      for (let y = 0; y < YEARS; y++)
        ROWS.forEach((r, k) => {
          const p = pops[k][y] * (die[y] <= bad ? r.bad : r.good);
          pops[k].push(p < 1 ? 0 : Math.min(100, p));
        });
      ten.forEach((tile, i) => tile.material.color.set(i < 10 - bad ? 0x5a9a3a : 0x8a4a32));
      strip.forEach((tile, i) => {
        tile.visible = i < years;
        tile.material.color.set(die[i] <= bad ? 0x8a4a32 : 0x5a9a3a);
      });
      plants.forEach((row, k) =>
        row.forEach(({ stalk, top }, i) => {
          const pop = pops[k][i + 1],
            h = pop ? 0.2 + (pop / 100) * 1.4 : 0.02;
          stalk.visible = top.visible = i < years;
          stalk.scale.y = h;
          stalk.position.y = h / 2;
          top.position.y = h + 0.1;
          top.scale.setScalar(pop ? 0.12 + (pop / 100) * 0.2 : 0.01);
        }),
      );
      const [a, p] = pops.map((c) => Math.round(c[years]));
      S.say(
        `Year ${years}: ${a} annual plants and ${p} perennial plants. Dice choose the bad years, so which way does better depends on how often they come.`,
      );
    };
    S.slider("Years", [1, YEARS, 12, 1], "", (v) => ((years = v), draw()));
    S.slider("Bad years in 10", [1, 6, 3, 1], "", (v) => ((bad = v), draw()));
    S.buttons([["Roll again", () => ((seed += 1), draw())]]);
    camera.position.set(0.4, 9.4, 10.2);
    S.orbit.target.set(0.4, 0, 1.2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 17;
    life4Lift(S);
  },
};

// a clump of grass-like blades from a pot at (x, y), as tubes; `tall` is how high the tallest goes
const n29Blades = (T, scene, [x, y], color, count, tall) => {
  for (let i = 0; i < count; i++) {
    const a = (i / count) * 6.28 + 0.4,
      h = tall * (0.75 + 0.25 * Math.sin(i * 2.3)),
      out = 0.35 + 0.25 * (i % 2);
    scene.add(
      simTube(
        T,
        [
          [x, y, 0],
          [x + Math.cos(a) * out * 0.5, y + h * 0.55, Math.sin(a) * out * 0.5],
          [x + Math.cos(a) * out, y + h, Math.sin(a) * out],
        ],
        0.06,
        lifeMat(T, color),
      ),
    );
  }
};
SIMS["day-length-flowers"] = {
  title: "When do plants flower?",
  run(S) {
    const { T, scene, camera } = S,
      PLANTS = [
        { name: "Rice", x: -3.5, flowers: (day, flash) => day <= 12.5 && !flash }, // flowers when the nights are long
        { name: "Wheat", x: 3.5, flowers: (day) => day >= 13.5 }, // flowers when the nights are short
      ],
      BASE = -1.7,
      sheet = simSheet(T, 3, 3, 256, true),
      riceHead = new T.Group(),
      wheatHead = new T.Group(),
      heads = [riceHead, wheatHead],
      tags = PLANTS.map((p) => life4Name(S, p.name, [p.x, BASE - 0.55, 0])),
      tagFlash = life4Name(S, "Light flash", [0, 2.75, 0]);
    sheet.mesh.position.set(0, 1.1, 0);
    scene.add(sheet.mesh);
    life4Name(S, "Day", [0, 0.55, 0]);
    life4Name(S, "Night", [0, 1.7, 0]);
    for (const p of PLANTS) {
      scene.add(lifeMesh(T, new T.CylinderGeometry(0.9, 0.7, 0.7, 16), lifeMat(T, 0xb5651d), [p.x, BASE - 0.35, 0]));
      n29Blades(T, scene, [p.x, BASE], PLANT_GREEN, 6, 2.3);
    }
    // rice: a drooping panicle of grains; wheat: an upright ear with whiskers
    riceHead.add(
      simTube(
        T,
        [
          [0, 0, 0],
          [0.25, 0.5, 0],
          [0.8, 0.5, 0],
          [1.0, 0],
          [1.05, -0.3, 0],
        ],
        0.045,
        lifeMat(T, 0xcdb55a),
      ),
    );
    for (let i = 0; i < 9; i++)
      riceHead.add(
        lifeMesh(
          T,
          new T.SphereGeometry(0.1, 8, 6),
          lifeMat(T, 0xf2d57a),
          [0.45 + i * 0.07, 0.42 - (i % 3) * 0.12 - i * 0.05, 0.06 * (i % 2)],
          [0.7, 1.4, 0.7],
        ),
      );
    wheatHead.add(
      simTube(
        T,
        [
          [0, 0, 0],
          [0, 0.5, 0],
        ],
        0.04,
        lifeMat(T, 0xcdb55a),
      ),
    );
    for (let i = 0; i < 8; i++) {
      for (const s of [-1, 1]) {
        wheatHead.add(
          lifeMesh(
            T,
            new T.SphereGeometry(0.1, 8, 6),
            lifeMat(T, 0xe6c76a),
            [s * 0.1, 0.5 + i * 0.14, 0.03],
            [0.7, 1.2, 0.7],
          ),
        );
        const whisker = lifeMesh(T, new T.ConeGeometry(0.015, 0.5, 4), lifeMat(T, 0xd8b85a), [
          s * 0.2,
          0.7 + i * 0.14,
          0.03,
        ]);
        whisker.rotation.z = -s * 0.3;
        wheatHead.add(whisker);
      }
    }
    riceHead.position.set(PLANTS[0].x - 0.3, BASE + 2.1, 0);
    wheatHead.position.set(PLANTS[1].x, BASE + 1.85, 0);
    scene.add(riceHead, wheatHead);
    let day = 10,
      flash = false;
    const drawClock = () => {
      const g = sheet.g,
        c = sheet.W / 2,
        r = c - 6,
        night = ((24 - day) / 24) * Math.PI * 2,
        at = (a) => a - Math.PI / 2; // 0 is midnight at the top
      g.clearRect(0, 0, sheet.W, sheet.H);
      g.beginPath();
      g.arc(c, c, r, 0, 7);
      g.fillStyle = "#ffd54a";
      g.fill();
      g.beginPath();
      g.moveTo(c, c);
      g.arc(c, c, r, at(-night / 2), at(night / 2));
      g.closePath();
      g.fillStyle = "#1b2a66";
      g.fill();
      if (flash) {
        g.beginPath();
        g.moveTo(c, c);
        g.arc(c, c, r, at(-0.12), at(0.12));
        g.closePath();
        g.fillStyle = "#fffbe0";
        g.fill();
      }
      g.lineWidth = 6;
      g.strokeStyle = "#e8f4ff";
      g.beginPath();
      g.arc(c, c, r, 0, 7);
      g.stroke();
      sheet.done();
    };
    const draw = () => {
      drawClock();
      PLANTS.forEach((p, i) => {
        const on = p.flowers(day, flash);
        heads[i].visible = on;
        tags[i].userData.set(`${p.name}: ${on ? "flowers" : "leaves"}`);
      });
      tagFlash.visible = flash;
      S.say(
        flash
          ? "A flash of light in the night cuts it in two. Rice reads that as a short night, so she makes no flowers: she measures the night."
          : day <= 12.5
            ? `${day} hours of day: long nights. Rice (a short-day plant) flowers.`
            : day >= 13.5
              ? `${day} hours of day: short nights. Wheat (a long-day plant) flowers.`
              : `${day} hours of day: neither plant flowers yet. Real plants differ; these numbers are examples.`,
      );
    };
    S.slider("Hours of daylight", [8, 16, 10, 0.5], " h", (v) => ((day = v), draw()));
    S.toggle("Flash at night", false, (on) => ((flash = on), draw()));
    camera.position.set(0, 0.8, 11.6);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

SIMS["train-window"] = {
  title: "The train beside you",
  run(S) {
    const { T, scene, camera } = S,
      CAR = 5.6, // one train car and its gap
      PILLAR = 3.2,
      dark = lifeMat(T, 0x3a4152),
      cars = new T.Group(),
      pillars = new T.Group(),
      bar = (y) => {
        const b = lifeMesh(
          T,
          new T.BoxGeometry(1, 0.4, 0.3),
          new T.MeshBasicMaterial({ color: y > 4.2 ? 0x6ec8ff : 0xffb23f }),
          [-3.6, y, 0],
        );
        scene.add(b);
        return b;
      },
      eyes = bar(4.6),
      ears = bar(3.95),
      arrowOther = simArrow(S, 0xffe14d, 0.09),
      arrowMine = simArrow(S, 0x7ee081, 0.09),
      tagPillar = life4Name(S, "Platform", [4.3, 3.3, -4]);
    for (let i = 0; i < 6; i++) {
      const car = new T.Group();
      car.add(
        lifeMesh(T, new T.BoxGeometry(4.8, 2.6, 0.8), lifeMat(T, 0x3a6ea5), [0, 0, 0]),
        lifeMesh(T, new T.BoxGeometry(4.8, 0.3, 0.82), lifeMat(T, 0xf0e6c8), [0, -0.55, 0]),
      );
      for (let k = 0; k < 4; k++)
        car.add(
          lifeMesh(T, new T.BoxGeometry(0.8, 0.8, 0.05), new T.MeshBasicMaterial({ color: 0xffe9a0 }), [
            -1.7 + k * 1.13,
            0.4,
            0.42,
          ]),
        );
      car.position.x = (i - 2.5) * CAR;
      cars.add(car);
    }
    for (let i = 0; i < 10; i++)
      pillars.add(lifeMesh(T, new T.BoxGeometry(0.35, 6, 0.35), lifeMat(T, 0xc9b79c), [(i - 4.5) * PILLAR, 1.5, -4]));
    // the window frame of my own train, close to me
    scene.add(
      cars,
      pillars,
      lifeMesh(T, new T.BoxGeometry(9, 0.7, 0.5), dark, [0, 1.55, 6]),
      lifeMesh(T, new T.BoxGeometry(9, 0.7, 0.5), dark, [0, -1.2, 6]),
      lifeMesh(T, new T.BoxGeometry(0.8, 3.2, 0.5), dark, [-4.1, 0.2, 6]),
      lifeMesh(T, new T.BoxGeometry(0.8, 3.2, 0.5), dark, [4.1, 0.2, 6]),
    );
    life4Name(S, "My train: window", [0, -1.95, 6], 0.3);
    life4Name(S, "Other train", [-2.2, 2.0, 0]);
    life4Name(S, "Eyes: moving?", [-6.2, 4.6, 0]);
    life4Name(S, "Ears: moving?", [-6.2, 3.95, 0]);
    let mode = 0, // 0: the other train moves, 1: my train moves
      speed = 5,
      shown = false,
      clock = 0;
    const draw = () => {
      const v = speed * 0.5;
      cars.position.x = -((v * clock) % CAR);
      pillars.position.x = mode === 1 ? -((v * clock) % PILLAR) : 0;
      pillars.visible = tagPillar.visible = shown;
      const eyesSay = shown ? (mode === 1 ? speed / 10 : 0) : speed / 10,
        earsSay = mode === 1 && speed > 0 ? 0.3 : 0;
      eyes.scale.x = Math.max(0.01, eyesSay * 5);
      eyes.position.x = -3.6 + (eyes.scale.x * 1) / 2;
      ears.scale.x = Math.max(0.01, earsSay * 5);
      ears.position.x = -3.6 + (ears.scale.x * 1) / 2;
      arrowOther.set(1.6, 1.9, 0, mode === 0 ? -speed * 0.2 : 0, 0, 0);
      arrowMine.set(-1.6, 2.35, 6, mode === 1 ? speed * 0.2 : 0, 0, 0);
      S.say(
        shown
          ? mode === 1
            ? "Now the platform slides past too, so your eyes and ears agree: your train is moving."
            : "The platform stays still. Your eyes see it, so you know your own train is not moving."
          : mode === 1
            ? "Your train moves. Your ears feel a small push, but your eyes see only the other train slide."
            : "The other train moves, but your eyes cannot tell whose. Your ears feel no push. The brain must decide.",
      );
    };
    n29Choice(S, ["Other train moves", "My train moves"], 0, (i) => ((mode = i), draw()));
    S.slider("Speed", [0, 10, 5, 1], "", (v) => ((speed = v), draw()));
    S.toggle("Show platform", false, (on) => ((shown = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
    camera.position.set(0, 1.3, 15);
    S.orbit.target.set(0, 1.6, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
  },
};

SIMS["viper-heat-eye"] = {
  title: "A pit viper's heat eye",
  run(S) {
    const { T, scene, camera } = S,
      sheet = simSheet(T, 6, 2.7, 480, true),
      HEAD = [-3.2, -1.25, 0.5],
      snake = simTube(
        T,
        [[-5.4, -1.9, 0.8], [-4.6, -1.7, 0.2], [-4.0, -1.9, 0.8], [-3.6, -1.5, 0.5], HEAD],
        0.2,
        lifeMat(T, 0x6a7a3a),
      ),
      head = n29Leaf(T, 0x6a7a3a, HEAD, [0.55, 0.28, 0.3]),
      pits = [0.17, -0.17].map((z) =>
        lifeMesh(T, new T.SphereGeometry(0.07, 8, 6), new T.MeshBasicMaterial({ color: 0xff8a3d }), [
          HEAD[0] + 0.3,
          HEAD[1] + 0.05,
          HEAD[2] + z,
        ]),
      ),
      mouse = new T.Group(),
      cloth = lifeMesh(T, new T.BoxGeometry(1.2, 0.9, 0.9), lifeMat(T, 0x8aa0c8), [0, -1.45, 0.5]),
      tagMouse = life4Name(S, "Mouse", [0, -0.65, 0.5]),
      tagCloth = life4Name(S, "Cloth", [0, -0.65, 0.5]);
    mouse.add(
      n29Leaf(T, 0xb9a48a, [0, 0, 0], [0.4, 0.22, 0.22]),
      n29Leaf(T, 0xb9a48a, [0.36, 0.05, 0], [0.18, 0.13, 0.13]),
      n29Leaf(T, 0xd9a0a0, [0.3, 0.22, 0.1], [0.08, 0.1, 0.03]),
      simTube(
        T,
        [
          [-0.35, 0, 0],
          [-0.8, -0.1, 0.1],
          [-1.2, 0.05, 0],
        ],
        0.025,
        lifeMat(T, 0xd9a0a0),
      ),
    );
    sheet.mesh.position.set(0, 1.6, 0);
    scene.add(
      sheet.mesh,
      snake,
      head,
      ...pits,
      mouse,
      cloth,
      lifeMesh(T, new T.BoxGeometry(14, 0.3, 4), lifeMat(T, 0x2a2f3a), [0, -2.25, 0]),
    );
    life4Name(S, "Pit viper", [-4.6, -0.55, 0.8]);
    life4Name(S, "Heat pit", [-2.3, -0.5, 1.4]);
    life4Name(S, "What the pit senses", [0, 3.4, 0.2]);
    life4Name(S, "Made-up colours", [2.1, 0.45, 0.2]);
    let warm = 36,
      far = 4,
      covered = false;
    const ramp = (w) =>
        w < 0.15 ? "#1a2358" : w < 0.4 ? "#6a2a8a" : w < 0.65 ? "#d83a4a" : w < 0.85 ? "#ff9a2a" : "#fff08a",
      draw = () => {
        const g = sheet.g,
          w = covered ? 0.08 : simClamp((warm - 20) / 18),
          size = 135 / far, // the farther the mouse, the smaller and fainter
          mx = 90 + far * 38;
        g.clearRect(0, 0, sheet.W, sheet.H);
        const bg = g.createLinearGradient(0, 0, 0, sheet.H);
        bg.addColorStop(0, "#161b4a");
        bg.addColorStop(1, "#2a1f5e");
        g.fillStyle = bg;
        g.fillRect(0, 0, sheet.W, sheet.H);
        // a rock that is still a little warm from the day
        const rock = g.createRadialGradient(130, 190, 4, 130, 190, 90);
        rock.addColorStop(0, "rgba(214,58,74,.45)");
        rock.addColorStop(1, "rgba(214,58,74,0)");
        g.fillStyle = rock;
        g.fillRect(0, 0, sheet.W, sheet.H);
        const blob = g.createRadialGradient(mx, 120, 2, mx, 120, size);
        blob.addColorStop(0, ramp(w));
        blob.addColorStop(0.45, ramp(w * 0.7));
        blob.addColorStop(1, "rgba(26,35,88,0)");
        g.fillStyle = blob;
        g.fillRect(0, 0, sheet.W, sheet.H);
        sheet.done();
        mouse.position.set(-1.6 + far * 0.9, -1.5, 0.5);
        cloth.position.x = mouse.position.x;
        cloth.visible = tagCloth.visible = covered;
        tagMouse.visible = !covered;
        tagMouse.position.set(mouse.position.x, -0.7, 0.5);
        tagCloth.position.set(mouse.position.x, -0.7, 0.5);
        S.say(
          covered
            ? "The cloth hides the mouse's heat, so the pits sense only a cool blob. Heat colours here are made up."
            : warm < 25
              ? "A cold mouse hardly differs from the night, so the pits can barely find him."
              : "The warm mouse shows as a bright shape against the cool night. Heat is not a colour; these colours are made up.",
        );
      };
    S.slider("Mouse warmth", [20, 38, 36, 1], "°C", (v) => ((warm = v), draw()));
    S.slider("Mouse distance", [2, 6, 4, 0.5], "", (v) => ((far = v), draw()));
    S.toggle("Cloth over mouse", false, (on) => ((covered = on), draw()));
    camera.position.set(0, 1.0, 11);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
  },
};

SIMS["bird-magnetic-compass"] = {
  title: "A compass in a bird",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.3,
      LAT = 0.45, // about 26° north: Nagaland, where Amur falcons rest on their way to Africa
      LON = 0.3,
      LEARNED = (255 * Math.PI) / 180, // the angle from north the bird keeps (west-south-west)
      Y = new T.Vector3(0, 1, 0),
      P = new T.Vector3(Math.cos(LAT) * Math.sin(LON), Math.sin(LAT), Math.cos(LAT) * Math.cos(LON)),
      globe = new T.Mesh(
        new T.SphereGeometry(R, 48, 32),
        new T.MeshStandardMaterial({
          roughness: 0.8,
          map: simSkin(T, 512, 256, (g) => {
            g.fillStyle = "#2b6aa8";
            g.fillRect(0, 0, 512, 256);
            g.strokeStyle = "rgba(255,255,255,.28)";
            g.lineWidth = 2;
            for (let i = 0; i <= 12; i++) {
              g.beginPath();
              g.moveTo((i * 512) / 12, 0);
              g.lineTo((i * 512) / 12, 256);
              g.stroke();
            }
            for (let i = 1; i < 6; i++) {
              g.beginPath();
              g.moveTo(0, (i * 256) / 6);
              g.lineTo(512, (i * 256) / 6);
              g.stroke();
            }
          }),
        }),
      ),
      field = new T.Group(),
      route = n29TubeMesh(T, scene, 0xffe14d),
      bird = new T.Group(),
      trueArrow = simArrow(S, 0xffffff, 0.05),
      fieldArrow = simArrow(S, 0xff5a5a, 0.05),
      eye = lifeMesh(
        T,
        new T.SphereGeometry(0.07, 8, 6),
        new T.MeshBasicMaterial({ color: 0x8ff4ff }),
        [0.08, 0.1, 0.3],
      ),
      beak = lifeMesh(
        T,
        new T.SphereGeometry(0.07, 8, 6),
        new T.MeshBasicMaterial({ color: 0xff9d3d }),
        [0, 0.02, 0.5],
      ),
      tagBird = life4Name(S, "Bird, drawn big", [0, 0, 0]),
      tagTrue = life4Name(S, "True north", [0, 0, 0]),
      tagField = life4Name(S, "Field north", [0, 0, 0]),
      tagGuess = life4Name(S, "Guess", [0, 0, 0]);
    life4Name(S, "India", [P.x * R + 1.0, P.y * R - 1.0, P.z * R + 0.5]);
    // dipole field lines: r = L cos²(latitude), turned with the magnet
    for (let k = 0; k < 8; k++) {
      const az = (k / 8) * Math.PI * 2,
        pts = [];
      for (let lat = -1.2; lat <= 1.2; lat += 0.1) {
        const r = R * 1.9 * Math.cos(lat) ** 2;
        if (r > R * 1.03)
          pts.push([r * Math.cos(lat) * Math.cos(az), r * Math.sin(lat), r * Math.cos(lat) * Math.sin(az)]);
      }
      field.add(simTube(T, pts, 0.025, new T.MeshBasicMaterial({ color: 0xc58cff })));
    }
    bird.add(
      n29Leaf(T, 0xd8d8e0, [0, 0, 0], [0.14, 0.12, 0.3]),
      n29Leaf(T, 0xd8d8e0, [0, 0.05, 0.3], [0.09, 0.09, 0.09]),
      n29Leaf(T, 0xb0b0bc, [0.28, 0, 0], [0.3, 0.025, 0.14]),
      n29Leaf(T, 0xb0b0bc, [-0.28, 0, 0], [0.3, 0.025, 0.14]),
      eye,
      beak,
    );
    scene.add(
      globe,
      field,
      bird,
      lifeMesh(
        T,
        new T.SphereGeometry(0.06, 8, 6),
        new T.MeshBasicMaterial({ color: 0xff3b3b }),
        P.clone().multiplyScalar(R),
      ),
    );
    let tau = 40,
      guess = 0,
      fly = 0, // how far along the route the bird is (0 to 0.7)
      flying = false;
    const tangent = (v) => v.clone().addScaledVector(P, -v.dot(P)).normalize(),
      draw = () => {
        const a = (tau * Math.PI) / 180,
          mag = new T.Vector3(Math.sin(a), Math.cos(a), 0),
          ng = tangent(Y),
          nm = tangent(mag),
          em = new T.Vector3().crossVectors(nm, P).normalize(),
          eg = new T.Vector3().crossVectors(ng, P).normalize(),
          h = nm.clone().multiplyScalar(Math.cos(LEARNED)).addScaledVector(em, Math.sin(LEARNED)),
          at = (s) => P.clone().multiplyScalar(Math.cos(s)).addScaledVector(h, Math.sin(s)),
          close = ng.angleTo(nm) < 0.25;
        field.rotation.z = -a;
        n29Tube(
          T,
          route,
          Array.from({ length: 16 }, (_, i) =>
            at(i * 0.05)
              .multiplyScalar(R + 0.03)
              .toArray(),
          ),
          0.035,
        );
        const pos = at(fly).multiplyScalar(R + 0.14),
          fwd = h.clone().multiplyScalar(Math.cos(fly)).addScaledVector(P, -Math.sin(fly)),
          up = pos.clone().normalize();
        bird.position.copy(pos);
        bird.quaternion.setFromRotationMatrix(
          new T.Matrix4().makeBasis(new T.Vector3().crossVectors(up, fwd).normalize(), up, fwd),
        );
        bird.scale.setScalar(1.2);
        const base = P.clone().multiplyScalar(R + 0.2);
        fieldArrow.set(
          ...base.clone().addScaledVector(eg, 0.14).toArray(),
          ...nm.clone().multiplyScalar(0.9).toArray(),
        );
        trueArrow.set(
          ...base.clone().addScaledVector(eg, -0.14).toArray(),
          ...ng.clone().multiplyScalar(0.9).toArray(),
        );
        const tip = (d, o) => base.clone().addScaledVector(d, 1.3).addScaledVector(eg, o);
        tagField.userData.set(close ? "North (both)" : "Field north");
        tagField.position.copy(tip(nm, close ? 0 : 0.2)).x += close ? 0 : tau >= 0 ? 0.8 : -0.8;
        tagTrue.visible = !close;
        tagTrue.position.copy(tip(ng, -0.2)).x += tau >= 0 ? -0.8 : 0.8;
        tagBird.position.set(pos.x - 1.7, pos.y - 0.9, pos.z + 0.5);
        eye.visible = guess === 1;
        beak.visible = guess === 2;
        tagGuess.visible = guess > 0;
        tagGuess.userData.set(guess === 1 ? "Guess: eye" : "Guess: beak");
        tagGuess.position.set(pos.x + 1.6, pos.y + 0.1, pos.z + 0.5);
        S.say(
          guess === 1
            ? "Guess 1: a chemical change in the bird's eye reacts to the field. Nobody has found the sensor yet."
            : guess === 2
              ? "Guess 2: tiny iron bits in the beak feel the field. Nobody has found the sensor yet."
              : Math.abs(tau) < 3
                ? "The real Earth: field north and true north match, so the bird heads west-south-west to Africa."
                : "The magnet is turned, so field north moved and the bird's path turns with it.",
        );
      };
    S.slider("Turn the magnet", [-90, 90, 40, 5], "°", (v) => ((tau = v), draw()));
    n29Choice(S, ["No guess", "Eye", "Beak"], 0, (i) => ((guess = i), draw()));
    S.buttons([
      [
        "Fly or go back",
        () => {
          flying = !flying;
          if (S.calm) (fly = flying ? 0.7 : 0), draw();
        },
      ],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      const goal = flying ? 0.7 : 0;
      if (fly !== goal) (fly = fly < goal ? Math.min(goal, fly + dt * 0.2) : Math.max(goal, fly - dt * 0.4)), draw();
    });
    camera.position.set(0.3, 3.6, 9.8);
    S.orbit.target.set(0.3, 0.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
  },
};

SIMS["bee-ultraviolet"] = {
  title: "A bee sees a light we cannot",
  run(S) {
    const { T, scene, camera } = S,
      guides = [],
      bee = new T.Group(),
      tagMark = life4Name(S, "Landing mark", [0, -2.15, 0.3]),
      eye = lifeMesh(T, new T.CircleGeometry(0.62, 24), lifeMat(T, 0x4a2a14), [0, 0, 0.12]);
    for (let i = 0; i < 10; i++) {
      const a = (i / 10) * Math.PI * 2,
        spot = new T.Group(),
        petal = n29Leaf(T, 0xffd23f, [0.95, 0, 0], [0.8, 0.3, 0.04]),
        guide = n29Leaf(T, 0x5a1f8a, [0.62, 0, 0.05], [0.42, 0.2, 0.04]);
      guide.material.transparent = true;
      guides.push(guide);
      spot.add(petal, guide);
      spot.rotation.z = a;
      scene.add(spot);
    }
    bee.add(
      n29Leaf(T, 0xf2b705, [0, 0, 0], [0.4, 0.22, 0.22]),
      n29Leaf(T, 0x2a2a2a, [0.05, 0, 0], [0.1, 0.23, 0.23]),
      n29Leaf(T, 0x9fd6f2, [0, 0.25, 0.12], [0.2, 0.28, 0.03]),
      n29Leaf(T, 0x9fd6f2, [0.15, 0.25, 0.12], [0.2, 0.26, 0.03]),
    );
    bee.position.set(3.0, 1.5, 0.3);
    scene.add(eye, bee);
    life4Name(S, "Flower", [-2.6, 1.7, 0]);
    life4Name(S, "Honeybee", [3.2, 0.7, 0.3]);
    life4Name(S, "Different, not better", [0, 3.2, 0]);
    S.slider("Show ultraviolet", [0, 100, 60, 5], "%", (v) => {
      guides.forEach((g) => (g.material.opacity = v / 100));
      eye.material.color.set(n29Mix(T, 0x4a2a14, 0x1c0a3a, v / 100));
      tagMark.visible = v > 20;
      S.say(
        v < 20
          ? "This is the flower as we see it: plain yellow."
          : "A honeybee also sees ultraviolet, a light we cannot. Many flowers have a landing mark in it; we paint it here.",
      );
    });
    camera.position.set(0, 0.4, 8.8);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
  },
};

SIMS["bat-echo-call"] = {
  title: "A bat listens to echoes",
  run(S) {
    const { T, scene, camera } = S,
      BAT = -4,
      arc = (color, facing) => {
        const m = new T.Mesh(
          new T.RingGeometry(0.93, 1, 24, 1, facing ? Math.PI - 0.8 : -0.8, 1.6),
          new T.MeshBasicMaterial({ color, side: T.DoubleSide, transparent: true }),
        );
        scene.add(m);
        return m;
      },
      calls = [0, 1].map(() => arc(0x6ec8ff, false)),
      echoes = [0, 1].map(() => arc(0xffb23f, true)),
      bat = new T.Group(),
      moth = new T.Group(),
      tagEcho = life4Name(S, "", [BAT + 1.2, 2.3, 0]);
    bat.add(
      n29Leaf(T, 0x3a3340, [0, 0, 0], [0.4, 0.25, 0.25]),
      n29Leaf(T, 0x3a3340, [0.35, 0.1, 0], [0.2, 0.17, 0.17]),
      lifeMesh(T, new T.ConeGeometry(0.1, 0.4, 4), lifeMat(T, 0x3a3340), [0.35, 0.4, 0.05]),
      lifeMesh(T, new T.ConeGeometry(0.1, 0.4, 4), lifeMat(T, 0x3a3340), [0.45, 0.4, -0.05]),
      n29Leaf(T, 0x4a4352, [-0.1, 0.3, 0], [0.2, 0.7, 0.03]),
      n29Leaf(T, 0x4a4352, [-0.1, -0.3, 0], [0.2, 0.5, 0.03]),
    );
    bat.position.set(BAT, 0, 0);
    bat.scale.setScalar(1.4);
    moth.scale.setScalar(1.4);
    moth.add(
      n29Leaf(T, 0xcdbb9a, [0, 0, 0], [0.18, 0.1, 0.1]),
      n29Leaf(T, 0xe8dcc2, [0, 0.3, 0], [0.22, 0.35, 0.03]),
      n29Leaf(T, 0xe8dcc2, [0, -0.3, 0], [0.22, 0.35, 0.03]),
    );
    scene.add(bat, moth);
    life4Name(S, "Bat", [BAT, -1.0, 0]);
    life4Name(S, "Big ears", [BAT - 0.5, 1.15, 0]);
    const tagMoth = life4Name(S, "Moth", [0, -1.0, 0]),
      tagCall = life4Name(S, "Call", [0, 0, 0]),
      tagBack = life4Name(S, "Echo back", [0, 0, 0]);
    let metres = 3,
      t = 0;
    const show = () => {
      const D = metres * 1.5, // the moth's distance in the scene
        mothX = BAT + 0.5 + D,
        k = S.calm ? 0.5 : (t * 0.4) % 1, // where the sound is in its trip: out for the first half, back for the second
        place = (ring, centre, r) => {
          ring.visible = r > 0.1;
          ring.position.set(centre, 0, 0);
          ring.scale.set(r, r, 1);
          ring.material.opacity = simClamp(1.2 - r / (D + 0.6));
        };
      moth.position.set(mothX, 0, 0);
      tagMoth.position.set(mothX, -1.0, 0);
      calls.forEach((c, i) =>
        place(c, BAT + 0.4, S.calm ? 0.35 * D + i * 0.4 * D : k < 0.5 ? (k * 2 - i * 0.25) * D : 0),
      );
      echoes.forEach((e, i) =>
        place(e, mothX, S.calm ? 0.2 * D + i * 0.3 * D : k >= 0.5 ? ((k - 0.5) * 2 - i * 0.25) * D : 0),
      );
      tagCall.position.set(BAT + 0.4 + 0.35 * D + 0.9, 1.5, 0);
      tagBack.position.set(mothX - 0.2 * D - 0.7, -1.7, 0);
      tagEcho.userData.set(`Echo in ${Math.round((metres * 2000) / 343)} ms`);
      S.say(
        `The bat calls, the sound bounces off the moth, and she listens. The longer the wait, the farther away the moth is. Drawn slowed down.`,
      );
    };
    S.slider("Moth distance", [1, 6, 3, 0.5], " m", (v) => ((metres = v), show()));
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      show();
    });
    camera.position.set(-0.4, 0.5, 11.6);
    S.orbit.target.set(-0.4, 0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

// a plain elephant standing at the origin, facing +x, about 2.6 tall
const n29Elephant = (T) => {
  const g = new T.Group(),
    grey = lifeMat(T, 0x8a8f9c);
  g.add(
    n29Leaf(T, 0x8a8f9c, [0, 1.7, 0], [1.3, 0.85, 0.75]),
    n29Leaf(T, 0x8a8f9c, [1.35, 1.95, 0], [0.55, 0.55, 0.5]),
    n29Leaf(T, 0x7a808d, [1.15, 2.0, 0.55], [0.1, 0.65, 0.5]),
    n29Leaf(T, 0x7a808d, [1.15, 2.0, -0.55], [0.1, 0.65, 0.5]),
    simTube(
      T,
      [
        [1.8, 1.8, 0],
        [2.0, 1.0, 0],
        [1.85, 0.3, 0],
      ],
      0.17,
      grey,
    ),
  );
  for (const [x, z] of [
    [-0.8, 0.4],
    [-0.8, -0.4],
    [0.7, 0.4],
    [0.7, -0.4],
  ])
    g.add(lifeMesh(T, new T.CylinderGeometry(0.22, 0.25, 1.2, 10), grey, [x, 0.6, z]));
  return g;
};
SIMS["elephant-ground-rumble"] = {
  title: "An elephant feels the ground",
  run(S) {
    const { T, scene, camera } = S,
      NEAR = -3.8,
      near = n29Elephant(T),
      far = n29Elephant(T),
      rings = [0, 1, 2].map(() => {
        const m = new T.Mesh(
          new T.RingGeometry(0.94, 1, 40),
          new T.MeshBasicMaterial({ color: 0xffd36b, side: T.DoubleSide, transparent: true }),
        );
        m.rotation.x = -Math.PI / 2;
        m.position.y = 0.03;
        scene.add(m);
        return m;
      }),
      feet = lifeMesh(T, new T.TorusGeometry(0.75, 0.05, 8, 24), new T.MeshBasicMaterial({ color: 0xffd36b }), [
        NEAR + 0.0,
        0.05,
        0,
      ]),
      tagFar = life4Name(S, "Far elephant", [0, 3.0, 0]);
    near.position.set(NEAR, 0, 0);
    far.scale.set(-0.8, 0.8, 0.8);
    feet.rotation.x = Math.PI / 2;
    scene.add(near, far, feet, lifeMesh(T, new T.BoxGeometry(16, 0.3, 3), lifeMat(T, 0x6b5a3a), [0, -0.15, 0]));
    life4Name(S, "Elephant", [NEAR + 0.3, 3.3, 0]);
    life4Name(S, "Feet feel it", [NEAR + 0.2, -0.7, 1.2]);
    const tagGround = life4Name(S, "Ripples in the ground", [0, -0.7, 1.2]);
    let km = 5,
      t = 0;
    const show = () => {
      const x = NEAR + 2.5 + km * 0.4, // the far elephant's place
        reach = x - NEAR;
      far.position.set(x + 1.4, 0, 0);
      tagFar.position.x = x + 0.4;
      rings.forEach((r, i) => {
        const u = S.calm ? 0.2 + i * 0.3 : (t * 0.25 + i / 3) % 1,
          rad = Math.max(0.1, u * (reach + 1));
        r.position.x = x + 0.4;
        r.scale.set(rad, 1, rad);
        r.scale.y = rad; // (a ring lies flat: its second scale is the other way across)
        r.material.opacity = simClamp(1.1 - u);
      });
      tagGround.position.x = x + 1.0;
      feet.material.color.set(0xffd36b);
      S.say(
        "A low rumble also travels through the ground. Elephants may feel it in their feet from far away. Different, not better; not to scale.",
      );
    };
    S.slider("How far away", [1, 10, 5, 1], "", (v) => ((km = v), show()));
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      show();
    });
    camera.position.set(0.6, 4.6, 12);
    S.orbit.target.set(0.6, 0.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};
