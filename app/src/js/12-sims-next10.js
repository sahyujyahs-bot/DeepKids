/* 3D scenes, group "next10": germs and how illness travels, waves in water and springs, and how the solar system was born
   (lists: app/content/3d_sims/batch07.md, batch08.md, batch09.md). Engine and the way a scene is written: 12-sim-engine.js.
   Reuses the shared pieces (12-sims-00-shared.js), the name tags life4Name and life4Lift (12-sims-life4.js) and the wave
   engine (12-sims-waves.js). Everything top-level here starts with n10. */

// a slider that is also a clock: it runs by itself (perSec of its range each second) with a Pause button, or, for a child who
// asked for less motion, moves only when "Step" is tapped. Gives { set(v), cur() }
const n10Timeline = (S, label, [lo, hi, at, step], unit, perSec, fn) => {
  let cur = at,
    on = !S.calm;
  const sl = S.slider(label, [lo, hi, at, step], unit, (v) => ((cur = v), fn(v))),
    [button] = S.buttons([
      [
        S.calm ? "Step ▸" : "⏸ Pause",
        (bt) => {
          if (S.calm) return sl.set(cur >= hi - 0.001 ? lo : Math.min(hi, cur + (hi - lo) / 12));
          if (!on && cur >= hi - 0.001) cur = lo;
          on = !on;
          bt.textContent = on ? "⏸ Pause" : "▶ Play";
        },
      ],
    ]);
  S.frame((dt) => {
    if (!on || S.calm) return;
    cur = Math.min(hi, cur + perSec * dt);
    sl.set(cur);
    if (cur >= hi) {
      on = false;
      button.textContent = "▶ Play";
    }
  });
  return { set: sl.set, cur: () => cur };
};
// the camera: where it stands, what it looks at, how near and far the child may go; the picture is lifted into the top two thirds
const n10Look = (S, pos, target, near, far) => {
  S.camera.position.set(...pos);
  S.orbit.target.set(...target);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a strip of water standing in a tank, seen from the side: put(x => height of the top) draws it; bottom is the tank floor
const n10Water = (T, x0, x1, nx, bottom, half, color, opacity = 0.65, line = true) => {
  const pos = new Float32Array((nx + 1) * 9),
    idx = [],
    geo = new T.BufferGeometry();
  for (let i = 0; i < nx; i++) {
    const a = i * 3;
    idx.push(a, a + 3, a + 1, a + 1, a + 3, a + 4, a, a + 2, a + 3, a + 2, a + 5, a + 3);
  }
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setIndex(idx);
  const mesh = new T.Mesh(
    geo,
    new T.MeshStandardMaterial({
      color,
      transparent: true,
      opacity,
      roughness: 0.2,
      side: T.DoubleSide,
      depthWrite: false,
    }),
  );
  mesh.frustumCulled = false;
  // a bright line along the top, so the surface can be seen
  const edge = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xe8f6ff }));
  edge.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array((nx + 1) * 3), 3));
  edge.frustumCulled = false;
  edge.visible = line;
  mesh.add(edge);
  mesh.userData.put = (height) => {
    for (let i = 0; i <= nx; i++) {
      const x = x0 + ((x1 - x0) * i) / nx,
        y = height(x),
        b = typeof bottom === "function" ? bottom(x) : bottom;
      pos.set([x, y, half, x, y, -half, x, b, half], i * 9);
      edge.geometry.attributes.position.setXYZ(i, x, y, half + 0.01);
    }
    edge.geometry.attributes.position.needsUpdate = true;
    geo.attributes.position.needsUpdate = true;
    geo.computeVertexNormals();
  };
  return mesh;
};

// ---------- germs: glitter that travels on hands and handles ----------
const N10_SURFACES = [
  ["Door handle", -5.2],
  ["Lift button", -1.9],
  ["Tap", 1.9],
  ["Fridge", 5.2],
]; // name and place across; they all stand along the back of the flat
const N10_PEOPLE = [
  ["Ravi", -4.4, 0xe8663d],
  ["Asha", -1.5, 0x4fb0c6],
  ["Dadi", 1.5, 0xb388eb],
  ["Kabir", 4.4, 0x8bc34a],
]; // name, where he or she lives (across), colour
// who touches what, and the step of the day it happens: [person, surface, step]. Nobody is ever in the flat at the same time
const N10_TOUCHES = [
  [0, 0, 3],
  [0, 1, 7],
  [0, 2, 11],
  [1, 0, 16],
  [1, 2, 20],
  [2, 1, 25],
  [2, 3, 29],
  [3, 3, 34],
  [3, 0, 38],
];
const N10_WIPE_STEP = [13, 13, 13, 31]; // when each handle is wiped, if the child asks (after the first hands that used it)
const N10_DAY = 42;
const N10_PASS = 0.65; // how much glitter a touch passes on: it fades with every hand
// the glitter on every hand and handle after `step` steps of the day: { hand: [4], surf: [4], reached: [4 true/false] }
const n10Glitter = (step, wash, wipe) => {
  const hand = [1, 0, 0, 0],
    surf = [0, 0, 0, 0],
    reached = [true, false, false, false];
  const events = [
    ...N10_TOUCHES.map(([p, s, at]) => ({ at, p, s })),
    ...N10_WIPE_STEP.map((at, s) => ({ at, wipe: s })),
    ...(wash ? N10_PEOPLE.map((_, p) => ({ at: N10_TOUCHES.find((t) => t[0] === p)[2] - 1.5, washer: p })) : []),
  ].sort((a, b) => a.at - b.at);
  for (const e of events) {
    if (e.at > step) break;
    if (e.washer !== undefined) hand[e.washer] = 0;
    else if (e.wipe !== undefined) {
      if (wipe[e.wipe]) surf[e.wipe] = 0;
    } else {
      const h = hand[e.p],
        s = surf[e.s];
      hand[e.p] = Math.max(h, s * N10_PASS);
      surf[e.s] = Math.max(s, h * N10_PASS);
      if (hand[e.p] > 0.02) reached[e.p] = true;
    }
  }
  return { hand, surf, reached };
};
// where person p is at a step of the day: home, then to each thing he or she touches, then home (4.6 across the floor takes 3 steps)
const n10Walker = (p, step) => {
  const mine = N10_TOUCHES.filter((t) => t[0] === p),
    home = [N10_PEOPLE[p][1], 2.5],
    way = [[mine[0][2] - 3.5, home]];
  mine.forEach(([, s, at]) => way.push([at, [N10_SURFACES[s][1], -1.7]]));
  way.push([mine[mine.length - 1][2] + 3.5, home]);
  if (step <= way[0][0]) return home;
  for (let i = 1; i < way.length; i++)
    if (step <= way[i][0]) {
      const k = simEase(step, way[i - 1][0], way[i][0]),
        a = way[i - 1][1],
        b = way[i][1];
      return [simMix(a[0], b[0], k), simMix(a[1], b[1], k)];
    }
  return home;
};
SIMS["glitter-trail-flat"] = {
  title: "The glitter trail in a flat",
  run(S) {
    const { T, scene } = S;
    let wash = false,
      wipe = [false, false, false, false];
    scene.add(
      simShape(T, new T.BoxGeometry(13, 0.2, 7.6), 0xd9c9a8, [0, -0.1, 0]),
      simShape(T, new T.BoxGeometry(0.2, 0.6, 3.2), 0x8a7a66, [0, 0.2, -2.2]),
      simShape(T, new T.BoxGeometry(0.2, 0.6, 1.6), 0x8a7a66, [0, 0.2, 2.9]),
    );
    const gold = new T.MeshBasicMaterial({ color: 0xffc83d, transparent: true }),
      sparkle = (r) => new T.Mesh(new T.SphereGeometry(r, 14, 10), gold.clone()),
      pads = N10_SURFACES.map(([name, x]) => {
        const pad = simShape(T, new T.CylinderGeometry(0.5, 0.5, 0.3, 16), 0x6b7280, [x, 0.15, -3.1]),
          glow = sparkle(0.62);
        glow.position.set(x, 0.55, -3.1);
        scene.add(pad, glow);
        return { glow, tag: life4Name(S, name, [x, 1.5, -3.1], 0.5) };
      }),
      folk = N10_PEOPLE.map(([name, x, colour]) => {
        const g = new T.Group(),
          hand = sparkle(0.3);
        g.add(
          simShape(T, new T.CapsuleGeometry(0.4, 0.9, 4, 12), colour, [0, 0.9, 0]),
          simShape(T, new T.SphereGeometry(0.32, 14, 10), 0xf1c9a5, [0, 1.85, 0]),
        );
        hand.position.set(0.45, 1.0, -0.35);
        g.add(hand);
        scene.add(g);
        return { g, hand, tag: life4Name(S, name, [x, 2.7, 2.5]) };
      });
    life4Name(S, "Gold = glitter", [0, 0.2, 4.2]);
    n10Look(S, [0, 11.5, 11.5], [0, 0, 0], 8, 22);
    const draw = (t) => {
      const now = n10Glitter(Math.floor(t), wash, wipe),
        gold = (m, g) => ((m.visible = g > 0.02), (m.material.opacity = 0.35 + 0.65 * g));
      pads.forEach((p, i) => gold(p.glow, now.surf[i]));
      folk.forEach((f, i) => {
        const [x, z] = n10Walker(i, t);
        f.g.position.set(x, 0, z);
        f.g.rotation.y = z < 0 ? Math.PI : 0;
        f.tag.position.set(x, 2.7, z);
        gold(f.hand, now.hand[i]);
      });
      const hit = now.reached.filter(Boolean).length;
      S.say(
        wash
          ? "Everyone washed before touching anything, so the glitter has nowhere to go. Washing breaks the chain at the start."
          : `Glitter has reached ${hit} of 4 people, and it gets fainter with every hand. Ravi was never in the flat with ${hit > 2 ? "Dadi or Kabir" : "the others"}. Real germs multiply too.`,
      );
    };
    const time = n10Timeline(S, "Hours of the day", [0, N10_DAY, 18, 0.1], "", 2.2, draw),
      chip = (label, on, fn) => S.toggle(label, on, (v) => (fn(v), time.set(time.cur())));
    chip("Wash hands first", false, (v) => (wash = v));
    chip("Wipe the handles", false, (v) => (wipe = [v, v, v, v]));
  },
};

