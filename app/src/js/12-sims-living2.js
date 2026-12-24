/* 3D scenes about living beings together: forests of patches, counting, food chains, pollen and seeds, a tree built of air,
   the deep sea, a flyway, germs, mould and malaria (group living2; list: app/content/3d_sims/batch01, 03, 05, 07, 08.md).
   Engine and the way a scene is written: 12-sim-engine.js. Reuses m2Many (12-sims-matter2.js), hb2Panel (12-sims-habitats2.js),
   animalGround (12-sims-animals.js), natBird (12-sims-nature2.js), mo2Person (12-sims-motion2.js) and the pieces in
   12-sims-00-shared.js. Every scene says what is drawn too big, too quick or made simpler. */

// a fish looking along +x, `len` long
const lv2Fish = (T, colour, len) => {
  const g = new T.Group(),
    body = simShape(T, new T.SphereGeometry(0.5, 16, 12), colour, [0, 0, 0]),
    tail = simShape(T, new T.ConeGeometry(0.22, 0.34, 4), colour, [-0.6, 0, 0]);
  body.scale.set(1, 0.42, 0.3);
  tail.rotation.z = -Math.PI / 2;
  tail.scale.z = 0.3;
  g.add(body, tail);
  for (const z of [0.12, -0.12]) g.add(simShape(T, new T.SphereGeometry(0.035, 8, 6), 0x111111, [0.33, 0.06, z]));
  g.scale.setScalar(len);
  return g;
};
// "1 seed", "3 seeds"
const lv2Count = (n, one, many = one + "s") => `${n} ${n === 1 ? one : many}`;

/* ---------- ecology.how-ecosystems-change: a forest of 36 patches and storms (the Patchwork Test) ---------- */
// what a patch is, by how many rounds ago a storm cleared it (3 or more: old forest again)
const LV2_PATCH = [
  { colour: 0x8a6a48, tree: 0 },
  { colour: 0xa9cf62, tree: 0.14 },
  { colour: 0x6aa84f, tree: 0.45 },
  { colour: 0x2f6b34, tree: 0.72 },
];
// the 36 patches after `rounds` rounds with `storms` storms in each: since[i] is how long ago patch i was cleared, olds the
// count of old forest after each round, hit the patches cleared in the last round
const stormPatches = (rounds, storms) => {
  const rnd = simRandom(77),
    since = Array(36).fill(3),
    olds = [36];
  let hit = [];
  for (let r = 0; r < rounds; r++) {
    hit = [];
    for (let i = 0; i < 36; i++) since[i] = Math.min(3, since[i] + 1);
    for (let s = 0; s < storms; s++) {
      const i = Math.floor(rnd() * 36);
      since[i] = 0;
      hit.push(i);
    }
    olds.push(since.filter((a) => a === 3).length);
  }
  return { since, olds, hit };
};
SIMS["sixty-storms"] = {
  title: "A forest of patches and storms",
  run(S) {
    const { T, scene, camera } = S,
      tiles = m2Many(T, new T.BoxGeometry(0.94, 0.16, 0.94), simMat(T, 0xffffff, 0.9), 36),
      trees = m2Many(T, new T.ConeGeometry(0.5, 1, 7), simMat(T, 0xffffff, 0.8), 144),
      logs = m2Many(T, new T.CylinderGeometry(0.05, 0.05, 0.62, 6), simMat(T, 0x4a2f1a, 0.9), 36),
      graph = simSheet(T, 6, 2.3, 512, true),
      panel = hb2Panel(S, 11, 3);
    let rounds = 4,
      storms = 6;
    scene.add(tiles.mesh, trees.mesh, logs.mesh, graph.mesh);
    graph.mesh.position.set(0, 1.6, -3.3);
    const plot = (olds) => {
      const { g, W, H } = graph,
        px = (r) => 50 + (r / 20) * (W - 70),
        py = (n) => H - 34 - (n / 36) * (H - 70);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.82)";
      g.fillRect(0, 0, W, H);
      g.strokeStyle = "#8fa0c0";
      g.lineWidth = 2;
      g.strokeRect(px(0), py(36), px(20) - px(0), py(0) - py(36));
      g.fillStyle = "#fff";
      g.font = "600 20px sans-serif";
      g.fillText("Old forest patches, round by round", 50, 24);
      g.fillText("36", 14, py(36) + 8);
      g.fillText("0", 26, py(0) + 4);
      g.fillText("round 20", W - 100, H - 8);
      g.strokeStyle = "#7fe08a";
      g.lineWidth = 4;
      g.beginPath();
      olds.forEach((n, r) => g[r ? "lineTo" : "moveTo"](px(r), py(n)));
      g.stroke();
      graph.done();
    };
    const draw = () => {
      const { since, olds, hit } = stormPatches(rounds, storms),
        n = [0, 0, 0, 0];
      since.forEach((a, i) => {
        const x = (i % 6) - 2.5,
          z = Math.floor(i / 6) - 2.5,
          h = LV2_PATCH[a].tree;
        n[a]++;
        tiles.put(i, [x, 0, z], 1, undefined, LV2_PATCH[a].colour);
        for (let k = 0; k < 4; k++)
          trees.put(
            i * 4 + k,
            [x + (k % 2 ? 0.22 : -0.22) + 0.05 * Math.sin(i * 3 + k), 0.08 + h / 2, z + (k < 2 ? 0.22 : -0.22)],
            h ? [0.36 + h * 0.2, h, 0.36 + h * 0.2] : 0.001,
            undefined,
            a === 1 ? 0xd4e88a : a === 2 ? 0x3f8f3a : 0x1f5226,
          );
        logs.put(i, [x, 0.13, z], a === 0 && hit.includes(i) ? 1 : 0.001, [0, i * 1.7, Math.PI / 2]);
      });
      tiles.done();
      trees.done();
      logs.done();
      plot(olds);
      panel.set([
        `Round ${rounds}: ${rounds * storms} storms so far`,
        `Bare ${n[0]} · Grass ${n[1]} · Young trees ${n[2]}`,
        `Old forest: ${n[3]} of 36`,
      ]);
      S.say(
        !rounds
          ? "Today all 36 patches are old forest. Slide the rounds. Each round is ten years, and storms clear some patches."
          : !storms
            ? "With no storms every patch grows old. Beings who need open sun or thickets lose their places."
            : `${n[3]} of 36 patches are old forest. A cleared patch is bare (brown), then grass, then young trees, and old forest again after three rounds. ${
                rounds > 3
                  ? "The old patches are not the same ones each time, yet the count stays close to the same."
                  : "Keep sliding: does the old forest keep shrinking?"
              } This is a model: real storms do not keep time.`,
      );
    };
    S.slider("Rounds", [0, 20, rounds, 1], "", (v) => ((rounds = v), draw()));
    S.slider("Storms a round", [0, 12, storms, 1], "", (v) => ((storms = v), draw()));
    S.toggle("Show the graph", false, (on) => (graph.mesh.visible = on));
    camera.position.set(0, 8.6, 6.6);
    S.orbit.target.set(0, 1.1, -0.5);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
  },
};

/* ---------- ecology.populations: mark, mix and catch again ---------- */
// how many fish each pond really holds, and the net: [x, z, how wide]. The net covers a quarter of the pond
const LV2_PONDS = [160, 90, 240],
  LV2_NET = [1.3, 0, 1.5];