// ---------- germs: smoke in a room, one door or two ----------
const N10_ROOM = [4, 2.5]; // half the room across and from front to back
const N10_SMOKE = 160;
const N10_DOOR = 0.85; // half the width of a doorway
SIMS["smoke-two-doors"] = {
  title: "One door or two: smoke in a room",
  run(S) {
    const { T, scene } = S,
      rand = simRandom(7),
      puffs = waveDots(T, N10_SMOKE, 0x9aa3ad, 0.11),
      px = new Float32Array(N10_SMOKE),
      pz = new Float32Array(N10_SMOKE),
      alive = new Uint8Array(N10_SMOKE),
      panels = [-1, 1].map((side) =>
        simShape(T, new T.BoxGeometry(0.2, 1.2, N10_DOOR * 2), 0x9c6b3f, [side * N10_ROOM[0], 0.6, 0]),
      ),
      clock = waveClock(S, 1);
    let open = [true, false],
      fan = false,
      wind = 1,
      last = 0;
    scene.add(
      simShape(T, new T.BoxGeometry(N10_ROOM[0] * 2, 0.2, N10_ROOM[1] * 2), 0xe3d6b8, [0, -0.1, 0]),
      ...[-1, 1].flatMap((side) => [
        simShape(T, new T.BoxGeometry(0.2, 1.2, N10_ROOM[1] - N10_DOOR), 0x8a7a66, [
          side * N10_ROOM[0],
          0.6,
          -(N10_ROOM[1] + N10_DOOR) / 2,
        ]),
        simShape(T, new T.BoxGeometry(0.2, 1.2, N10_ROOM[1] - N10_DOOR), 0x8a7a66, [
          side * N10_ROOM[0],
          0.6,
          (N10_ROOM[1] + N10_DOOR) / 2,
        ]),
      ]),
      simShape(T, new T.BoxGeometry(N10_ROOM[0] * 2, 1.2, 0.2), 0x8a7a66, [0, 0.6, -N10_ROOM[1]]),
      simShape(T, new T.BoxGeometry(N10_ROOM[0] * 2, 1.2, 0.2), 0x8a7a66, [0, 0.6, N10_ROOM[1]]),
      puffs,
      ...panels,
    );
    const cougher = new T.Group();
    cougher.add(
      simShape(T, new T.CapsuleGeometry(0.35, 0.8, 4, 12), 0xe8663d, [0, 0.8, 0]),
      simShape(T, new T.SphereGeometry(0.3, 14, 10), 0xf1c9a5, [0, 1.7, 0]),
    );
    cougher.position.set(-1.6, 0, 0.9);
    const breeze = simArrow(S, 0x7fd0ff, 0.09),
      out = simArrow(S, 0x9aa3ad, 0.09),
      left = life4Name(S, "Left: open", [-N10_ROOM[0] - 0.2, 1.7, 1.9]),
      right = life4Name(S, "Right: shut", [N10_ROOM[0] + 0.2, 1.7, 1.9]),
      amount = life4Name(S, "Smoke left", [1.6, 2.7, -0.6]);
    scene.add(cougher);
    life4Name(S, "Ravi coughs", [-1.6, 2.5, 0.9]);
    life4Name(S, "A model, not a real room", [0, 0.2, N10_ROOM[1] + 1.1]);
    const cough = () => {
      for (let i = 0; i < N10_SMOKE; i++) {
        px[i] = -1.6 + (rand() - 0.5) * 0.9;
        pz[i] = 0.9 + (rand() - 0.5) * 0.9;
        alive[i] = 1;
      }
    };
    const run = (seconds) => {
      const n = Math.max(1, Math.round(seconds / 0.05)),
        dt = seconds / n,
        through = open[0] && open[1],
        u = through ? wind * 1.1 + (fan ? 0.8 : 0) : 0,
        shake = 0.55 * (fan ? 2.2 : 1);
      for (let s = 0; s < n; s++)
        for (let i = 0; i < N10_SMOKE; i++) {
          if (!alive[i]) continue;
          px[i] += u * dt + (rand() - 0.5) * shake * 2.4 * Math.sqrt(dt) * 1.7;
          pz[i] += (rand() - 0.5) * shake * 2.4 * Math.sqrt(dt) * 1.7;
          if (Math.abs(pz[i]) > N10_ROOM[1] - 0.15) pz[i] = Math.sign(pz[i]) * (N10_ROOM[1] - 0.15);
          for (const side of [-1, 1]) {
            const beyond = px[i] * side > N10_ROOM[0] - 0.15;
            if (!beyond) continue;
            if (open[(side + 1) / 2] && Math.abs(pz[i]) < N10_DOOR) {
              if (px[i] * side > N10_ROOM[0] + 0.3) alive[i] = 0;
            } else px[i] = side * (N10_ROOM[0] - 0.15);
          }
        }
    };
    const show = () => {
      let n = 0;
      for (let i = 0; i < N10_SMOKE; i++) {
        if (alive[i]) n++, puffs.userData.put(i, px[i], 0.5, pz[i]);
        else puffs.userData.put(i, 0, -99, 0, 0.001);
      }
      puffs.userData.done();
      amount.userData.set(`Smoke left: ${Math.round((n / N10_SMOKE) * 100)}%`);
      const two = open[0] && open[1];
      left.userData.set(open[0] ? "Left: open" : "Left: shut");
      right.userData.set(open[1] ? "Right: open" : "Right: shut");
      panels.forEach((p, i) => (p.visible = !open[i]));
      breeze.set(-N10_ROOM[0] - 2.6, 0.6, 0, wind * 1.3, 0, 0);
      out.set(N10_ROOM[0] + 0.5, 0.6, 0, two ? wind * 1.2 + 0.4 : 0, 0, 0);
      S.say(
        (!open[0] && !open[1]
          ? "Both doors are shut: the smoke has nowhere to go. Open a door."
          : two
            ? "Two openings: the breeze pushes fresh air in one side and the smoke out of the other."
            : "One opening: the smoke only drifts out slowly, and little fresh air comes in.") +
          (fan ? " The fan stirs the air." : ""),
      );
    };
    S.slider("Breeze outside", [0, 2, 1, 0.1], "", (v) => ((wind = v), show()));
    S.toggle("Left door open", true, (v) => ((open[0] = v), show()));
    S.toggle("Right door open", false, (v) => ((open[1] = v), show()));
    S.toggle("Fan on", false, (v) => ((fan = v), show()));
    S.buttons([["Cough again", () => (cough(), show())], clock.button]);
    n10Look(S, [0, 11, 8.5], [0, 0, 0], 7, 18);
    cough();
    run(2.5);
    show();
    S.frame(() => {
      const d = clock.t - last;
      last = clock.t;
      if (d > 0) run(d), show();
    });
  },
};

// ---------- germs: two towns, one catching illness and one not ----------
const N10_TOWN = 5; // houses along each side of a town
const N10_DAYS = 14;
const N10_CATCH_PER_DAY = 0.3; // the chance, each day, that an ill house passes a cold to a house next to it
const N10_ILL_FOR = 5; // days a cold lasts
// when each house of the catching town falls ill (a day number, or -1 for never) and when each house of the other town does:
// the same dice every time for one seed, new dice for a new one
const n10Towns = (seed) => {
  const rand = simRandom(seed * 977 + 13),
    cold = Array(N10_TOWN * N10_TOWN).fill(-1),
    slow = Array(N10_TOWN * N10_TOWN).fill(-1);
  cold[Math.floor(rand() * 25)] = 0;
  for (let day = 1; day <= N10_DAYS; day++)
    cold.forEach((from, h) => {
      if (from < 0 || day - from > N10_ILL_FOR || from === day) return;
      for (const [dx, dz] of [
        [1, 0],
        [-1, 0],
        [0, 1],
        [0, -1],
        [1, 1],
        [-1, 1],
        [1, -1],
        [-1, -1],
      ]) {
        const x = (h % N10_TOWN) + dx,
          z = Math.floor(h / N10_TOWN) + dz,
          n = z * N10_TOWN + x;
        if (x >= 0 && x < N10_TOWN && z >= 0 && z < N10_TOWN && cold[n] < 0 && rand() < N10_CATCH_PER_DAY)
          cold[n] = day;
      }
    });
  // an illness that is not caught from others: chance picks houses, and mostly not two side by side
  for (let k = 0; k < 8; k++) {
    const h = Math.floor(rand() * 25),
      beside = slow.some(
        (d, o) =>
          d >= 0 &&
          Math.abs((o % N10_TOWN) - (h % N10_TOWN)) < 2 &&
          Math.abs(Math.floor(o / N10_TOWN) - Math.floor(h / N10_TOWN)) < 2,
      );
    if (slow[h] < 0 && (!beside || rand() < 0.15)) slow[h] = Math.floor(rand() * N10_DAYS);
  }
  return [cold, slow];
};
// how each house looks on a day: 0 well, 1 ill, 2 better
const n10HouseState = (from, day, lasts) => (from < 0 || from > day ? 0 : from + lasts > day ? 1 : 2);
// how many ill houses have an ill house next to them (corners count)
const n10Touching = (states) => {
  let n = 0;
  states.forEach((s, h) => {
    if (s !== 1) return;
    const x = h % N10_TOWN,
      z = Math.floor(h / N10_TOWN);
    for (let dx = -1; dx <= 1; dx++)
      for (let dz = -1; dz <= 1; dz++) {
        const a = x + dx,
          b = z + dz;
        if ((dx || dz) && a >= 0 && a < N10_TOWN && b >= 0 && b < N10_TOWN && states[b * N10_TOWN + a] === 1) {
          n++;
          return;
        }
      }
  });
  return n;
};
SIMS["two-maps-catching"] = {
  title: "Which illness is catching? Two maps",
  run(S) {
    const { T, scene } = S,
      colours = [0xf3ead2, 0xe5484d, 0x6cc070],
      pitch = 1.05,
      centres = [-3.4, 3.4],
      towns = [0, 1].map((m) => {
        scene.add(
          simShape(T, new T.BoxGeometry(N10_TOWN * pitch + 0.4, 0.15, N10_TOWN * pitch + 0.4), 0x2c3a52, [
            centres[m],
            -0.08,
            0,
          ]),
        );
        return Array.from({ length: N10_TOWN * N10_TOWN }, (_, h) => {
          const x = centres[m] + ((h % N10_TOWN) - 2) * pitch,
            z = (Math.floor(h / N10_TOWN) - 2) * pitch,
            body = simShape(T, new T.BoxGeometry(0.62, 0.42, 0.62), colours[0], [x, 0.21, z]),
            roof = simShape(T, new T.ConeGeometry(0.52, 0.3, 4), 0x8a5a44, [x, 0.57, z]);
          roof.rotation.y = Math.PI / 4;
          scene.add(body, roof);
          return { body, x, z };
        });
      }),
      links = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffd166 })),
      legend = [
        ["Well", 0],
        ["Ill", 1],
        ["Better", 2],
      ];
    links.frustumCulled = false;
    scene.add(links);
    life4Name(S, "Catching: a cold", [centres[0], 0.8, -3.5]);
    life4Name(S, "Not catching", [centres[1], 0.8, -3.5]);
    legend.forEach(([word, c], i) => {
      scene.add(simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.1, 14), colours[c], [-2.9 + i * 2.6, 0.05, 4.2]));
      life4Name(S, word, [-2.1 + i * 2.6, 0.5, 4.2], 0.5);
    });
    n10Look(S, [0, 12.5, 9.5], [0, 0, 0.3], 8, 20);
    let seed = 1,
      day = 7,
      show = false,
      tab = n10Towns(seed);
    const draw = () => {
      const pts = [],
        states = tab.map((list, m) =>
          list.map((from, h) => {
            const s = n10HouseState(from, day, m ? 999 : N10_ILL_FOR);
            towns[m][h].body.material.color.setHex(colours[s]);
            return s;
          }),
        );
      if (show)
        states.forEach((st, m) =>
          st.forEach((s, h) => {
            const x = h % N10_TOWN,
              z = Math.floor(h / N10_TOWN);
            for (const [dx, dz] of [
              [1, 0],
              [0, 1],
              [1, 1],
              [-1, 1],
            ]) {
              const a = x + dx,
                b = z + dz;
              if (s === 1 && a >= 0 && a < N10_TOWN && b < N10_TOWN && st[b * N10_TOWN + a] === 1)
                pts.push(
                  new T.Vector3(towns[m][h].x, 0.9, towns[m][h].z),
                  new T.Vector3(towns[m][b * N10_TOWN + a].x, 0.9, towns[m][b * N10_TOWN + a].z),
                );
            }
          }),
        );
      links.geometry.dispose();
      links.geometry = new T.BufferGeometry().setFromPoints(pts);
      const ill = states.map((st) => st.filter((s) => s === 1).length);
      S.say(
        day < 3
          ? "Day by day the cold creeps from house to house. Look at where the next red houses appear."
          : `Cold: ${n10Touching(states[0])} of ${ill[0]} ill houses touch another ill house. Not catching: ${n10Touching(states[1])} of ${ill[1]}.`,
      );
    };
    n10Timeline(S, "Day", [0, N10_DAYS, 7, 1], "", 0.8, (v) => ((day = Math.round(v)), draw()));
    S.toggle("Show links", false, (v) => ((show = v), draw()));
    S.buttons([["Roll the dice", () => ((tab = n10Towns(++seed)), draw())]]);
  },
};

// ---------- germs: be John Snow ----------
const N10_PUMPS = [
  ["Broad St pump", 1.4, 1.35],
  ["Marlborough", -4.2, -1.35],
  ["Rupert St pump", 4.2, -1.35],
];
const N10_SNOW_DAYS = 16;
const N10_HANDLE_DAY = 9; // the day the pump handle comes off
// the blocks of houses and 90 cases in them (day it began, across, back): most near the Broad St pump
const n10Cases = () => {
  const rand = simRandom(5),
    blocks = [-5.6, -2.8, 0, 2.8, 5.6].flatMap((x) => [-2.7, 0, 2.7].map((z) => [x, z])),
    weigh = ([x, z]) =>
      N10_PUMPS.reduce(
        (w, [, px, pz], i) => w + (i ? 0.1 : 1) * Math.exp(-Math.hypot(x - px, z - pz) / (i ? 1.2 : 1.7)),
        0.015,
      ),
    total = blocks.reduce((a, b) => a + weigh(b), 0),
    cases = [];
  for (let k = 0; k < 90; k++) {
    let pick = rand() * total,
      b = blocks[0];
    for (const bl of blocks) {
      pick -= weigh(bl);
      b = bl;
      if (pick <= 0) break;
    }
    const day = 1 + Math.floor(simClamp(((rand() + rand()) / 2) * 0.85) * (N10_SNOW_DAYS - 1));
    cases.push({ day, x: b[0] + (rand() - 0.5) * 1.4, z: b[1] + (rand() - 0.5) * 1.3, late: rand() < 0.1 });
  }
  return { blocks, cases: cases.sort((a, b) => a.day - b.day) };
};
// which pump is nearest to a place (as the crow flies; Snow also asked which way people really walked)
const n10NearestPump = (x, z) => {
  const d = N10_PUMPS.map(([, px, pz]) => Math.hypot(x - px, z - pz));
  return d.indexOf(Math.min(...d));
};
SIMS["be-john-snow"] = {
  title: "Be John Snow: the pump map",
  run(S) {
    const { T, scene } = S,
      { blocks, cases } = n10Cases(),
      dots = waveDots(T, cases.length, 0xe5484d, 0.14),
      regions = [0x4fb0c6, 0xe8a23d, 0xb388eb],
      hex = (c) => "#" + c.toString(16).padStart(6, "0"),
      shade = simAt(
        new T.Mesh(
          new T.PlaneGeometry(14.6, 8.4).rotateX(-Math.PI / 2),
          new T.MeshBasicMaterial({
            map: simSkin(T, 146, 84, (g) => {
              for (let i = 0; i < 146; i++)
                for (let j = 0; j < 84; j++) {
                  g.fillStyle = hex(regions[n10NearestPump(i / 10 - 7.3 + 0.05, j / 10 - 4.2 + 0.05)]);
                  g.fillRect(i, j, 1, 1);
                }
            }),
            transparent: true,
            opacity: 0.45,
          }),
        ),
        0,
        0.34,
        0,
      );
    N10_PUMPS.forEach(([name, x, z]) => {
      scene.add(
        simShape(T, new T.CylinderGeometry(0.16, 0.16, 0.9, 12), 0x30343b, [x, 0.45, z]),
        simShape(T, new T.SphereGeometry(0.28, 12, 10), 0x30343b, [x, 1.0, z]),
      );
      life4Name(S, name, [x, 1.9, z], 0.55);
    });
    blocks.forEach(([x, z]) => scene.add(simShape(T, new T.BoxGeometry(2.0, 0.32, 1.9), 0xb9a98f, [x, 0.16, z])));
    scene.add(dots, shade);
    life4Name(S, "Each red dot = one sick home", [0, 0.2, 4.7], 0.55);
    n10Look(S, [0, 13, 9], [0, 0, 0.4], 8, 20);
    let day = 9,
      off = false,
      region = false;
    const draw = () => {
      let n = 0,
        near = 0;
      cases.forEach((c, i) => {
        const here = c.day <= day && !(off && c.day > N10_HANDLE_DAY && !c.late);
        if (here) {
          dots.userData.put(i, c.x, 0.45, c.z);
          n++;
          if (n10NearestPump(c.x, c.z) === 0) near++;
        } else dots.userData.put(i, 0, -99, 0, 0.001);
      });
      dots.userData.done();
      shade.visible = region;
      S.say(
        n
          ? `${near} of ${n} sick homes are nearest the Broad St pump. ${off ? "With the handle off, new cases fall away." : "Snow also asked local people, like Rev. Whitehead, where each family drank."}`
          : "No one is sick yet. Slide the days forward.",
      );
    };
    n10Timeline(S, "Day of the outbreak", [0, N10_SNOW_DAYS, 9, 1], "", 0.8, (v) => ((day = Math.round(v)), draw()));
    S.toggle("Nearest pump area", false, (v) => ((region = v), draw()));
    S.toggle("Take the handle off", false, (v) => ((off = v), draw()));
  },
};