SIMS["count-without-counting"] = {
  title: "Count without counting",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      [nx, nz, nr] = LV2_NET,
      fish = m2Many(T, new T.SphereGeometry(1, 10, 8), simMat(T, 0xffffff, 0.5), 240),
      ring = simShape(T, new T.TorusGeometry(nr, 0.045, 8, 48), 0xfff4c2, [nx, 0.14, nz]),
      panel = hb2Panel(S, 9, 4);
    let pond = 0,
      mix = 10,
      tries = 0,
      truth = false,
      spots = [];
    animalGround(T, scene, R + 0.5, 0x7a9a58, -0.02);
    animalGround(T, scene, R, 0x2f7fb8);
    ring.rotation.x = Math.PI / 2;
    scene.add(fish.mesh, ring);
    S.label("Net", [nx + nr + 0.1, 0.5, nz - 0.9], 0.6);
    const swim = (t) => {
      spots.forEach((f, i) =>
        fish.put(
          i,
          [f.x, f.caught ? 0.16 : 0.06, f.z],
          f.caught ? [0.17, 0.06, 0.07] : [0.14, 0.05, 0.06],
          [0, f.turn + Math.sin(t * 1.3 + i) * 0.3, 0],
          f.marked ? 0xff7a1a : 0xe4ecf0,
        ),
      );
      fish.mesh.count = spots.length;
      fish.done();
    };
    // where every fish is now, who is in the net, and what the count says
    const settle = () => {
      let n = 0,
        m = 0;
      for (const f of spots) {
        f.x = f.marked ? simMix(f.from[0], f.home[0], mix / 10) : f.home[0];
        f.z = f.marked ? simMix(f.from[1], f.home[1], mix / 10) : f.home[1];
        f.caught = Math.hypot(f.x - nx, f.z - nz) < nr;
        if (f.caught) n++, f.marked && m++;
      }
      swim(0);
      const est = m && Math.round((40 * n) / m);
      panel.set([
        "First catch: 40 fish marked",
        `Second catch: ${n} fish, ${m} marked`,
        m ? `Estimate: 40 × ${n} ÷ ${m} = ${est}` : "No marked fish: no estimate",
        ...(truth ? [`Really in the pond: ${spots.length}`] : []),
      ]);
      S.say(
        mix < 5
          ? "The marked fish (orange) have not mixed back in yet. Too many of them are in the net, so the estimate comes out too small. This way of counting needs good mixing."
          : `In the net, ${m} of ${n} fish are marked. So the 40 marked fish should be about that share of the whole pond: about ${est} fish. K. Ullas Karanth counted tigers like this at Nagarahole: each tiger's stripes are the mark, and cameras are the net.`,
      );
    };
    const fill = () => {
      const rnd = simRandom(31 + pond * 7 + tries * 13),
        inDisc = (cx, cz, r) => {
          const a = rnd() * 6.283,
            d = r * Math.sqrt(rnd());
          return [cx + Math.cos(a) * d, cz + Math.sin(a) * d];
        };
      spots = Array.from({ length: LV2_PONDS[pond] }, (_, i) => ({
        home: inDisc(0, 0, R - 0.15),
        from: inDisc(nx, nz, nr - 0.15),
        turn: rnd() * 6.283,
        marked: i < 40,
      }));
      settle();
    };
    fill();
    S.slider("Time to mix", [0, 10, mix, 1], "", (v) => ((mix = v), settle()));
    S.buttons([
      ["Catch again", () => (tries++, fill())],
      ["Another pond", () => ((pond = (pond + 1) % LV2_PONDS.length), (tries = 0), fill())],
    ]);
    S.toggle("Show the true number", false, (on) => ((truth = on), settle()));
    if (!S.calm) S.frame((dt, t) => swim(t));
    camera.position.set(0, 6.6, 5.6);
    S.orbit.target.set(0, 0, 0.2);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
  },
};

/* ---------- ecology.food-chains: a poison that stays in the body climbs the chain ---------- */
// each being in the chain: where they are, and the egg-shaped room inside the body where the specks are drawn (centre, half-widths)
const LV2_CHAIN = [
  { name: "Algae", at: [-3.5, 0.9, 0] },
  { name: "Small fish", at: [-2, 0.9, 0], c: [-2, 0.9, 0], r: [0.32, 0.12, 0.08] },
  { name: "Big fish", at: [0, 0.9, 0], c: [0, 0.9, 0], r: [0.8, 0.33, 0.22] },
  { name: "Fish eagle", at: [2.7, 0, 0], c: [2.7, 1.17, 0], r: [0.78, 0.5, 0.5] },
];
SIMS["poison-climbs"] = {
  title: "Poison climbs the food chain",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(5),
      specks = m2Many(
        T,
        new T.SphereGeometry(1, 6, 4),
        new T.MeshBasicMaterial({ color: 0xff2424, depthTest: false }),
        1200,
      ),
      // places inside a ball, to be squashed into each body
      inBall = Array.from({ length: 1000 }, () => {
        const a = rnd() * 6.283,
          y = rnd() * 2 - 1,
          d = Math.cbrt(rnd()) * 0.92,
          w = Math.sqrt(1 - y * y);
        return [Math.cos(a) * w * d, y * d, Math.sin(a) * w * d];
      }),
      algae = Array.from({ length: 6 }, (_, i) => [-3.5 + (i % 2 ? 0.2 : -0.2), 0.45 + i * 0.2, i % 3 ? 0.1 : -0.1]),
      eagle = natBird(T, { body: 0x6b4a2e, collar: 0xeee6d2, beak: 0xd8b23a, size: 1.3 }).g,
      small = lv2Fish(T, 0x9fc4d8, 0.8),
      big = lv2Fish(T, 0x5f89a8, 2),
      arrow = [0, 1, 2].map(() => simArrow(S, 0xffffff, 0.035)),
      panel = hb2Panel(S, 8.4, 3);
    let meals = 4,
      stays = true;
    specks.mesh.renderOrder = 5;
    eagle.position.set(...LV2_CHAIN[3].at);
    eagle.rotation.y = Math.PI;
    small.position.set(...LV2_CHAIN[1].at);
    big.position.set(...LV2_CHAIN[2].at);
    scene.add(specks.mesh, eagle, small, big, simRod(T, [1.9, -0.06, 0], [3.5, -0.06, 0], 0.07, simMat(T, 0x6b4a2e)));
    for (const [x, y, z] of algae) scene.add(simShape(T, new T.SphereGeometry(0.11, 12, 8), 0x4fbf5a, [x, y, z]));
    LV2_CHAIN.forEach((b, i) => S.label(b.name, [b.at[0], i === 3 ? 2.35 : 1.75, 0], 0.4));
    arrow[0].set(-3.1, 0.9, 0, 0.55, 0, 0);
    arrow[1].set(-1.5, 0.9, 0, 0.5, 0, 0);
    arrow[2].set(1.1, 0.9, 0, 0.65, 0, 0);
    const draw = () => {
      const held = stays ? [1, meals, meals * meals, meals ** 3] : [1, 1, 1, 1];
      let k = 0;
      for (const at of algae) specks.put(k++, at, 0.045);
      LV2_CHAIN.forEach(({ c, r }, i) => {
        if (!c) return;
        const size = held[i] > 300 ? 0.028 : held[i] > 40 ? 0.036 : 0.05;
        for (let j = 0; j < held[i]; j++) {
          const p = inBall[j];
          specks.put(k++, [c[0] + p[0] * r[0], c[1] + p[1] * r[1], c[2] + p[2] * r[2]], size);
        }
      });
      specks.mesh.count = k;
      specks.done();
      panel.set([
        "Specks of poison in one body",
        `Alga 1 · Small fish ${held[1]}`,
        `Big fish ${held[2]} · Eagle ${held[3]}`,
      ]);
      S.say(
        stays
          ? `Each small fish has eaten ${meals} algae, each big fish ${meals} small fish, and the eagle ${meals} big fish. The arrows point to the eater. A poison that stays in the body (the red specks) builds up at every step. DDT, a spray for insects, did this to fish-eating birds. The numbers here are an example.`
          : "Not every poison climbs. This one leaves each body again, in the pee and droppings, so nobody holds more than a speck. Only a poison that stays in the body, mostly in the fat, builds up step by step.",
      );
    };
    S.slider("Meals each has eaten", [1, 10, meals, 1], "", (v) => ((meals = v), draw()));
    S.toggle("The poison stays in the body", true, (on) => ((stays = on), draw()));
    camera.position.set(-0.3, 1.6, 8.4);
    S.orbit.target.set(-0.3, 1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
  },
};

/* ---------- seeds-and-life-cycles.pollination: one grain of pollen for each seed ---------- */
// which ovule (counted along the pod) the first, second, third… pollen tube reaches
const LV2_OVULE_ORDER = [3, 6, 0, 5, 2, 7, 1, 4];
SIMS["one-grain-one-seed"] = {
  title: "One pollen grain for each seed",
  run(S) {
    const { T, scene, camera } = S,
      pod = new T.Mesh(
        new T.SphereGeometry(1, 32, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
        simMat(T, 0x6fae4a, 0.7, { side: T.DoubleSide }),
      ),
      ovules = LV2_OVULE_ORDER.map((_, k) =>
        simShape(T, new T.SphereGeometry(1, 16, 12), 0xffffff, [-2.15 + k * 0.6, -0.3, 0]),
      ),
      grainAt = (j) => {
        const a = j * 2.4;
        return [3.3 + Math.cos(a) * 0.15, 1.14 + (j % 3) * 0.04, Math.sin(a) * 0.15];
      },
      grains = Array.from({ length: 12 }, (_, j) =>
        simShape(T, new T.SphereGeometry(0.085, 10, 8), 0xffd21f, grainAt(j)),
      ),
      // the whole path of each pollen tube: down the style, along the pod and into an ovule (or nowhere, for a late one)
      paths = grains.map((_, j) => {
        const z = (j - 5.5) * 0.014,
          k = LV2_OVULE_ORDER[j],
          end =
            k === undefined
              ? [[2.2 - (j - 8) * 0.4, -0.04, z]]
              : [
                  [-2.15 + k * 0.6 + 0.35, -0.02, z],
                  [-2.15 + k * 0.6, -0.12, 0],
                ];
        return new T.CatmullRomCurve3(
          [grainAt(j), [3.3, 0.9, z], [3.12, 0.36, z], [2.62, 0.02, z], ...end].map((p) => new T.Vector3(...p)),
        ).getPoints(40);
      }),
      tubes = grains.map(() => new T.Mesh(new T.BufferGeometry(), simMat(T, 0xfff0a8, 0.6))),
      panel = hb2Panel(S, 7.6, 2);
    let n = 5,
      time = 6;
    pod.scale.set(2.8, 0.7, 1);
    scene.add(
      pod,
      ...ovules,
      ...grains,
      ...tubes,
      simTube(
        T,
        [
          [2.66, 0, 0],
          [3.12, 0.36, 0],
          [3.3, 0.95, 0],
        ],
        0.07,
        simMat(T, 0x8fc46a, 0.7, { transparent: true, opacity: 0.55 }),
      ),
      simShape(T, new T.SphereGeometry(0.15, 16, 12), 0xd9e88a, [3.3, 1.02, 0]),
    );
    S.label("Stigma", [2.45, 1.1, 0], 0.5);
    S.label("Pollen", [3, 1.7, 0], 0.5);
    S.label("Pod, cut open", [-0.4, -0.5, 1.5], 0.5);
    const draw = () => {
      const grown = simSpan(time, 0, 3),
        swell = simEase(time, 3, 10),
        seeds = Math.min(n, 8);
      grains.forEach((g, j) => (g.visible = j < n));
      tubes.forEach((tube, j) => {
        const upTo = Math.round(grown * 40) + 1;
        tube.visible = j < n && upTo > 2;
        if (tube.visible)
          simReshape(tube, new T.TubeGeometry(new T.CatmullRomCurve3(paths[j].slice(0, upTo)), 40, 0.03, 6));
      });
      ovules.forEach((o, k) => {
        const reached = LV2_OVULE_ORDER.indexOf(k) < n && grown === 1;
        o.scale.setScalar(reached ? simMix(0.13, 0.29, swell) : simMix(0.13, 0.08, swell));
        o.material.color.set(reached ? 0xdff0b0 : 0xf3ead2).lerp(new T.Color(reached ? 0x57b045 : 0x9a8a6a), swell);
      });
      panel.set([
        `Pollen grains: ${n}`,
        grown < 1 ? "Tubes are growing…" : `Seeds: ${seeds} · Empty places: ${8 - seeds}`,
      ]);
      S.say(
        !n
          ? "No pollen landed. Not one of the eight ovules (seeds-to-be) can grow into a seed, and the pod will drop."
          : grown < 1
            ? "Each pollen grain grows one thin tube, down the stalk and into the pod. Each tube heads for one ovule (a seed-to-be)."
            : `${lv2Count(n, "grain")} landed, so ${lv2Count(seeds, "ovule grows", "ovules grow")} into ${seeds === 1 ? "a seed" : "seeds"}${seeds < 8 ? ` and ${lv2Count(8 - seeds, "place stays", "places stay")} empty` : ""}. Each seed needs their own pollen grain.${n > 8 ? " The extra tubes find no ovule left." : ""} Drawn much bigger and quicker than real: a real tube is far thinner than a hair.`,
      );
    };
    S.slider("Pollen grains", [0, 12, n, 1], "", (v) => ((n = v), draw()));
    S.slider("Time", [0, 10, time, 0.5], "", (v) => ((time = v), draw()));
    camera.position.set(0.55, 4.6, 5.3);
    S.orbit.target.set(0.55, 0.3, 0);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 12;
  },
};

/* ---------- seeds-and-life-cycles.seed-dispersal: the seed shadow of one tree ---------- */
SIMS["seed-shadow"] = {
  title: "The seed shadow of a jamun tree",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(12),
      // every seed who may drop: which way, how far they fall with no carrier, where a carrier would take them, and their luck
      all = Array.from({ length: 200 }, () => ({
        a: rnd() * 6.283,
        near: 0.5 - Math.log(1 - rnd() * 0.98) * 0.75,
        far: 2.6 + rnd() * 3,
        carried: rnd() < 0.22,
        luck: rnd(),
      })),
      seeds = m2Many(T, new T.SphereGeometry(1, 8, 6), simMat(T, 0xffffff, 0.6), 200),
      shoots = m2Many(T, new T.ConeGeometry(1, 1, 6), simMat(T, 0x2f9a2f, 0.7), 200),
      ring = new T.Mesh(
        new T.RingGeometry(1.97, 2.03, 64),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.7 }),
      ),
      panel = hb2Panel(S, 11, 3);
    let n = 120,
      carriers = false,
      eaters = false;
    animalGround(T, scene, 6, 0xb9cf8a);
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = 0.02;
    scene.add(
      seeds.mesh,
      shoots.mesh,
      ring,
      simShape(T, new T.CylinderGeometry(0.16, 0.24, 3, 12), 0x6b4a2e, [0, 1.5, 0]),
      simShape(T, new T.SphereGeometry(1.5, 20, 14), 0x2f6b34, [0, 3.6, 0], { transparent: true, opacity: 0.45 }),
    );
    S.label("Near", [0, 0.1, 1.5], 0.5);
    S.label("Far", [0, 0.1, 4.6], 0.5);
    const draw = () => {
      const count = { near: 0, far: 0, nearLeft: 0, farLeft: 0 };
      all.forEach((s, i) => {
        const r = carriers && s.carried ? s.far : s.near,
          where = r < 2 ? "near" : "far",
          // seed-eaters and moulds find the thick patch under the tree: the farther out, the better a seed's chance
          left = !eaters || s.luck < simClamp((r - 1) / 2.6, 0.04, 0.9),
          at = [Math.cos(s.a) * r, 0.07, Math.sin(s.a) * r];
        if (i < n) count[where]++, left && count[where + "Left"]++;
        seeds.put(
          i,
          at,
          i >= n ? 0.001 : !eaters ? 0.085 : left ? 0.001 : 0.04,
          undefined,
          eaters ? 0x4a3420 : 0x6a2f9a,
        );
        shoots.put(i, [at[0], 0.2, at[2]], i < n && eaters && left ? [0.1, 0.4, 0.1] : 0.001);
      });
      seeds.done();
      shoots.done();
      panel.set([
        `Seeds dropped: ${n}`,
        `Near the tree: ${count.near} · Far: ${count.far}`,
        ...(eaters ? [`Left to grow: near ${count.nearLeft} · far ${count.farLeft}`] : []),
      ]);
      S.say(
        eaters
          ? `Rats, insects and moulds find the thick patch under the tree, so most seeds there are eaten (brown specks). Of the ${count.nearLeft + count.farLeft} seeds left to grow (green shoots), ${count.farLeft} lie far out. The next trees come mostly from the few seeds who went far.`
          : carriers
            ? "Birds and bats eat the fruit and drop some seeds far away. Far is not always better: a carried seed may land on rock or in water. A groundnut plant pushes their own seeds into the soil right beside them."
            : "With no carrier, most seeds (purple) land close to their parent, inside the white ring, and only a few go farther. This pattern is the tree's seed shadow.",
      );
    };
    S.slider("Seeds dropped", [10, 200, n, 10], "", (v) => ((n = v), draw()));
    S.toggle("Birds and bats carry some", false, (on) => ((carriers = on), draw()));
    S.toggle("Seed-eaters come", false, (on) => ((eaters = on), draw()));
    camera.position.set(0, 10.6, 7.6);
    S.orbit.target.set(0, 0.9, 0.5);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
  },
};