// ---------- body: a blocked artery ----------
const N10_PIPE = 5; // half the length of the artery shown
const N10_ARTERY_R = 1.4;
const N10_WALL = 0.25;
// the profile (radius at each place along the pipe) of the inside of the artery with plaque built up in the middle
const n10Lumen = (thick, x) => N10_ARTERY_R - N10_WALL - thick * Math.exp(-((x / 1.6) ** 2));
SIMS["blocked-artery"] = {
  title: "A blocked artery",
  run(S) {
    const { T, scene } = S,
      cut = (profile, colour, extra = {}) => {
        const m = new T.Mesh(
          new T.BufferGeometry(),
          new T.MeshStandardMaterial({ color: colour, side: T.DoubleSide, roughness: 0.6, ...extra }),
        );
        m.rotation.z = -Math.PI / 2;
        scene.add(m);
        return (thick) => {
          m.geometry.dispose();
          m.geometry = new T.LatheGeometry(
            Array.from(
              { length: 49 },
              (_, i) =>
                new T.Vector2(profile(thick, -N10_PIPE + (i * 2 * N10_PIPE) / 48), -N10_PIPE + (i * 2 * N10_PIPE) / 48),
            ),
            32,
            Math.PI / 2,
            Math.PI,
          );
        };
      },
      wall = cut(() => N10_ARTERY_R, 0xc4605a),
      lining = cut(() => N10_ARTERY_R - N10_WALL, 0xe38a80),
      plaque = cut(n10Lumen, 0xf0d46a, { polygonOffset: true, polygonOffsetFactor: 2, polygonOffsetUnits: 2 }),
      count = 140,
      cells = waveDots(T, count, 0xd92b2b, 0.1),
      rand = simRandom(31),
      cell = Array.from({ length: count }, () => ({
        x: -N10_PIPE + rand() * 2 * N10_PIPE,
        rho: Math.sqrt(rand()) * 0.88,
        up: rand() * 2 - 1,
        back: rand(),
      })),
      clot = simShape(T, new T.SphereGeometry(1, 20, 14), 0x6b0f1a, [0, 0, -0.2]),
      flow = simArrow(S, 0xffffff, 0.07);
    wall(0);
    lining(0);
    scene.add(cells, clot);
    life4Name(S, "Artery wall", [-3.2, N10_ARTERY_R + 0.7, 0]);
    const plaqueTag = life4Name(S, "Fatty plaque", [0, -N10_ARTERY_R - 0.8, 0]),
      clotTag = life4Name(S, "Clot", [0, -2.4, 0]),
      bloodTag = life4Name(S, "Blood", [-3.4, 0.1, 0]);
    flow.set(-1.2, N10_ARTERY_R + 0.7, -0.2, 2.4, 0, 0);
    life4Name(S, "Blood flows", [3.6, N10_ARTERY_R + 0.7, 0], 0.5);
    simArrow(S, 0xffffff, 0.05).set(0, -N10_ARTERY_R - 0.5, 0, 0, 0.9, 0);
    n10Look(S, [0, 2.6, 14], [0, 0, 0], 8, 20);
    let years = 28,
      risk = [false, false, false],
      blocked = false,
      thick = 0;
    const lumen = (x) => n10Lumen(thick, x),
      redraw = () => {
        const base = 0.35 + risk.filter(Boolean).length * 0.22;
        thick = simClamp((years / 40) * base * 1.35, 0, 0.92) * (N10_ARTERY_R - N10_WALL) * 0.9;
        plaque(thick);
        const rest = lumen(0);
        clot.visible = blocked;
        clot.scale.set(0.5, rest * 0.95, rest * 0.95);
        clotTag.visible = blocked;
        clotTag.position.y = -N10_ARTERY_R - 0.8;
        plaqueTag.visible = !blocked;
        bloodTag.visible = !blocked;
        S.say(
          blocked
            ? "A clot jams the narrow place. Blood stops, and the part beyond goes without air and food. This is not catching."
            : thick < 0.15
              ? "The artery is wide open and the blood runs freely. Slide the years to see fat slowly build up."
              : `The gap has shrunk to ${Math.round((rest / (N10_ARTERY_R - N10_WALL)) * 100)}%. Smoking, sugar and salt make it likelier, but nobody is certain.`,
        );
      };
    S.slider("Years going by", [0, 40, 28, 1], " yrs", (v) => ((years = v), redraw()));
    [
      ["Smoking", 0],
      ["Too much sugar", 1],
      ["Too much salt", 2],
    ].forEach(([word, i]) => S.toggle(word, false, (v) => ((risk[i] = v), redraw())));
    S.buttons([["Clot forms / clears", () => ((blocked = !blocked), redraw())]]);
    S.frame((dt) => {
      const stop = blocked ? 0.25 : null;
      cell.forEach((c, i) => {
        const r = Math.max(lumen(Math.max(-5.9, Math.min(5.9, c.x))), 0.05),
          v = S.calm ? 0 : Math.min(3.2, 1.1 * (1.1 / r) ** 2);
        if (blocked && c.x < 0) c.x = Math.min(c.x + v * dt, -stop - (i % 9) * 0.13);
        else c.x += v * dt;
        if (c.x > N10_PIPE) c.x = blocked ? 99 : -N10_PIPE;
        if (!blocked && c.x === 99) c.x = -N10_PIPE;
        if (blocked && c.x > N10_PIPE) c.x = 99;
        if (!blocked && c.x < -N10_PIPE) c.x = -N10_PIPE;
        if (c.x === 99) cells.userData.put(i, 0, -99, 0, 0.001);
        else cells.userData.put(i, c.x, r * c.rho * c.up * 0.9, -r * c.rho * Math.sqrt(1 - c.up * c.up) * c.back * 0.9);
      });
      cells.userData.done();
    });
  },
};