/* ---------- seeds-and-life-cycles.seeds-and-germination: how deep can a seed be sown? ---------- */
// reach: how many centimetres the shoot can climb on the seed's own food (an example: in the lesson a mustard seed fails at
// 6 cm and a chana does not). LV2_CM is one centimetre in the picture
const LV2_SOWN = [
    { name: "Mustard", x: -1.1, r: 0.09, reach: 2.5, colour: 0xe0b23a },
    { name: "Chana", x: 1.2, r: 0.2, reach: 10, colour: 0xd9b36a },
  ],
  LV2_CM = 0.34;
SIMS["how-deep"] = {
  title: "How deep can a seed be sown?",
  run(S) {
    const { T, scene, camera } = S,
      pale = 0xf4ecc0,
      plants = LV2_SOWN.map((s) => {
        const p = {
          ...s,
          seed: simShape(T, new T.SphereGeometry(s.r, 16, 12), s.colour, [s.x, 0, 0.1]),
          root: new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), simMat(T, 0xfaf6e6)),
          shoot: new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, pale)),
          stem: new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, 0x58b040)),
          leaves: [-1, 1].map((side) => {
            const leaf = simShape(T, new T.SphereGeometry(0.16, 12, 8), 0x58b040, [0, 0, 0]);
            leaf.scale.set(1, 0.25, 0.6);
            leaf.rotation.z = side * 0.5;
            return leaf;
          }),
          food: simShape(T, new T.BoxGeometry(0.12, 1, 0.06), 0xffd24a, [0, 0, 0.1]),
          tag: S.label("Food left", [0, 0, 0], 0.34),
        };
        scene.add(p.seed, p.root, p.shoot, p.stem, ...p.leaves, p.food);
        S.label(s.name, [s.x + 0.85, 0.4, 0.1], 0.5);
        return p;
      }),
      panel = hb2Panel(S, 7, 2),
      v = (x, y) => new T.Vector3(x, y, 0.1);
    let depth = 6,
      day = 8;
    scene.add(
      simShape(T, new T.BoxGeometry(5.4, 3.2, 1.2), 0x6b4a2e, [0, -1.6, -0.6]),
      simShape(T, new T.BoxGeometry(5.4, 0.07, 1.2), 0x7fb24f, [0, 0.035, -0.6]),
    );
    for (const cm of [2, 4, 6, 8]) {
      scene.add(simShape(T, new T.BoxGeometry(0.3, 0.025, 0.02), 0xffffff, [-2.55, -cm * LV2_CM, 0.02]));
      S.label(`${cm} cm`, [-2.05, -cm * LV2_CM, 0.1], 0.36);
    }
    const draw = () => {
      const state = plants.map((p) => {
        const y = -depth * LV2_CM,
          climb = Math.min(p.reach, depth, Math.max(0, day - 1)),
          up = climb >= depth,
          above = up ? Math.min(1.5, (day - 1 - depth) * 0.25) : 0,
          stuck = !up && climb === p.reach,
          left = up ? 1 - depth / p.reach : 1 - climb / p.reach,
          top = y + climb * LV2_CM;
        p.seed.position.y = y;
        p.root.visible = day > 0.5;
        simLay(T, p.root, v(p.x, y), v(p.x + 0.05, y - 0.45 * simSpan(day, 0.5, 5)));
        p.shoot.visible = climb > 0;
        p.shoot.material.color.set(stuck ? 0xb8ad8a : pale);
        simLay(T, p.shoot, v(p.x, y), v(p.x, top));
        p.stem.visible = above > 0;
        simLay(T, p.stem, v(p.x, 0), v(p.x, above));
        p.leaves.forEach((leaf, k) => {
          leaf.visible = above > 0.1;
          leaf.position.set(p.x + (k ? 0.13 : -0.13), above + 0.03, 0.1);
        });
        p.food.scale.y = Math.max(0.02, 0.7 * left);
        p.food.position.set(p.x + 0.5, y - 0.35 + 0.35 * left, 0.1);
        p.food.visible = !up || above < 0.6;
        p.tag.visible = p.food.visible;
        p.tag.position.set(p.x + 0.55, y - 0.62, 0.1);
        return day < 1 ? "taking in water" : up ? "up in the light" : stuck ? "food ran out in the dark" : "climbing";
      });
      panel.set(plants.map((p, i) => `${p.name}: ${state[i]}`));
      const lost = state.map((s) => s.startsWith("food"));
      S.say(
        day < 1
          ? "Both seeds lie in damp soil. Slide the days. The root comes out first, then the shoot climbs."
          : lost[0] && !lost[1]
            ? `At ${depth} cm the tiny mustard seed's pinch of food is used up before the shoot reaches the light. The big chana has food to spare. Under the soil a shoot is pale and lives only on the seed's food (yellow bar).`
            : depth <= LV2_SOWN[0].reach
              ? `At ${depth} cm both shoots can reach the light, and then green leaves make food from sunlight. Gardeners sow a seed about two or three times as deep as the seed is wide. The seeds are drawn bigger than real, and how far each can climb is an example.`
              : "Under the soil a shoot is pale and lives only on the food in the seed (yellow bar). A tiny seed has only a pinch of food. Keep sliding the days.",
      );
    };
    S.slider("Depth", [1, 8, depth, 1], " cm", (x) => ((depth = x), draw()));
    S.slider("Days", [0, 14, day, 1], "", (x) => ((day = x), draw()));
    camera.position.set(0, 0.1, 7);
    S.orbit.target.set(0, -0.3, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = 1.75;
  },
};

/* ---------- plants.photosynthesis: Van Helmont's willow, a tree built mostly of air ---------- */
SIMS["tree-from-air"] = {
  title: "A tree built from air and water",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(8),
      tree = new T.Group(),
      crown = [
        [0, 2.5, 0, 0.9],
        [-0.6, 2.1, 0.2, 0.7],
        [0.65, 2.15, -0.1, 0.72],
        [0.1, 3.1, 0, 0.62],
      ],
      inCrown = () => [(rnd() - 0.5) * 1.6, 2 + rnd() * 1.1, (rnd() - 0.5) * 1.2],
      // carbon dioxide drifts in from the air all round; water climbs from the soil through the trunk
      gas = lifeFlow(S, {
        color: 0xe8edf5,
        size: 0.24,
        max: 40,
        speed: 0.12,
        pathOf: () => {
          const a = rnd() * 6.283,
            up = 1.6 + rnd() * 2.6;
          return [[Math.cos(a) * 3.4, up, Math.sin(a) * 1.5], inCrown()];
        },
      }),
      water = lifeFlow(S, {
        color: 0x4fb6ff,
        size: 0.24,
        max: 24,
        speed: 0.12,
        pathOf: () => [[(rnd() - 0.5) * 0.5, -0.5, 0.3], [0, 0, 0.16], [0, 1.9, 0.16], inCrown()],
      }),
      minerals = lifeFlow(S, {
        color: 0xd9a35a,
        size: 0.2,
        max: 4,
        speed: 0.12,
        pathOf: () => [[(rnd() - 0.5) * 0.5, -0.5, 0.3], [0, 0, 0.18], [0, 1.9, 0.18], inCrown()],
      }),
      flowsAll = [gas, water, minerals],
      tags = [
        S.label("Carbon dioxide", [0, 5.4, 0], 0.5),
        S.label("Water", [1.1, 1.5, 0.3], 0.45),
        S.label("A few minerals", [2.1, 0.75, 0.3], 0.42),
      ],
      panel = hb2Panel(S, 7.2, 3);
    let year = 2,
      flows = true;
    tree.add(simShape(T, new T.CylinderGeometry(0.09, 0.15, 2.2, 10), 0x7a5a3a, [0, 1.1, 0]));
    for (const [x, y, z, r] of crown) tree.add(simShape(T, new T.SphereGeometry(r, 18, 12), 0x79b84c, [x, y, z]));
    tree.position.y = 1;
    for (const f of flowsAll) f.obj.position.y = 1;
    scene.add(
      tree,
      simShape(T, new T.CylinderGeometry(0.95, 0.68, 1, 28), 0xb5623a, [0, 0.5, 0]),
      simShape(T, new T.CylinderGeometry(0.9, 0.9, 0.04, 28), 0x4f3520, [0, 1, 0]),
    );
    const draw = () => {
      // drawn by weight: a tree 33 times as heavy is about 3 times as tall, wide and deep
      const kg = simMix(2.3, 76.7, year / 5),
        size = Math.cbrt(kg / 76.7);
      tree.scale.setScalar(size);
      for (const f of flowsAll) {
        f.obj.scale.setScalar(size);
        f.obj.visible = flows;
      }
      tags.forEach((t) => (t.visible = flows));
      tags[0].position.y = 1 + 3.9 * size;
      panel.set(
        year === 0
          ? ["Start: tree about 2 kg", "Dry soil: about 91 kg", "Only rainwater is given"]
          : year === 5
            ? ["After 5 years:", "Tree: about 77 kg", "Soil: only about 60 g lighter"]
            : [`Year ${year}`, "He weighed only at the", "start and after 5 years"],
      );
      S.say(
        flows
          ? "A tree is built mostly from carbon dioxide, a gas in the air (white dots), joined with water (blue dots), using sunlight. The soil gives only a few minerals (brown dots), the part left as ash when wood burns. Real molecules are far too small to see."
          : year === 5
            ? "Nearly 400 years ago Jan Baptist van Helmont grew this willow in a pot. The tree gained about 75 kg and the soil lost only about 60 g. So the tree was not built from soil. He thought it was all water: nobody knew yet about the gas in the air."
            : "Van Helmont planted a small willow in a weighed pot of dry soil and gave only rainwater. Slide the years: where does all that tree come from?",
      );
    };
    S.slider("Years", [0, 5, year, 1], "", (v) => ((year = v), draw()));
    S.toggle("Show what the tree is built from", flows, (on) => ((flows = on), draw()));
    S.frame((dt, t) => flowsAll.forEach((f) => f.place(t)));
    for (const f of flowsAll) f.count(99);
    camera.position.set(0, 2.9, 7.2);
    S.orbit.target.set(0, 2.6, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
  },
};

/* ---------- habitats.water-habitats: dive down through the zones of the sea ---------- */
// the three zones, each drawn 2 high (not to scale): how deep each ends, in metres
const LV2_ZONES = [
  { name: "Sunlit zone", to: 200, colour: 0x2f9bd6, light: "bright, then fading" },
  { name: "Twilight zone", to: 1000, colour: 0x12386e, light: "a faint blue glow" },
  { name: "Dark zone", to: 4000, colour: 0x04081a, light: "none from the Sun" },
];
SIMS["dive-down"] = {
  title: "Dive down through the sea",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(21),
      flat = (w, h, colour, [x, y, z]) => {
        const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: colour }));
        return simAt(m, x, y, z);
      },
      glow = (r, colour, at) =>
        simAt(new T.Mesh(new T.SphereGeometry(r, 10, 8), new T.MeshBasicMaterial({ color: colour })), ...at),
      sub = new T.Group(),
      hull = simShape(T, new T.CapsuleGeometry(0.2, 0.45, 6, 12), 0xffc928, [0, 0, 0]),
      balloon = simShape(T, new T.SphereGeometry(1, 20, 14), 0xff5a4a, [0.75, 0.1, 0]),
      balloonTag = S.label("Air balloon", [0, 0, 0], 0.4),
      algae = m2Many(T, new T.SphereGeometry(1, 6, 4), new T.MeshBasicMaterial({ color: 0x8fe86a }), 40),
      // bits of food sinking from the sunlit water all the way down
      snow = lifeFlow(S, {
        color: 0xf3f0e2,
        size: 0.15,
        max: 46,
        speed: 0.03,
        pathOf: () => {
          const x = (rnd() - 0.5) * 7.6;
          return [
            [x, -0.6, 0.1],
            [x + 0.2, -6, 0.1],
          ];
        },
      }),
      lantern = lv2Fish(T, 0x2a3350, 0.6),
      angler = lv2Fish(T, 0x3a2620, 0.9),
      panel = hb2Panel(S, 9.2, 3);
    let step = 4;
    scene.add(flat(8, 1.2, 0xbfe3f5, [0, 0.6, -0.5]), sub, balloon, algae.mesh, lantern, angler);
    LV2_ZONES.forEach((z, i) => {
      scene.add(flat(8, 2, z.colour, [0, -1 - i * 2, -0.5]));
      S.label(z.name, [-2.6, -0.62 - i * 2, 0], 0.45);
    });
    hull.rotation.z = Math.PI / 2;
    sub.add(
      hull,
      glow(0.11, 0xcfefff, [0.2, 0.05, 0.16]),
      simShape(T, new T.BoxGeometry(0.16, 0.14, 0.1), 0xffc928, [0, 0.24, 0]),
    );
    for (let i = 0; i < 40; i++) algae.put(i, [(rnd() - 0.5) * 7.6, -0.12 - rnd() * 0.5, 0.05], 0.035 + rnd() * 0.03);
    algae.done();
    for (const [x, y, s] of [
      [-1.7, -1.45, 0.7],
      [2.4, -1.0, 0.8],
      [2.9, -1.55, 0.55],
    ])
      scene.add(simAt(lv2Fish(T, 0xdfe7ee, s), x, y, 0));
    lantern.position.set(2.3, -3.1, 0);
    for (let i = 0; i < 4; i++) lantern.add(glow(0.045, 0x9fe8ff, [-0.3 + i * 0.2, -0.17, 0.12]));
    angler.position.set(-2.3, -5.1, 0);
    angler.add(
      simRod(T, [0.25, 0.2, 0], [0.62, 0.42, 0], 0.015, simMat(T, 0x3a2620)),
      glow(0.07, 0xfff3a0, [0.64, 0.42, 0]),
    );
    S.label("Algae", [1.3, -0.5, 0], 0.4);
    S.label("Lanternfish", [2.3, -3.6, 0], 0.4);
    S.label("Anglerfish", [-2.3, -5.65, 0], 0.4);
    S.label("Sinking food", [1.9, -5.2, 0], 0.4);
    const draw = () => {
      const d = step <= 10 ? step * 20 : step <= 20 ? 200 + (step - 10) * 80 : 1000 + (step - 20) * 300,
        zone = d <= 200 ? 0 : d <= 1000 ? 1 : 2,
        y = -0.25 - (step / 30) * 5.5,
        squeeze = 1 + d / 10;
      sub.position.set(-0.4, y, 0.2);
      // air is squashed into less room as the water presses harder: half the room at 10 m, a third at 20 m
      balloon.scale.setScalar(0.34 * Math.cbrt(1 / squeeze));
      balloon.position.set(0.5, y, 0.2);
      balloonTag.position.set(1.6, y + 0.32, 0.2);
      panel.set([
        `Depth: ${d} m`,
        `Sunlight: ${d < 60 ? "bright" : LV2_ZONES[zone].light}`,
        `Squeeze: ${Math.round(squeeze)} × the air's push`,
      ]);
      S.say(
        [
          "Sunlit zone, down to about 200 m: there is enough light here for algae to make food. Almost all the food in the sea is made in this top layer. Already the water squeezes the balloon of air small.",
          "Twilight zone: only a faint blue glow is left, too dim for making food. Many animals here, such as lanternfish, make their own light.",
          "Dark zone: no sunlight, cold water and a huge squeeze. The animals here eat food that sinks from far above, or each other.",
        ][zone] + " The zones are not drawn to scale: the dark zone is really far deeper than the other two together.",
      );
    };
    S.slider("Dive (steps down)", [0, 30, step, 1], "", (v) => ((step = v), draw()));
    S.frame((dt, t) => snow.place(t));
    snow.count(99);
    camera.position.set(0, -2.4, 9.2);
    S.orbit.target.set(0, -2.4, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    S.orbit.minAzimuthAngle = -0.5;
    S.orbit.maxAzimuthAngle = 0.5;
  },
};