// ---------- waves: a long spring, pushed or shaken ----------
const N10_COILS = 64;
const N10_COIL_GAP = 0.2; // across, between two coils at rest
const N10_SPRING_LEFT = -6.3;
// how far a coil resting at x is moved by a pulse whose middle is at `front` (a bump about 1 wide)
const n10Bump = (x, front) => Math.exp(-(((x - front) / 0.95) ** 2));
SIMS["push-or-shake-spring"] = {
  title: "Push wave and shake wave",
  run(S) {
    const { T, scene } = S,
      rings = new T.InstancedMesh(
        new T.TorusGeometry(0.6, 0.05, 8, 28).rotateY(Math.PI / 2),
        new T.MeshStandardMaterial({ roughness: 0.4, metalness: 0.5 }),
        N10_COILS,
      ),
      m = new T.Matrix4(),
      marked = [10, 30, 50],
      paint = [0xe5484d, 0xffd166, 0x4fb0c6],
      grey = new T.Color(0xc9d1dc),
      clock = waveClock(S, 0.5),
      hand = simShape(T, new T.SphereGeometry(0.5, 16, 12), 0xf1c9a5, [N10_SPRING_LEFT - 0.8, 0, 0]),
      pushTag = life4Name(S, "Push wave", [0, 1.6, 0]),
      shakeTag = life4Name(S, "Shake wave", [0, 1.6, 0]),
      coilTags = marked.map((_, i) => life4Name(S, ["Red coil", "Yellow coil", "Blue coil"][i], [0, -1.3, 0], 0.55)),
      dots = paint.map((c) => simShape(T, new T.SphereGeometry(0.17, 12, 10), c, [0, 0, 0])),
      sent = { push: null, shake: null }; // when each pulse left the hand, in clock seconds
    rings.frustumCulled = false;
    marked.forEach((c, i) => rings.setColorAt(c, new T.Color(paint[i])));
    for (let i = 0; i < N10_COILS; i++) if (!marked.includes(i)) rings.setColorAt(i, grey);
    scene.add(rings, hand, ...dots);
    life4Name(S, "Hand", [N10_SPRING_LEFT - 0.8, 1.1, 0], 0.55);
    let speed = 2.4,
      size = 0.4,
      lastAt = 0;
    const front = (t0, t) => N10_SPRING_LEFT - 1 + speed * (t - t0),
      draw = () => {
        const t = clock.t;
        for (const k of ["push", "shake"]) if (sent[k] !== null && front(sent[k], t) > 8.5) sent[k] = null;
        const stand = [];
        for (let i = 0; i < N10_COILS; i++) {
          const x0 = N10_SPRING_LEFT + i * N10_COIL_GAP,
            dx = sent.push === null ? 0 : size * n10Bump(x0, front(sent.push, t)) * 1.6,
            dy = sent.shake === null ? 0 : size * 2 * n10Bump(x0, front(sent.shake, t));
          rings.setMatrixAt(i, m.makeTranslation(x0 + dx, dy, 0));
          stand.push([x0 + dx, dy]);
        }
        rings.instanceMatrix.needsUpdate = true;
        marked.forEach((c, i) => {
          coilTags[i].position.set(stand[c][0], stand[c][1] - 1.25, 0);
          dots[i].position.set(stand[c][0], stand[c][1] + 0.62, 0);
        });
        pushTag.visible = sent.push !== null;
        shakeTag.visible = sent.shake !== null;
        if (sent.push !== null) pushTag.position.set(front(sent.push, t), 1.7, 0);
        if (sent.shake !== null) shakeTag.position.set(front(sent.shake, t), 1.7 + size * 2, 0);
        hand.position.y = sent.shake !== null && front(sent.shake, t) < N10_SPRING_LEFT + 1 ? size * 2 : 0;
        S.say(
          sent.push !== null && sent.shake !== null
            ? "Push wave: coils squeeze together and move along the spring. Shake wave: coils move up and down. Sound is a push wave."
            : sent.push !== null
              ? "A push wave: each coil only moves back and forth along the spring, while the squeeze travels on. Sound is a push wave."
              : sent.shake !== null
                ? "A shake wave: each coil only moves up and down, while the bump travels along the spring."
                : "The spring is still. Push it or shake it.",
        );
      },
      send = (kind) => ((sent[kind] = clock.t), draw());
    S.slider("Pulse size", [0.15, 0.6, 0.4, 0.05], "", (v) => ((size = v), draw()));
    S.slider("Spring speed", [1.4, 3.6, 2.4, 0.2], "", (v) => ((speed = v), draw()));
    S.buttons([["Push", () => send("push")], ["Shake", () => send("shake")], clock.button]);
    n10Look(S, [0, 1.8, 15.5], [0, 0, 0], 8, 22);
    sent.push = -4.8 / speed;
    sent.shake = -7.8 / speed;
    draw();
    S.frame(() => {
      if (!S.calm && sent.push === null && sent.shake === null && clock.t - lastAt > 0.5)
        send("push"), (lastAt = clock.t);
      if (!S.calm && sent.push !== null && sent.shake === null && front(sent.push, clock.t) > 2.5) send("shake");
      draw();
    });
  },
};

// ---------- waves: a tsunami reaching the shore ----------
const N10_SEA_LEFT = -7.5;
const N10_SLOPE_FROM = -1.5; // where the sea floor starts to rise
const N10_SHORE = 5.5;
const N10_KM_PER_UNIT = 80;
const N10_DEEP_KM = 4;
const N10_LAND_RISE = 0.6; // how steeply the land goes up from the shore
// how deep the sea is (km) at x
const n10Depth = (x) =>
  x <= N10_SLOPE_FROM
    ? N10_DEEP_KM
    : Math.max(0.02, N10_DEEP_KM * (1 - (x - N10_SLOPE_FROM) / (N10_SHORE - N10_SLOPE_FROM)));
// the minutes a tsunami takes to get from the quake to each place across: a table of [x, minutes]
const n10Clock = (() => {
  const rows = [[N10_SEA_LEFT, 0]];
  for (let i = 1; i <= 220; i++) {
    const x = N10_SEA_LEFT + ((N10_SHORE - N10_SEA_LEFT) * i) / 220,
      speed = (Math.sqrt(9.8 * n10Depth(x - 0.03) * 1000) * 60) / 1000; // km a minute
    rows.push([x, rows[i - 1][1] + (((N10_SHORE - N10_SEA_LEFT) / 220) * N10_KM_PER_UNIT) / speed]);
  }
  return rows;
})();
const n10Arrives = (x) => {
  const i = Math.min(
    n10Clock.length - 1,
    Math.max(0, Math.round(((x - N10_SEA_LEFT) / (N10_SHORE - N10_SEA_LEFT)) * 220)),
  );
  return n10Clock[i][1];
};
const N10_TSUNAMI_WARN = 20; // minutes after the quake when the warning reaches the village
SIMS["tsunami-shore"] = {
  title: "A tsunami reaches the shore",
  run(S) {
    const { T, scene } = S,
      ground = (x) => (x < N10_SHORE ? -n10Depth(x) * 0.5 : (x - N10_SHORE) * N10_LAND_RISE),
      land = n10Water(T, N10_SEA_LEFT, 7.3, 150, -3.2, 1, 0xb5895a, 1, false),
      sea = n10Water(T, N10_SEA_LEFT, 7.3, 150, ground, 1, 0x2f8fe0, 0.6),
      houses = [0, 1, 2].map((i) => {
        const g = new T.Group();
        g.add(
          simShape(T, new T.BoxGeometry(0.38, 0.3, 0.4), 0xc8794a, [0, 0.15, 0]),
          simShape(T, new T.ConeGeometry(0.32, 0.22, 4), 0x6b3f2a, [0, 0.4, 0]),
        );
        g.userData.dx = i * 0.4;
        scene.add(g);
        return g;
      }),
      people = [0, 1, 2].map((i) => simShape(T, new T.SphereGeometry(0.1, 10, 8), 0xffd166, [0, 0, 0.3 + i * 0.15])),
      crestTag = life4Name(S, "35 min", [0, 1, 0], 0.55),
      alarm = life4Name(S, "Warning!", [6.4, 2.6, 0], 0.55),
      arriveTag = life4Name(S, "Arrives: 60 min", [2.4, 2.2, 0], 0.55),
      villageTag = life4Name(S, "Village", [6.3, 1.0, 0], 0.5);
    scene.add(land, sea, ...people);
    land.userData.put(ground);
    scene.add(
      simShape(T, new T.SphereGeometry(0.22, 12, 10), 0xff7a3d, [N10_SEA_LEFT + 0.4, ground(N10_SEA_LEFT) + 0.25, 0.2]),
    );
    life4Name(S, "Quake", [N10_SEA_LEFT + 0.6, ground(N10_SEA_LEFT) + 0.9, 0], 0.55);
    life4Name(S, "Sea floor", [-3.5, -2.9, 0], 0.55);
    life4Name(S, "Drawn too tall", [-3.8, 1.4, 0], 0.5);
    n10Look(S, [0.3, 0.6, 15.3], [0.3, -0.5, 0], 8, 22);
    let quake = 0.4,
      uphill = 0.35,
      warn = false,
      now = 60;
    const amp = (x) => quake * (N10_DEEP_KM / n10Depth(x)) ** 0.25,
      surface = (x, t) => amp(x) * Math.exp(-(((t - n10Arrives(x)) / 12) ** 2)),
      draw = () => {
        const shoreLift = surface(N10_SHORE, now) * 1.6,
          xv = N10_SHORE + 0.45 + uphill,
          water = (x) => (x <= N10_SHORE ? surface(x, now) : shoreLift * (1 - (x - N10_SHORE) / 1.9));
        sea.userData.put((x) => Math.max(water(x), ground(x)));
        const flood = amp(N10_SHORE) * 1.6 * (1 - (xv - N10_SHORE) / 1.9) > (xv - N10_SHORE) * N10_LAND_RISE,
          flooded = water(xv) > ground(xv) + 0.02;
        houses.forEach((h) => {
          h.position.set(xv + h.userData.dx, ground(xv + h.userData.dx), 0);
          h.children[0].material.color.setHex(flooded ? 0x6d7a88 : 0xc8794a);
        });
        const hill = now > N10_TSUNAMI_WARN && warn ? simEase(now, N10_TSUNAMI_WARN, N10_TSUNAMI_WARN + 12) : 0;
        people.forEach((p, i) => {
          const x = simMix(xv + 0.2 + i * 0.2, 7.0 + i * 0.1, hill);
          p.position.set(x, ground(x) + 0.55, 0.35);
        });
        alarm.visible = warn && now > N10_TSUNAMI_WARN;
        alarm.position.set(xv + 0.3, ground(xv) + 1.9, 0);
        villageTag.position.set(xv + 0.3, ground(xv) + 0.95, 0);
        let front = N10_SEA_LEFT,
          best = 0;
        for (let x = N10_SEA_LEFT; x <= N10_SHORE; x += 0.1)
          if (surface(x, now) > best) (best = surface(x, now)), (front = x);
        crestTag.visible = best > 0.02;
        crestTag.userData.set(`${Math.round(now)} min`);
        crestTag.position.set(front, best + 0.8, 0);
        const total = Math.round(n10Arrives(N10_SHORE));
        arriveTag.userData.set(`Arrives: ${total} min`);
        S.say(
          warn
            ? `The warning reaches the village at ${N10_TSUNAMI_WARN} min, well before the wave at ${total} min. People walk uphill in time.`
            : flood
              ? `The wave slows and piles up as the sea gets shallow. It reaches the village after ${total} minutes, and here the clay houses are flooded.`
              : `The wave slows and piles up as the sea gets shallow. After ${total} minutes it reaches the village, which is high enough to stay dry.`,
        );
      };
    n10Timeline(S, "Minutes since the quake", [0, 150, 60, 1], " min", 8, (v) => ((now = v), draw()));
    S.slider("Quake size", [0.15, 0.7, 0.4, 0.05], "", (v) => ((quake = v), draw()));
    S.slider("Village uphill", [0, 1.1, 0.1, 0.05], "", (v) => ((uphill = v), draw()));
    S.toggle("Early warning", false, (v) => ((warn = v), draw()));
  },
};