/* ---------- animal-behaviour.migration: a flyway is a chain of wetlands (the Stepping-Stone Flyway game) ---------- */
// where the six places lie along the picture: the start, wetlands 1 to 4 and Kerala
const LV2_STOPS = [-4, -2.4, -0.8, 0.8, 2.4, 4];
// the journey of each of the 12 birds, by the lesson's dice game: a full bird holds 2 lots of fat; a leg burns 1, a headwind
// (2 chances in 6) 1 more; at a wetland she fills up to 2, or only to 1 where the food is poor (1 chance in 6). A drained
// wetland joins two legs into one with no food between. Gives, for each bird, her legs: { from, to, fuel, cost }
const flywayLegs = (wet) => {
  const rnd = simRandom(32);
  return Array.from({ length: 12 }, () => {
    const luck = Array.from({ length: 5 }, () => ({ wind: rnd() < 1 / 3, food: rnd() < 1 / 6 ? 1 : 2 })),
      legs = [];
    let at = 0,
      fuel = 2;
    while (at < 5) {
      let to = at + 1;
      while (to < 5 && !wet[to - 1]) to++;
      const cost = to - at + (luck[at].wind ? 1 : 0);
      legs.push({ from: at, to, fuel, cost });
      if (cost > fuel) break;
      fuel = to < 5 ? Math.max(fuel - cost, luck[to - 1].food) : 0;
      at = to;
    }
    return legs;
  });
};
SIMS["fuel-stops"] = {
  title: "A flyway is a chain of wetlands",
  run(S) {
    const { T, scene, camera } = S,
      bodyGeo = new T.ConeGeometry(0.16, 0.6, 6),
      birds = m2Many(T, bodyGeo, simMat(T, 0xffffff, 0.6), 12),
      wings = m2Many(T, new T.BoxGeometry(0.2, 0.03, 0.85), simMat(T, 0xffffff, 0.6), 12),
      fat = m2Many(T, new T.BoxGeometry(1, 0.08, 0.08), new T.MeshBasicMaterial({ color: 0xffd21f }), 12),
      wet = [true, true, true, true],
      pools = wet.map((_, k) => {
        const pool = simShape(T, new T.CylinderGeometry(0.55, 0.55, 0.04, 28), 0x2f8fd0, [LV2_STOPS[k + 1], 0.03, 0]);
        scene.add(pool);
        S.label(`${k + 1}`, [LV2_STOPS[k + 1], 0.1, 1], 0.55);
        return pool;
      }),
      panel = hb2Panel(S, 10, 2);
    let trip = 2.4;
    bodyGeo.rotateZ(-Math.PI / 2);
    scene.add(
      birds.mesh,
      wings.mesh,
      fat.mesh,
      simShape(T, new T.BoxGeometry(9.6, 0.1, 3.4), 0xa9b67a, [0, -0.05, 0]),
      simShape(T, new T.CylinderGeometry(0.5, 0.5, 0.04, 6), 0xd8d2c0, [LV2_STOPS[0], 0.03, 0]),
      simShape(T, new T.CylinderGeometry(0.5, 0.5, 0.04, 6), 0x3f9a4a, [LV2_STOPS[5], 0.03, 0]),
    );
    S.label("Start, far north", [-3.6, 0.1, 1.45], 0.42);
    S.label("Kerala", [4, 0.1, 1.45], 0.5);
    const draw = () => {
      let flying = 0,
        fell = 0;
      flywayLegs(wet).forEach((legs, i) => {
        const leg = legs.find((l) => trip < l.to) || legs[legs.length - 1],
          part = simClamp((trip - leg.from) / (leg.to - leg.from)),
          // she comes down where her fat runs out
          got = Math.min(part, leg.fuel / leg.cost),
          down = leg.cost > leg.fuel && part >= got,
          left = down ? 0 : leg.fuel - leg.cost * got,
          x = simMix(LV2_STOPS[leg.from], LV2_STOPS[leg.to], got) + ((i % 4) - 1.5) * 0.3,
          y = down ? 0.08 : 0.45 + Math.sin(Math.PI * got) * (0.5 + 0.25 * (leg.to - leg.from)) + (i % 3) * 0.3,
          z = (i - 5.5) * 0.24;
        if (down) fell++;
        else flying++;
        birds.put(i, [x, y, z], 1, [0, 0, down ? 0 : 0.15], down ? 0x8a8f98 : 0xf4f6f8);
        wings.put(i, [x - 0.02, y + 0.02, z], down ? 0.6 : 1, undefined, down ? 0x8a8f98 : 0xc9d2da);
        fat.put(i, [x, y + 0.3, z], left ? [0.26 * left, 1, 1] : 0.001);
      });
      birds.done();
      wings.done();
      fat.done();
      pools.forEach((pool, k) => pool.material.color.set(wet[k] ? 0x2f8fd0 : 0x9a8468));
      const drained = wet.flatMap((w, k) => (w ? [] : [k + 1]));
      panel.set([
        drained.length ? `Drained: wetland ${drained.join(" and ")}` : "All four wetlands are full",
        trip >= 5 ? `Reached Kerala: ${flying} of 12` : `Still flying: ${flying} of 12`,
      ]);
      S.say(
        (drained.length
          ? `With wetland ${drained.join(" and ")} drained, the birds must fly a longer gap with no food on the way. ${fell ? `${fell} ran out of fat and came down short.` : "Slide the journey on."}`
          : "Each bird sets off full of fat, her fuel (yellow bar). Every leg burns some, and a headwind burns more. At each wetland she feeds and fills up again.") +
          (trip >= 5 ? ` ${flying} of 12 reached Kerala.` : "") +
          " A flyway is a chain: take out one link and fewer birds get through. This is a dice game with fixed luck; real winds and birds differ.",
      );
    };
    S.slider("Journey", [0, 5, trip, 0.1], "", (v) => ((trip = v), draw()));
    wet.forEach((_, k) => S.toggle(`Wetland ${k + 1}`, true, (on) => ((wet[k] = on), draw())));
    camera.position.set(0, 3.6, 8.4);
    S.orbit.target.set(0, 0.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
  },
};

/* ---------- microorganisms.germs: rice and dal, what a medicine leaves behind ---------- */
// the germs on a plate after `days`, by the lesson's game: each night every germ splits in two; a plate feeds only 40, so a
// bigger crowd is cut back to 40 in the same mix; then the medicine leaves one ordinary germ in ten and no tough one is touched
const dalPlate = (days, tough, medicine) => {
  let rice = 40 - tough,
    dal = tough;
  for (let d = 0; d < days; d++) {
    rice *= 2;
    dal *= 2;
    if (rice + dal > 40) {
      dal = Math.round((dal * 40) / (rice + dal));
      rice = 40 - dal;
    }
    if (medicine) rice = Math.floor(rice / 10);
  }
  return [rice, dal];
};
SIMS["rice-and-dal"] = {
  title: "Rice and dal: what the medicine leaves",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(9),
      grains = m2Many(T, new T.SphereGeometry(1, 10, 8), simMat(T, 0xffffff, 0.5), 80),
      // the 40 places on a plate, in a mixed-up order, so rice and dal lie mixed
      places = Array.from({ length: 40 }, (_, i) => {
        const r = 1.25 * Math.sqrt((i + 0.5) / 40),
          a = i * 2.39996;
        return { x: Math.cos(a) * r, z: Math.sin(a) * r, turn: rnd() * 3, order: rnd() };
      }).sort((p, q) => p.order - q.order),
      panel = hb2Panel(S, 8.4, 3);
    let days = 2,
      tough = 2,
      virus = false;
    scene.add(grains.mesh);
    for (const x of [-1.75, 1.75])
      scene.add(simShape(T, new T.CylinderGeometry(1.55, 1.3, 0.12, 40), 0x7c8aa5, [x, -0.06, 0], { metalness: 0.3 }));
    S.label("With medicine", [-1.75, 0.2, 1.95], 0.5);
    S.label("No medicine", [1.75, 0.2, 1.95], 0.5);
    const draw = () => {
      const plates = [dalPlate(days, tough, !virus), dalPlate(days, tough, false)];
      plates.forEach(([rice, dal], p) =>
        places.forEach(({ x, z, turn }, i) => {
          const isDal = i < dal,
            here = [x + (p ? 1.75 : -1.75), 0.05, z];
          if (i >= dal + rice) grains.put(p * 40 + i, here, 0.001);
          else
            grains.put(
              p * 40 + i,
              here,
              isDal ? [0.085, 0.04, 0.085] : [0.13, 0.04, 0.045],
              [0, turn, 0],
              isDal ? 0xf2a51f : 0xffffff,
            );
        }),
      );
      grains.done();
      panel.set([
        `Day ${days}`,
        ...plates.map(([rice, dal], p) => `${p ? "No medicine" : "Medicine"}: ${rice} ordinary · ${dal} tough`),
      ]);
      const [rice, dal] = plates[0];
      S.say(
        virus
          ? "These germs are viruses. An antibiotic medicine works on bacteria only, so against a virus it does nothing and both plates stay the same."
          : !days
            ? "White rice grains are ordinary germs. Yellow dal grains are germs who happen to be tough against this medicine. Each night every germ splits in two, and a plate has food for only 40. Slide the days."
            : !tough
              ? `No germ here was tough at the start, so the medicine clears the plate${rice ? " in a day or two" : ""}. On the other plate the germs stay crowded.`
              : `The medicine removes nine of every ten ordinary germs each day and does not touch the tough ones. ${
                  rice < dal
                    ? "The medicine did not make any germ tough. With the ordinary ones gone, the tough ones have all the room and food."
                    : "Keep sliding the days."
                } With no medicine the tough ones stay few, crowded out. A game: in a real body the defenders remove germs too.`,
      );
    };
    S.slider("Days", [0, 6, days, 1], "", (v) => ((days = v), draw()));
    S.slider("Tough germs at the start", [0, 4, tough, 1], "", (v) => ((tough = v), draw()));
    S.toggle("These germs are viruses", false, (on) => ((virus = on), draw()));
    camera.position.set(0, 6.3, 5.4);
    S.orbit.target.set(0, 0.5, 0.3);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 13;
  },
};

/* ---------- microorganisms.microbes-everywhere: bread mould, from one spore to a fuzzy patch ---------- */
SIMS["bread-mould"] = {
  title: "Bread mould grows from one spore",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(17),
      TOP = 0.3,
      bread = simShape(T, new T.BoxGeometry(4.2, 0.6, 4.2), 0xe2c08c, [0, 0, 0], { transparent: true }),
      // the threads, grown once as a branching net from the spot where the spore landed: each piece has its middle, the way
      // it points, how deep it lies and how far along the net it is
      pieces = [],
      threads = m2Many(T, new T.CylinderGeometry(0.018, 0.018, 0.17, 5), simMat(T, 0xffffff, 0.9), 520),
      stalkAt = Array.from({ length: 130 }, () => {
        const r = 1.75 * Math.sqrt(rnd()),
          a = rnd() * 6.283;
        return { x: Math.cos(a) * r, z: Math.sin(a) * r, r, h: 0.22 + rnd() * 0.14 };
      }),
      stalks = m2Many(T, new T.CylinderGeometry(0.008, 0.008, 1, 4), simMat(T, 0xf2f2ea, 0.9), 130),
      balls = m2Many(T, new T.SphereGeometry(0.045, 8, 6), simMat(T, 0x1c1c1c, 0.6), 130),
      // new spores drifting off on the air
      drift = lifeFlow(S, {
        color: 0x3a3a3a,
        size: 0.09,
        max: 30,
        speed: 0.07,
        pathOf: () => {
          const x = (rnd() - 0.5) * 2.4,
            z = (rnd() - 0.5) * 2.4;
          return [
            [x, TOP + 0.4, z],
            [x + 1.2 + rnd(), TOP + 2.2 + rnd(), z + (rnd() - 0.5)],
          ];
        },
      }),
      spore = simShape(T, new T.SphereGeometry(0.06, 10, 8), 0x1c1c1c, [0, TOP + 0.05, 0]),
      panel = hb2Panel(S, 7.4, 2);
    let day = 3,
      damp = 8;
    for (
      let tips = [0, 1, 2, 3, 4].map((k) => ({ x: 0, z: 0, way: k * 1.26, far: 0 }));
      tips.length && pieces.length < 520;

    ) {
      const tip = tips.shift(),
        way = tip.way + (rnd() - 0.5) * 0.7,
        x = tip.x + Math.cos(way) * 0.17,
        z = tip.z + Math.sin(way) * 0.17;
      if (tip.far > 1.75) continue;
      pieces.push({
        x: (tip.x + x) / 2,
        z: (tip.z + z) / 2,
        way,
        far: tip.far,
        y: rnd() < 0.55 ? TOP + 0.012 : TOP - rnd() * 0.45,
      });
      tips.push({ x, z, way, far: tip.far + 0.17 });
      if (rnd() < 0.42) tips.push({ x, z, way: way + (rnd() < 0.5 ? 1 : -1), far: tip.far + 0.17 });
    }
    scene.add(bread, threads.mesh, stalks.mesh, balls.mesh, spore);
    S.label("A slice of bread", [0, -0.75, 2.2], 0.45);
    const draw = () => {
      // dry bread: the spore waits. The damper the bread, the sooner the threads spread
      const speed = simSpan(damp, 2, 8),
        reach = 1.9 * simSpan(day * speed, 0.4, 5.5),
        ripe = 1.9 * simSpan(day * speed, 3, 7);
      pieces.forEach((p, i) => threads.put(i, [p.x, p.y, p.z], p.far < reach ? 1 : 0.001, [0, -p.way, Math.PI / 2]));
      stalkAt.forEach((s, i) => {
        const up = s.r < ripe;
        stalks.put(i, [s.x, TOP + s.h / 2, s.z], up ? [1, s.h, 1] : 0.001);
        balls.put(i, [s.x, TOP + s.h, s.z], up ? 1 : 0.001);
      });
      threads.done();
      stalks.done();
      balls.done();
      drift.obj.visible = ripe > 1;
      spore.visible = reach < 0.3;
      panel.set([
        `Day ${day}`,
        !speed || !reach
          ? "The spore waits"
          : ripe
            ? "Stalks carry balls of new spores"
            : "Threads spread, hard to see",
      ]);
      S.say(
        !speed
          ? "A mould spore (the black speck) has landed on dry bread. Spores float in the air of every room. On dry bread the spore only waits."
          : !reach
            ? "A mould spore (the black speck) has landed on damp bread. The spore swells with water. Slide the days."
            : !ripe
              ? "The spore sends out a thread, which branches and spreads over and through the bread, digesting as it goes. The threads are called hyphae. For two or three days you would see almost nothing."
              : "Now the mould sends up tiny stalks, each with a ball packed with new spores. The colour of a mould patch is the colour of its spores. The threads are drawn much thicker than real. Grow real mould only in a sealed bag, and never open the bag.",
      );
    };
    S.slider("Days", [0, 7, day, 0.5], "", (v) => ((day = v), draw()));
    S.slider("How damp", [0, 10, damp, 1], "", (v) => ((damp = v), draw()));
    S.toggle("See inside the bread", false, (on) => (bread.material.opacity = on ? 0.55 : 1));
    S.frame((dt, t) => drift.place(t));
    drift.count(99);
    camera.position.set(0, 4.4, 5.6);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 12;
  },
};