// ---------- waves: tapping faster, deeper water ----------
const N10_TANK_HALF = 6;
const N10_CM_PER_UNIT = 5;
SIMS["tap-faster-tank"] = {
  title: "Tap faster, waves bunch up",
  run(S) {
    const { T, scene } = S,
      water = n10Water(T, -N10_TANK_HALF, N10_TANK_HALF, 160, -2, 1, 0x3f97e0),
      clock = waveClock(S, 0.25),
      tapper = simShape(T, new T.BoxGeometry(0.16, 1.7, 0.4), 0xe8a23d, [-5.6, 0.9, 0]),
      cork = simShape(T, new T.SphereGeometry(0.17, 14, 10), 0xd9a066, [3.4, 0, 0.2]),
      bar = new T.Group(),
      rod = simShape(T, new T.BoxGeometry(1, 0.07, 0.07), 0xffd166, [0, 0, 0.3]),
      caps = [0, 1].map(() => simShape(T, new T.BoxGeometry(0.07, 0.4, 0.07), 0xffd166, [0, 0, 0.3])),
      crest = simShape(T, new T.SphereGeometry(0.15, 12, 10), 0xff7a3d, [0, 0, 0.4]),
      lengthTag = life4Name(S, "One wave length", [0, 0, 0], 0.55),
      crestTag = life4Name(S, "A crest", [0, 0, 0], 0.55),
      corkTag = life4Name(S, "Cork", [3.4, 0, 0.2], 0.55);
    bar.add(rod, ...caps);
    scene.add(
      water,
      tapper,
      cork,
      bar,
      crest,
      simAt(
        new T.LineSegments(
          new T.EdgesGeometry(new T.BoxGeometry(2 * N10_TANK_HALF, 3.8, 2)),
          new T.LineBasicMaterial({ color: 0x9fb4d8 }),
        ),
        0,
        -0.1,
        0,
      ),
    );
    life4Name(S, "Tapper", [-5.6, 2.2, 0], 0.55);
    n10Look(S, [0, 1.4, 15.5], [0, 0, 0], 8, 22);
    clock.t = 0.6;
    let taps = 1,
      depth = 2.3,
      numbers = false;
    const draw = () => {
      const speed = 1.2 * Math.sqrt(depth),
        len = speed / taps,
        k = WAVE_TAU / len,
        w = WAVE_TAU * taps,
        base = -1.65 + depth * 0.36,
        wave = (x, t = clock.t) => 0.26 * Math.sin(k * (x + N10_TANK_HALF) - w * t),
        level = (x) => base + (x < -5.4 ? 0.26 * Math.sin(-w * clock.t) : wave(x));
      water.userData.put(level);
      tapper.position.y = level(-5.6) + 0.95;
      cork.position.y = level(3.4) + 0.1;
      corkTag.position.set(3.4, level(3.4) - 0.55, 0.2);
      // the first crest at or beyond the tapper, and one wave length to its right
      let x1 = (Math.PI / 2 + w * clock.t) / k - N10_TANK_HALF;
      x1 += Math.ceil((-4.6 - x1) / len) * len;
      const fits = x1 + len < N10_TANK_HALF - 0.2,
        top = base + 1.25;
      bar.visible = lengthTag.visible = crestTag.visible = crest.visible = fits;
      if (fits) {
        rod.scale.x = len;
        rod.position.set(x1 + len / 2, top, 0.3);
        caps[0].position.set(x1, top, 0.3);
        caps[1].position.set(x1 + len, top, 0.3);
        crest.position.set(x1, level(x1) + 0.1, 0.4);
        crestTag.position.set(x1, level(x1) - 0.55, 0.4);
        lengthTag.position.set(x1 + len / 2, top + 0.55, 0.3);
      }
      const cm = Math.round(len * N10_CM_PER_UNIT),
        cmPerSec = Math.round(speed * N10_CM_PER_UNIT);
      S.say(
        numbers
          ? `${taps.toFixed(1)} taps a second × ${cm} cm long = ${cmPerSec} cm every second. This is an example tank.`
          : "Each tap makes one crest. Tap faster and the crests bunch up. Deeper water lets them run on, so they stretch out.",
      );
    };
    S.slider("Taps each second", [0.5, 2.5, 1, 0.1], "", (v) => ((taps = v), draw()));
    S.slider("Water depth", [1, 4, 2.3, 0.1], "", (v) => ((depth = v), draw()));
    S.toggle("Show numbers", false, (v) => ((numbers = v), draw()));
    S.buttons([clock.button]);
    S.frame(draw);
  },
};