/* ---------- microorganisms.parasites: the journey of the malaria parasite ---------- */
// a mosquito looking along +x, drawn hugely too big
const lv2Mosquito = (T) => {
  const g = new T.Group(),
    dark = simMat(T, 0x3a3128),
    body = new T.Mesh(new T.CapsuleGeometry(0.06, 0.34, 4, 8), dark);
  body.rotation.z = Math.PI / 2 - 0.25;
  g.add(
    body,
    simShape(T, new T.SphereGeometry(0.075, 10, 8), 0x2a231c, [0.27, 0.08, 0]),
    simRod(T, [0.3, 0.06, 0], [0.5, -0.2, 0], 0.012, dark),
  );
  for (const side of [1, -1]) {
    const wing = simShape(T, new T.SphereGeometry(0.2, 10, 6), 0xdfe9f2, [-0.05, 0.16, side * 0.16], {
      transparent: true,
      opacity: 0.55,
    });
    wing.scale.set(1.2, 0.05, 0.45);
    g.add(wing);
    for (const k of [-1, 0, 1])
      g.add(simRod(T, [0.08 + k * 0.08, 0, side * 0.03], [0.1 + k * 0.2, -0.3, side * 0.2], 0.009, dark));
  }
  g.scale.setScalar(1.5);
  return g;
};
// what each step of the journey shows: where the first mosquito is, where the parasites are (a place, how wide, how many),
// and the words. `net` is what happens instead from step 3 on, when the second person sleeps under a bed net
const LV2_MALARIA = [
  {
    mozzie: [-2.75, 1.62, 0.3],
    dots: [[-2.6, 1.7, 0.3], 0.12, 6],
    say: "A female mosquito bites a person who has malaria. She needs blood to make her eggs. With the blood she takes in malaria parasites (purple dots). The mosquito is drawn far too big, and each parasite is really one cell, too small to see.",
  },
  {
    mozzie: [-1.2, 2.7, 0.3],
    dots: [[-1.25, 2.7, 0.3], 0.14, 18],
    say: "Inside her stomach the parasites grow and multiply for about one to two weeks. Then they move to her saliva (spit).",
  },
  {
    mozzie: [1.55, 1.52, 0.5],
    dots: [[1.9, 1.22, 0.5], 0.14, 10],
    say: "She bites a sleeping person. The parasites slip into the blood with her saliva.",
  },
  {
    mozzie: [0.2, 3, 0.3],
    dots: [[2.05, 1.1, 0.52], 0.2, 34],
    say: "The parasites travel to the liver and multiply there. The person feels nothing yet.",
  },
  {
    mozzie: [0.2, 3, 0.3],
    dots: [[2.2, 1.08, 0.5], 1.3, 60],
    say: "Now the parasites move into the red blood cells, multiply and burst out. Each burst brings shivering, then a high fever. A doctor's blood test finds the parasite, and medicines can cure malaria.",
  },
  {
    mozzie: [0.2, 3, 0.3],
    dots: [[2.2, 1.08, 0.5], 1.3, 60],
    say: "Another mosquito bites this person and carries parasites onward. The parasite needs both a mosquito and a person: stop either step and the journey ends.",
  },
];
SIMS["malaria-journey"] = {
  title: "The journey of the malaria parasite",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(4),
      first = mo2Person(T, 0x3f7fbf).g,
      second = mo2Person(T, 0xd9895a).g,
      head = second.children[3],
      mozzie = lv2Mosquito(T),
      next = lv2Mosquito(T),
      liver = simShape(T, new T.SphereGeometry(0.26, 14, 10), 0x7a2f22, [2.05, 1.1, 0.42]),
      net = simShape(T, new T.BoxGeometry(4.5, 1.9, 1.7), 0xffffff, [2.2, 1.7, 0], {
        transparent: true,
        opacity: 0.22,
      }),
      dots = m2Many(
        T,
        new T.SphereGeometry(0.035, 6, 4),
        new T.MeshBasicMaterial({ color: 0xc45cff, depthTest: false }),
        66,
      ),
      // places inside a ball one unit wide; in the blood the ball is squashed along the lying body
      spread = Array.from({ length: 66 }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1]),
      tags = { liver: S.label("Liver", [2.05, 0.35, 0.5], 0.45), fever: S.label("Fever", [0.3, 1.75, 0.3], 0.5) },
      panel = hb2Panel(S, 8.8, 3);
    let step = 1,
      netOn = false,
      who = false;
    first.scale.setScalar(1.25);
    first.position.set(-3.4, 0, 0);
    // the second person lies asleep on a cot, head to the left
    second.scale.setScalar(2);
    second.rotation.z = Math.PI / 2;
    second.position.set(4, 1.05, 0);
    liver.scale.set(1, 0.7, 0.5);
    dots.mesh.renderOrder = 5;
    next.rotation.y = Math.PI;
    next.position.set(3.4, 1.55, 0.5);
    scene.add(
      first,
      second,
      mozzie,
      next,
      liver,
      net,
      dots.mesh,
      simShape(T, new T.BoxGeometry(4.3, 0.12, 1.3), 0x8a6a48, [2.2, 0.68, 0]),
    );
    for (const x of [0.3, 4.1])
      for (const z of [-0.5, 0.5]) scene.add(simRod(T, [x, 0, z], [x, 0.65, z], 0.05, simMat(T, 0x6b4a2e)));
    S.label("Has malaria", [-3.4, 2.4, 0], 0.45);
    const draw = () => {
      const stopped = netOn && step >= 3,
        now = LV2_MALARIA[stopped ? 1 : step - 1],
        [at, wide, many] = stopped ? [[-0.3, 2.1, 0.6], 0.14, 18] : now.dots,
        ill = step >= 5 && !netOn;
      mozzie.position.set(...(stopped ? [-0.35, 2.1, 0.6] : now.mozzie));
      net.visible = netOn;
      next.visible = step === 6 && !netOn;
      liver.visible = step >= 4 && !netOn;
      tags.liver.visible = liver.visible;
      tags.fever.visible = ill;
      head.material.color.set(ill ? 0xe0603a : 0xc98b5a);
      spread.forEach((p, i) => {
        const inBlood = wide > 1;
        dots.put(
          i,
          i < many ? [at[0] + p[0] * wide, at[1] + p[1] * (inBlood ? 0.2 : wide), at[2] + p[2] * 0.08] : [0, -9, 0],
        );
      });
      dots.done();
      panel.set(
        who
          ? ["Ronald Ross, 1897 and 1898,", "in Secunderabad and Kolkata,", "with Mahomed Bux and others"]
          : [`Step ${step} of 6`, ...(netOn ? ["Bed net: on"] : [])],
      );
      S.say(
        stopped
          ? "The bed net stops her: she cannot reach the sleeping person, so the parasites' journey ends here and this person stays well. Emptying standing water, where her young grow, breaks the chain too."
          : now.say,
      );
    };
    S.slider("Step", [1, 6, step, 1], "", (v) => ((step = v), draw()));
    S.toggle("Bed net", false, (on) => ((netOn = on), draw()));
    S.toggle("Who found this out?", false, (on) => ((who = on), draw()));
    camera.position.set(0.2, 2.6, 8.8);
    S.orbit.target.set(0.2, 1.4, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 15;
  },
};