// ---------- waves: ripples at a gap, and into a shallow patch ----------
const N10_POND = [12, 7.2];
const N10_POND_COLOURS = [
  [0.04, 0.2, 0.48],
  [0.78, 0.94, 1],
];
const N10_RIPPLE_SPEED = 0.6; // waves a second go past a place
// the flat pond seen from above, with its clock: { sheet, clock }
const n10Pond = (S) => {
  const sheet = waveSheet(S.T, N10_POND[0], N10_POND[1], 96, 58),
    clock = waveClock(S, 0.2);
  S.scene.add(sheet);
  return { sheet, clock };
};
SIMS["ripples-gap"] = {
  title: "Ripples through a gap",
  run(S) {
    const { T, scene } = S,
      { sheet, clock } = n10Pond(S),
      wallMat = simMat(T, 0x8a7a66),
      walls = [0, 1].map(() => {
        const wall = new T.Mesh(new T.BoxGeometry(0.3, 0.5, 1), wallMat);
        scene.add(wall);
        return wall;
      }),
      arrow = simArrow(S, 0xffffff, 0.07),
      re = new Float32Array(97 * 59),
      im = new Float32Array(97 * 59);
    arrow.set(-5.3, 0.4, -0.3, 2, 0, 0);
    life4Name(S, "Ripples come", [-4.4, 0.7, -1.1], 0.55);
    const gapTag = life4Name(S, "Gap", [0, 0.8, 0], 0.55),
      spreadTag = life4Name(S, "Spread out", [3.8, 0.5, 1.5], 0.55);
    life4Name(S, "Wall", [0, 0.8, 3.0], 0.55);
    n10Look(S, [0, 11.5, 8], [0, 0, 0.2], 7, 18);
    let length = 2,
      gap = 1.6;
    const prime = () => {
        const n = Math.max(2, Math.min(24, Math.round(gap / (length / 5)))),
          sources = Array.from({ length: n }, (_, j) => ({
            x: 0,
            z: -gap / 2 + ((j + 0.5) * gap) / n,
            amp: (gap / n / Math.sqrt(length)) * 1.7,
          }));
        sheet.userData.put(
          (x, z, i) => {
            [re[i], im[i]] = x > 0.2 ? wavePhasor(sources, length, x, z) : [0, 0];
            return 0;
          },
          N10_POND_COLOURS[0],
          N10_POND_COLOURS[1],
          0,
        );
        walls.forEach((wall, s) => {
          const half = N10_POND[1] / 2 - gap / 2;
          wall.scale.z = half;
          wall.position.set(0, 0.25, (s ? 1 : -1) * (gap / 2 + half / 2));
        });
        gapTag.position.set(0, 0.8, 0);
        spreadTag.visible = true;
        S.say(
          gap < length * 0.9
            ? "A narrow gap: the ripples spread out in rings on the far side, as if the gap were a new little source."
            : "A wide gap: most ripples go straight on, and only the edges bend round the corners.",
        );
      },
      draw = () => {
        const k = WAVE_TAU / length,
          w = WAVE_TAU * N10_RIPPLE_SPEED * clock.t;
        sheet.userData.put(
          (x, z, i) =>
            x < -0.2
              ? Math.cos(k * x - w) * 0.9
              : x > 0.2
                ? Math.max(-1, Math.min(1, wavePhasorAt([re[i], im[i]], w) * 1.0))
                : Math.abs(z) < gap / 2
                  ? Math.cos(-w) * 0.9
                  : -1,
          N10_POND_COLOURS[0],
          N10_POND_COLOURS[1],
          0.3,
        );
      };
    S.slider("Gap width", [0.5, 5, 1.6, 0.1], "", (v) => ((gap = v), prime()));
    S.slider("Ripple length", [1, 3.4, 2, 0.1], "", (v) => ((length = v), prime()));
    S.buttons([clock.button]);
    S.frame(draw);
  },
};
SIMS["ripples-shallow-patch"] = {
  title: "Ripples into shallow water",
  run(S) {
    const { T, scene } = S,
      { sheet, clock } = n10Pond(S),
      patch = simAt(
        new T.Mesh(
          new T.PlaneGeometry(6, 4.8).rotateX(-Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xe8d49a, transparent: true, opacity: 0.22, depthWrite: false }),
        ),
        3,
        0.35,
        0,
      ),
      arrow = simArrow(S, 0xffffff, 0.07);
    scene.add(patch);
    arrow.set(-5.3, 0.4, -0.3, 2, 0, 0);
    life4Name(S, "Ripples come", [-4.4, 0.7, -1.1], 0.55);
    life4Name(S, "Deep water", [-3.2, 0.5, 2.4], 0.55);
    life4Name(S, "Shallow patch", [3, 0.9, -2.9], 0.55);
    const shortTag = life4Name(S, "Shorter ripples", [3, 0.9, 2.9], 0.55);
    n10Look(S, [0, 11.5, 8], [0, 0, 0.2], 7, 18);
    let length = 2.2,
      ratio = 0.55;
    const edge = (z) => simEase(Math.abs(z), 2.8, 2.0), // 1 inside the patch, 0 outside, soft in between
      draw = () => {
        const k = WAVE_TAU / length,
          w = WAVE_TAU * N10_RIPPLE_SPEED * clock.t;
        sheet.userData.put(
          (x, z) => Math.cos(k * x + (k / ratio - k) * simClamp(x - 0, 0, 6) * edge(z) - w) * 0.9,
          N10_POND_COLOURS[0],
          N10_POND_COLOURS[1],
          0.3,
        );
        shortTag.visible = true;
      },
      say = () =>
        S.say(
          "Shallow water slows the ripples, so the same taps make shorter ripples. How often they arrive does not change.",
        );
    S.slider("Ripple length", [1.2, 3.2, 2.2, 0.1], "", (v) => ((length = v), say()));
    S.slider("How shallow", [0.3, 0.95, 0.55, 0.05], "", (v) => ((ratio = v), say()));
    S.buttons([clock.button]);
    S.frame(draw);
  },
};

// ---------- sky: the frost line in the young solar system ----------
const N10_DISC_SPECKS = 520;
const N10_FROST_AU = 2.7; // where water freezes in the disc around a Sun of today's strength
const N10_DRY_ICE_TIMES = 4.5; // dry ice (frozen carbon dioxide) freezes this many times further out than water ice
// how far from the middle to draw a place that is r AU out (the sizes are squashed so that Neptune still fits)
const n10Across = (au) => 1.25 * Math.pow(au, 0.4);
const N10_PLANETS = [
  ["Mercury", 0.39, 200, 0x9b8f86],
  ["Venus", 0.72, 250, 0xe0b36a],
  ["Earth", 1, 300, 0x3f97e0],
  ["Mars", 1.52, 345, 0xc8613f],
  ["Jupiter", 5.2, 40, 0xd9a066],
  ["Saturn", 9.5, 110, 0xe6cf8a],
  ["Uranus", 19.2, 200, 0x7fd6df],
  ["Neptune", 30.1, 290, 0x4a6fd8],
];
SIMS["frost-line-disc"] = {
  title: "The frost line",
  run(S) {
    const { T, scene } = S,
      rand = simRandom(21),
      specks = waveDots(T, N10_DISC_SPECKS, 0xffffff, 0.1),
      spin = new T.Group(),
      seeds = Array.from({ length: N10_DISC_SPECKS }, () => ({
        au: Math.exp(Math.log(0.35) + rand() * Math.log(30 / 0.35)),
        a: rand() * WAVE_TAU,
      })),
      colour = new T.Color(),
      rock = new T.Color(0xa07a55),
      ice = new T.Color(0xe9f5ff),
      dryIce = new T.Color(0xb9c6ff),
      water = new T.Mesh(
        new T.TorusGeometry(1, 0.04, 6, 100).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0x66d9ff }),
      ),
      dry = new T.Mesh(
        new T.TorusGeometry(1, 0.04, 6, 100).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xb9a6ff }),
      ),
      ruler = new T.Mesh(
        new T.TorusGeometry(1, 0.035, 6, 100).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xffffff }),
      ),
      waterTag = life4Name(S, "Water ice line", [0, 0.4, 0], 0.42),
      dryTag = life4Name(S, "Dry ice line", [0, 0.4, 0], 0.42),
      rulerTag = life4Name(S, "1 AU", [0, 0.4, 0], 0.42),
      stateTag = life4Name(S, "No ice here", [0, 0.4, 0], 0.42),
      sunBall = simAt(
        new T.Mesh(new T.SphereGeometry(0.34, 20, 14), new T.MeshBasicMaterial({ color: 0xffd34d })),
        0,
        0,
        0,
      ),
      planets = N10_PLANETS.map(([, au, deg, c]) => {
        const rho = n10Across(au),
          m = simShape(T, new T.SphereGeometry(au > 4 ? 0.2 : 0.11, 14, 10), c, [
            Math.cos((deg * Math.PI) / 180) * rho,
            0.05,
            Math.sin((deg * Math.PI) / 180) * rho,
          ]);
        m.visible = false;
        scene.add(m);
        return m;
      }),
      tags = [
        life4Name(S, "4 rocky planets", [0, 0.3, 1.5], 0.42),
        ...N10_PLANETS.slice(4).map(([name, au, deg]) =>
          life4Name(
            S,
            name,
            [
              Math.cos((deg * Math.PI) / 180) * n10Across(au),
              0.5,
              Math.sin((deg * Math.PI) / 180) * n10Across(au) - 0.5,
            ],
            0.42,
          ),
        ),
      ];
    tags.forEach((t) => (t.visible = false));
    life4Name(S, "Distances squashed", [-4.2, 0.2, -5.2], 0.5);
    life4Name(S, "Sun", [0.1, 0.4, -0.7], 0.42);
    spin.add(specks);
    scene.add(spin, sunBall, water, dry, ruler);
    n10Look(S, [0, 17, 6], [0, 0, 0], 11, 26);
    let heat = 1,
      far = 1,
      showPlanets = false;
    const draw = () => {
      const frost = N10_FROST_AU * Math.sqrt(heat),
        dryAt = frost * N10_DRY_ICE_TIMES;
      seeds.forEach(({ au, a }, i) => {
        const rho = n10Across(au),
          cold = au > frost;
        specks.userData.put(i, Math.cos(a) * rho, 0, Math.sin(a) * rho, cold ? (au > dryAt ? 1.5 : 1.25) : 0.6);
        specks.setColorAt(i, colour.copy(au > dryAt ? dryIce : cold ? ice : rock));
      });
      specks.userData.done();
      specks.instanceColor.needsUpdate = true;
      [
        [water, frost, waterTag, -1],
        [dry, dryAt, dryTag, 1],
      ].forEach(([ring, au, tag, side]) => {
        const rho = n10Across(au);
        ring.scale.set(rho, 1, rho);
        tag.position.set(side * (rho * 0.71 + 0.3), 0.4, -rho * 0.71 - 0.4);
      });
      ruler.scale.set(n10Across(far), 1, n10Across(far));
      rulerTag.position.set(n10Across(far) + 0.3, 0.4, 0);
      const kelvin = (280 * Math.pow(heat, 0.25)) / Math.sqrt(far);
      rulerTag.userData.set(`${far < 10 ? far.toFixed(1) : Math.round(far)} AU, ${Math.round(kelvin - 273)} °C`);
      stateTag.userData.set(far < frost ? "No ice here" : "Ice forms here");
      stateTag.position.set(-n10Across(far) - 0.3, 0.4, 0);
      planets.forEach((p) => (p.visible = showPlanets));
      tags.forEach((t) => (t.visible = showPlanets));
      S.say(
        far < frost
          ? "Close to the hot young Sun, ice melts away. Only rock and metal can stick together, so the lumps stay small and rocky."
          : "Beyond the frost line, ice freezes too, so there is much more to stick. Lumps grow big enough to gather gas: giant planets. 1 AU is Earth's distance from the Sun.",
      );
    };
    S.slider("Ruler distance", [0.4, 35, 1, 0.1], " AU", (v) => ((far = v), draw()));
    S.slider("Sun's heat", [0.4, 2, 1, 0.1], "×", (v) => ((heat = v), draw()));
    S.toggle("Planets today", false, (v) => ((showPlanets = v), draw()));
    S.frame((dt) => {
      if (!S.calm) spin.rotation.y += dt * 0.08;
    });
  },
};

// ---------- sky: how the Moon may have been made ----------
const N10_EARTH_R = 1.6;
const N10_THEIA_R = 0.85; // about half the Earth's width, the size of Mars
const N10_DEBRIS = 240;
const N10_MOON_AT = 4.5; // how far from the Earth the Moon ends up in the picture
// how fast something goes round the Earth at a distance r (nearer is faster), in turns of the picture clock
const n10Orbit = (r) => 0.22 * Math.pow(3 / r, 1.5);
SIMS["moon-giant-impact"] = {
  title: "How the Moon may have been made",
  run(S) {
    const { T, scene } = S,
      rand = simRandom(77),
      bits = waveDots(T, N10_DEBRIS, 0xffffff, 0.09),
      earth = simShape(T, new T.SphereGeometry(N10_EARTH_R, 28, 20), 0x3f97e0, [0, 0, 0]),
      theia = simShape(T, new T.SphereGeometry(N10_THEIA_R, 22, 16), 0xe8663d, [0, 0, 0]),
      moon = simShape(T, new T.SphereGeometry(1, 20, 14), 0xb8b8b8, [0, 0, 0]),
      hot = new T.Color(0xff8a2a),
      cool = new T.Color(0xc9c9c9),
      bit = Array.from({ length: N10_DEBRIS }, () => ({
        fate: rand(), // low = goes into the ring, then middle falls back, high flies away
        spread: (rand() - 0.5) * 2.4,
        out: 0.8 + rand() * 1.6,
        ring: 2.2 + rand() * 2.0,
        turn: rand() * WAVE_TAU,
        shake: [(rand() - 0.5) * 0.5, (rand() - 0.5) * 0.5],
      })),
      theiaTag = life4Name(S, "Theia", [0, 0, 0], 0.6),
      moonTag = life4Name(S, "Moon", [0, 0, 0], 0.6),
      debrisTag = life4Name(S, "Hot rock", [0, 0, 0], 0.55),
      clueTag = life4Name(S, "Rock matches", [0, 0, 0], 0.5),
      hitTag = life4Name(S, "Crash!", [0, 0, 0], 0.6);
    scene.add(earth, theia, moon, bits);
    life4Name(S, "Earth", [0, 1.6, 0.3], 0.6);
    n10Look(S, [0, 20, 4.5], [0, 0, 0], 12, 28);
    let angle = 30,
      story = 62,
      twin = false;
    const draw = () => {
      const b = Math.sin((angle * Math.PI) / 180) * (N10_EARTH_R + N10_THEIA_R),
        along = -Math.sqrt((N10_EARTH_R + N10_THEIA_R) ** 2 - b * b),
        facing = Math.atan2(b, along), // the way from the Earth to where Theia touches it
        pull = simSpan(angle, 0, 50), // a glancing blow throws more into orbit
        share = twin ? 0.85 : 0.1 + 0.75 * pull,
        t = story,
        clumped = simEase(t, 72, 100),
        moonAt = -1.9 + (t - 40) * 0.011, // the clump drifts round slowly, kept in the upper half of the picture
        moonSize = 0.55 * Math.cbrt(share / 0.85);
      // Theia flies in along the page and is used up in the crash
      const come = simEase(t, 0, 30);
      theia.visible = !twin && t < 38;
      theia.position.set(along - 9 * (1 - come), 0, b);
      theia.scale.setScalar(1 - simEase(t, 30, 38));
      theiaTag.visible = theia.visible && t < 30;
      theiaTag.position.set(theia.position.x, 1.5, theia.position.z);
      hitTag.visible = !twin && t >= 30 && t < 42;
      hitTag.position.set(Math.cos(facing) * 2.5, 1.2, Math.sin(facing) * 2.5);
      const cx = Math.cos(facing) * N10_EARTH_R * 1.05,
        cz = Math.sin(facing) * N10_EARTH_R * 1.05;
      bits.material.color.copy(hot).lerp(cool, simEase(t, 40, 85));
      let alive = 0;
      bit.forEach((p, i) => {
        const inRing = p.fate < share,
          ringAngle = twin ? p.turn : facing + p.spread * 0.4,
          spin = n10Orbit(p.ring) * 6,
          ring = [
            Math.cos(ringAngle + spin * (twin ? t : t - 40)) * p.ring,
            Math.sin(ringAngle + spin * (twin ? t : t - 40)) * p.ring,
          ],
          clump = [
            Math.cos(moonAt) * N10_MOON_AT + p.shake[0] * (1 - clumped),
            Math.sin(moonAt) * N10_MOON_AT + p.shake[1] * (1 - clumped),
          ];
        let x = 0,
          z = 0,
          size = 1;
        if (twin) {
          if (!inRing) size = 0;
          [x, z] = ring;
          size *= simEase(t, 0, 12);
        } else if (t < 30) size = 0;
        else {
          const splash = [cx + Math.cos(facing + p.spread) * p.out, cz + Math.sin(facing + p.spread) * p.out],
            e1 = simEase(t, 30, 42);
          [x, z] = [simMix(cx, splash[0], e1), simMix(cz, splash[1], e1)];
          if (inRing) {
            const e2 = simEase(t, 40, 58);
            [x, z] = [simMix(x, ring[0], e2), simMix(z, ring[1], e2)];
          } else if (p.fate > 0.93) {
            const e3 = simEase(t, 44, 95);
            [x, z] = [
              simMix(x, x + Math.cos(facing + p.spread) * 9, e3),
              simMix(z, z + Math.sin(facing + p.spread) * 9, e3),
            ];
            size = 1 - e3;
          } else {
            const e3 = simEase(t, 44, 64);
            [x, z] = [simMix(x, 0, e3), simMix(z, 0, e3)];
            size = 1 - simSpan(t, 58, 64);
          }
        }
        if (inRing || twin) [x, z] = [simMix(x, clump[0], clumped), simMix(z, clump[1], clumped)];
        if (size > 0.02) alive++;
        bits.userData.put(i, x, 0, z, Math.max(0.001, size * (inRing || twin ? 1 - 0.7 * clumped : 1)));
      });
      bits.userData.done();
      moon.visible = moonTag.visible = clumped > 0.25;
      moon.scale.setScalar(Math.max(0.001, moonSize * simEase(t, 82, 100)));
      moon.position.set(Math.cos(moonAt) * N10_MOON_AT, 0, Math.sin(moonAt) * N10_MOON_AT);
      moonTag.position.set(moon.position.x, 0.9, moon.position.z + 0.4);
      clueTag.visible = clumped > 0.95;
      clueTag.position.set(moon.position.x, 0.4, moon.position.z + 2.1);
      debrisTag.visible = alive > 20 && t > 44 && t < 72;
      debrisTag.position.set(3.4, 0.4, -3.6);
      S.say(
        twin
          ? t < 72
            ? "Another idea: Earth and the Moon grew side by side from one ring of rock. It struggles to explain the Earth and Moon's spin."
            : "The ring bits clump into a Moon, the same rock as Earth. Scientists still test both ideas."
          : t < 30
            ? "Long ago a young planet the size of Mars, Theia, raced towards the young Earth. Change the angle it hits."
            : t < 45
              ? "Crash! Hot rock from both planets splashes out."
              : t < 72
                ? "Bits with sideways speed circle the Earth in a ring. The rest fall back or fly away."
                : "The ring bits clump into the Moon, made of Earth-like rock. It is the leading idea, not proof.",
      );
    };
    n10Timeline(S, "The story", [0, 100, 62, 1], "", 5, (v) => ((story = v), draw()));
    S.slider("How it hits", [0, 60, 30, 5], "°", (v) => ((angle = v), draw()));
    S.toggle("Other idea: grew together", false, (v) => ((twin = v), draw()));
  },
};
