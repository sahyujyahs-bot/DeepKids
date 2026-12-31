/* 3D scenes, group "next23": insects, heart, blood and breath, and why numbers of animals rise and fall (lists:
   app/content/3d_sims/batch01.md and batch03.md). Engine and the way a scene is written: 12-sim-engine.js. Shared
   pieces: 12-sims-00-shared.js, name tags life4Name and life4Lift (12-sims-life4.js), lifeFlow (12-sims-life.js) and
   waveDots (12-sims-waves.js). Every name here starts with n23. */

// the view for a scene: the camera at `cam` looking at `to`, with the picture lifted into the top of the frame and
// the name tags sized for it. Make all name tags before calling this.
const n23Look = (S, cam, to, near = 5, far = 22) => {
  S.camera.position.set(...cam);
  S.orbit.target.set(...to);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a plain shape with a colour, added to the scene
const n23Add = (S, geo, color, at, extra) => {
  const m = simShape(S.T, geo, color, at, extra);
  S.scene.add(m);
  return m;
};
// a stretched ball
const n23Ball = (S, color, [x, y, z], [sx, sy, sz], extra) => {
  const m = n23Add(S, new S.T.SphereGeometry(1, 24, 16), color, [x, y, z], extra);
  m.scale.set(sx, sy, sz);
  return m;
};
// a thin white line from a name tag to the thing it names, drawn over everything so it is never hidden
const n23Point = (S, from, to) => {
  const line = simRod(S.T, from, to, 0.03, new S.T.MeshBasicMaterial({ color: 0xffffff, depthTest: false }));
  line.renderOrder = 9;
  S.scene.add(line);
  return line;
};

// a small graph drawn with dots on a dark panel at [cx, cy], w across and h up. plot(k, f => height 0 to 1, or null to leave a
// gap) draws line k at its own colour; x(f) and y(v) give places on the graph for names and marks
const n23Graph = (S, [cx, cy], w, h, colors, n = 90) => {
  const { T, scene } = S,
    left = cx - w / 2,
    bottom = cy - h / 2,
    lines = colors.map((c) => {
      const d = waveDots(T, n, c, h * 0.026);
      scene.add(d);
      return d;
    }),
    cursor = n23Add(S, new T.BoxGeometry(0.05, h, 0.05), 0xffffff, [left, cy, 0.12]),
    x = (f) => left + f * w,
    y = (v) => bottom + v * h;
  n23Add(S, new T.BoxGeometry(w + 0.3, h + 0.3, 0.05), 0x0b1224, [cx, cy, -0.05], { transparent: true, opacity: 0.85 });
  n23Add(S, new T.BoxGeometry(w, 0.04, 0.05), 0x8aa0c8, [cx, bottom, 0.05]);
  n23Add(S, new T.BoxGeometry(0.04, h, 0.05), 0x8aa0c8, [left, cy, 0.05]);
  return {
    x,
    y,
    plot(k, fn) {
      for (let i = 0; i < n; i++) {
        const f = i / (n - 1),
          v = fn(f);
        lines[k].userData.put(i, x(f), y(Math.min(1, v ?? 0)), 0.1, v == null || v > 1.03 ? 0.001 : 1);
      }
      lines[k].userData.done();
    },
    at: (f) => (cursor.position.x = x(f)),
  };
};

// the four small animals of "Insect or not": how each is drawn. segs: [along, width, height, which part]; mount and
// feet: where each pair of legs starts and ends along the body
const N23_CRITTERS = {
  ant: {
    segs: [
      [-2.1, 0.5, 0.5, 0],
      [-0.9, 0.62, 0.45, 1],
      [1, 1.15, 0.75, 2],
    ],
    mount: [-1.15, -0.9, -0.65],
    feet: [-1.9, -0.9, 0.1],
    reach: 2.1,
    knee: 1.1,
    size: 1.5,
    feelers: true,
    base: 0x6b4a2f,
    tint: [0xe8663d, 0xf2c94c, 0x4fb0c6],
    names: [
      ["Head", [-2.6, 1.9, 0]],
      ["Middle", [-0.7, 2.4, 0]],
      ["Back", [1.4, 2.0, 0]],
    ],
    say: "Ant: six legs and three body parts, head, middle and back. That makes her an insect.",
  },
  spider: {
    segs: [
      [-0.8, 0.95, 0.7, 0],
      [1, 1.35, 0.95, 1],
    ],
    mount: [-1.2, -1, -0.8, -0.6],
    feet: [-2.7, -1.6, -0.3, 1],
    reach: 2.6,
    knee: 1.7,
    size: 1.25,
    feelers: false,
    base: 0x4a3a52,
    tint: [0xe8a23d, 0x4fb0c6],
    names: [
      ["Front part", [-1.5, 2.2, 0]],
      ["Back part", [1.6, 2.2, 0]],
    ],
    say: "Spider: eight legs and two body parts. She is not an insect. She is an arachnid.",
  },
  worm: {
    rings: { n: 11, from: -3.2, to: 3.2, r: 0.5, legs: false },
    size: 1.2,
    base: 0xc98b8b,
    tint: [0xb388eb],
    names: [["Soft rings", [0, 1.5, 0]]],
    say: "Earthworm: no legs at all, just a long body of soft rings. Not an insect.",
  },
  centipede: {
    rings: { n: 9, from: -2.6, to: 3.2, r: 0.4, legs: true },
    head: [-3.4, 0.55],
    size: 1,
    base: 0x8a4a2a,
    tint: [0xe8663d, 0x4fb0c6],
    names: [
      ["Head", [-3.4, 1.6, 0]],
      ["Many rings", [0.4, 1.4, 0]],
    ],
    say: "Centipede: a pair of legs on every ring, far more than six. Not an insect.",
  },
};
// draws one small animal; gives the group, a material for each part, and its legs (a material and the foot of each)
function n23Critter(T, c) {
  const g = new T.Group(),
    parts = c.tint.map(() => simMat(T, c.base, 0.6)),
    legs = [],
    blob = (x, rx, ry, rz, p) => {
      const m = new T.Mesh(new T.SphereGeometry(1, 20, 14), parts[p]);
      m.scale.set(rx, ry, rz);
      m.position.set(x, ry + 0.1, 0);
      g.add(m);
    },
    leg = (xm, xf, side, reach, up) => {
      const mat = simMat(T, 0x2e2218, 0.6),
        foot = new T.Vector3(xf, 0.06, side * reach);
      g.add(
        simRod(T, [xm, 0.5, side * 0.3], [(xm + xf) / 2, up, side * reach * 0.55], 0.075, mat),
        simRod(T, [(xm + xf) / 2, up, side * reach * 0.55], [xf, 0.06, side * reach], 0.06, mat),
      );
      legs.push({ mat, foot });
    };
  if (c.segs) {
    c.segs.forEach(([x, w, h, p]) => blob(x, w, h, h, p));
    c.mount.forEach((xm, i) => [1, -1].forEach((side) => leg(xm, c.feet[i], side, c.reach, c.knee)));
    if (c.feelers)
      [1, -1].forEach((side) =>
        g.add(simRod(T, [-2.5, 0.8, side * 0.2], [-3.6, 1.7, side * 0.7], 0.04, simMat(T, 0x2e2218, 0.6))),
      );
  } else {
    const { n, from, to, r, legs: pairs } = c.rings;
    if (c.head) blob(c.head[0], 0.55, 0.5, 0.5, 0);
    for (let i = 0; i < n; i++) {
      const x = from + ((to - from) * i) / (n - 1);
      blob(x, r * 0.62, r, r, c.head ? 1 : 0);
      if (pairs) [1, -1].forEach((side) => leg(x, x + 0.2, side, 1.5, 0.95));
    }
    if (c.head)
      [1, -1].forEach((side) =>
        g.add(simRod(T, [-3.8, 0.8, side * 0.2], [-4.6, 1.5, side * 0.6], 0.04, simMat(T, 0x2e2218, 0.6))),
      );
  }
  return { g, parts, legs };
}
SIMS["insect-or-not"] = {
  title: "Insect or not?",
  run(S) {
    const { T, scene } = S,
      numbers = Array.from({ length: 20 }, () => life4Name(S, "00", [0, -9, 0], 0.8)),
      partTags = [0, 1, 2].map(() => life4Name(S, "Many rings", [0, -9, 0], 0.62));
    let crit = null,
      kind = "ant",
      count = 3,
      parts = true;
    const show = () => {
      const c = N23_CRITTERS[kind];
      crit?.g.removeFromParent();
      crit = n23Critter(T, c);
      crit.g.scale.setScalar(c.size);
      scene.add(crit.g);
      crit.parts.forEach((m, i) => m.color.set(parts ? c.tint[i] : c.base));
      crit.legs.forEach((l, i) => l.mat.color.set(i < count ? 0xffd23f : 0x2e2218));
      numbers.forEach((tag, i) => {
        const l = crit.legs[i];
        tag.visible = !!l && i < count;
        if (l) {
          tag.userData.set(String(i + 1));
          tag.position.set(l.foot.x * c.size, 0.7, (l.foot.z + Math.sign(l.foot.z) * 0.45) * c.size);
        }
      });
      partTags.forEach((tag, i) => {
        const n = c.names[i];
        tag.visible = parts && !!n;
        if (n) tag.userData.set(n[0]), tag.position.set(...n[1].map((v) => v * c.size));
      });
      S.say(c.say);
    };
    n23Look(S, [0, 6, 9.5], [0, 0.3, 0.4], 6, 18);
    lifeButtons(S, [
      ["Ant", () => ((kind = "ant"), show())],
      ["Spider", () => ((kind = "spider"), show())],
      ["Worm", () => ((kind = "worm"), show())],
      ["Centipede", () => ((kind = "centipede"), show())],
    ]);
    S.slider("Count legs", [0, 18, 3, 1], "", (v) => ((count = v), show()));
    S.toggle("Name the parts", true, (on) => ((parts = on), show()));
  },
};

// "Insect inside": a grasshopper-shaped body that can be seen through, with air tubes, heart and gut
SIMS["insect-inside"] = {
  title: "Inside an insect",
  run(S) {
    const { T, scene } = S,
      skin = [
        n23Ball(S, 0x6d8f3c, [-3.6, 0.2, 0], [0.95, 0.8, 0.8], { transparent: true }),
        n23Ball(S, 0x6d8f3c, [-1.5, 0.1, 0], [1.4, 0.9, 0.85], { transparent: true }),
        n23Ball(S, 0x6d8f3c, [1.6, 0, 0], [2.6, 0.8, 0.75], { transparent: true }),
      ],
      tubeMat = simMat(T, 0x9ad0ec, 0.5),
      air = new T.Group(),
      heart = new T.Group(),
      gut = new T.Group(),
      holes = [-1.9, -1.1, -0.2, 0.7, 1.5, 2.3, 3.1],
      tags = {
        skin: life4Name(S, "Hard skin", [3.5, 1.7, 0.9]),
        brain: life4Name(S, "Brain", [-3.8, 1.6, 0.9]),
        heart: life4Name(S, "Heart tube", [0.4, 1.6, 0.9]),
        holes: life4Name(S, "Air holes", [-1.5, -1.7, 1.4]),
        air: life4Name(S, "Air tubes", [1.2, -1.7, 1.4]),
        gut: life4Name(S, "Gut", [3.6, -1.7, 1.4]),
      },
      flow = lifeFlow(S, {
        color: 0xbfe9ff,
        size: 0.32,
        speed: 0.22,
        max: 40,
        pathOf: (i) => {
          const x = holes[i % holes.length];
          return [
            [x, -0.3, 2.4],
            [x, -0.3, 0.8],
            [x, -0.3, 0.2],
            [x + (i % 3 === 0 ? 0.6 : -0.6), 0.25 + (i % 2) * 0.2, 0],
          ];
        },
      });
    let note = "air",
      layers = { air: true, heart: true, gut: true };
    n23Ball(S, 0xe8a0c8, [-3.7, 0.4, 0], [0.4, 0.35, 0.35]);
    const spots = holes.map((x) => n23Ball(S, 0x111111, [x, -0.3, 0.8], [0.12, 0.12, 0.06])),
      beat = n23Add(S, new T.CylinderGeometry(0.13, 0.13, 4.8, 12), 0xe74c3c, [0.6, 0.62, 0]);
    beat.rotation.z = Math.PI / 2;
    heart.add(beat);
    gut.add(
      simTube(
        T,
        [
          [-3.4, 0, 0],
          [-2.2, -0.1, 0],
          [0, 0.15, 0],
          [2, -0.1, 0],
          [4, -0.05, 0],
        ],
        0.22,
        simMat(T, 0xc5d86d, 0.6),
      ),
    );
    air.add(
      simRod(T, [-2.2, -0.3, 0.2], [3.4, -0.3, 0.2], 0.1, tubeMat),
      ...holes.flatMap((x) => [
        simRod(T, [x, -0.3, 0.8], [x, -0.3, 0.2], 0.06, tubeMat),
        simRod(T, [x, -0.3, 0.2], [x + 0.35, 0.3, 0], 0.045, tubeMat),
        simRod(T, [x, -0.3, 0.2], [x - 0.35, 0.3, 0], 0.045, tubeMat),
      ]),
    );
    scene.add(air, heart, gut);
    // legs and feelers, so it looks like an insect
    const legMat = simMat(T, 0x4d6a26, 0.6);
    [-2, -1.3, 0.1].forEach((x, i) =>
      scene.add(
        simRod(T, [x, -0.6, 0.5], [x + (i - 1) * 0.5, -1.2, 0.9], 0.11, legMat),
        simRod(T, [x + (i - 1) * 0.5, -1.2, 0.9], [x + (i - 1) * 1, -2, 0.9], 0.08, legMat),
      ),
    );
    scene.add(simRod(T, [-4.3, 0.8, 0.2], [-5.2, 1.7, 0.4], 0.04, legMat));
    const draw = () => {
      air.visible = layers.air;
      spots.forEach((s) => (s.visible = layers.air));
      flow.obj.visible = layers.air;
      tags.holes.visible = tags.air.visible = layers.air;
      heart.visible = tags.heart.visible = layers.heart;
      gut.visible = tags.gut.visible = layers.gut;
      S.say(
        {
          air: "Air goes in at tiny holes along the sides and down tubes to every part. The tubes carry the air, not the blood.",
          heart:
            "The heart is a long tube along the back. It pushes blood slowly forward. The blood does not carry air.",
          gut: "Food goes along the gut from the mouth to the back end.",
          skin: "The hard skin is the skeleton, worn on the outside. Slide to see through it.",
        }[note],
      );
    };
    n23Look(S, [0, 1.2, 11], [-0.3, 0.1, 0], 7, 18);
    S.slider("See inside", [0, 1, 0.6, 0.05], "", (v) => {
      skin.forEach((m) => {
        m.material.opacity = 1 - v * 0.88;
        m.material.depthWrite = v < 0.1;
      });
      note = "skin";
      draw();
    });
    S.slider("Air flow", [0, 40, 24, 1], "", (v) => flow.count(v));
    S.toggle("Air tubes", true, (on) => ((layers.air = on), (note = "air"), draw()));
    S.toggle("Heart", true, (on) => ((layers.heart = on), (note = "heart"), draw()));
    S.toggle("Gut", true, (on) => ((layers.gut = on), (note = "gut"), draw()));
    S.frame((dt, t) => {
      flow.place(t);
      beat.scale.set(
        1 + (S.calm ? 0 : 0.35 * Math.max(0, Math.sin(t * 5))),
        1,
        1 + (S.calm ? 0 : 0.35 * Math.max(0, Math.sin(t * 5))),
      );
    });
    note = "air";
    draw();
  },
};

// "A bee carries pollen": four flowers in a row; a bee with hair (or without) visits them one after another
SIMS["pollen-carrier"] = {
  title: "A bee carries pollen",
  run(S) {
    const { T, scene } = S,
      xs = [-4.2, -1.4, 1.4, 4.2],
      green = simMat(T, 0x4d8a3a, 0.7),
      mk = (g, geo, color, [x, y, z], [sx, sy, sz] = [1, 1, 1]) => {
        const m = simShape(T, geo, color, [x, y, z]);
        m.scale.set(sx, sy, sz);
        g.add(m);
        return m;
      },
      ball = new T.SphereGeometry(1, 14, 10),
      flowers = xs.map((x) => {
        const g = new T.Group();
        g.position.set(x, 0.6, 0);
        for (let i = 0; i < 8; i++) {
          const a = (i / 8) * Math.PI * 2,
            petal = mk(g, ball, 0xff8fb8, [Math.cos(a) * 0.82, Math.sin(a) * 0.82, 0], [0.5, 0.26, 0.08]);
          petal.rotation.z = a;
        }
        mk(g, ball, 0x8b5a2b, [0, 0, 0.02], [0.5, 0.5, 0.1]);
        for (let i = 0; i < 6; i++) {
          const a = (i / 6) * Math.PI * 2;
          mk(g, ball, 0xffd23f, [Math.cos(a) * 0.5, Math.sin(a) * 0.5, 0.14], [0.12, 0.12, 0.12]);
        }
        const stigma = mk(g, ball, 0x2e9d5a, [0, 0, 0.2], [0.2, 0.2, 0.22]),
          grains = waveDots(T, 10, 0xffc400, 0.07);
        grains.position.set(0, 0, 0.3);
        g.add(grains);
        scene.add(g, simRod(T, [x, -3, -0.1], [x, -0.4, -0.1], 0.09, green));
        return { grains, stigma };
      }),
      bee = new T.Group(),
      hairGeo = new T.ConeGeometry(0.035, 0.24, 6),
      hairs = new T.InstancedMesh(hairGeo, simMat(T, 0xd9b95a, 0.8), 80),
      load = waveDots(T, 24, 0xffc400, 0.1),
      onBee = (k, n) => {
        // a point k of n on the bee's body (spread out like a sunflower head)
        const y = 1 - (2 * (k + 0.5)) / n,
          r = Math.sqrt(1 - y * y),
          a = k * 2.399963;
        return new T.Vector3(Math.cos(a) * r * 0.78, y * 0.52, Math.sin(a) * r * 0.52);
      },
      m4 = new T.Matrix4(),
      tags = {
        count: life4Name(S, "Pollinated: 0", [0, -1.5, 0.5]),
        bee: life4Name(S, "Hairy bee", [0, 2, 1.2]),
        pollen: life4Name(S, "Pollen", [xs[0] - 0.2, 2.8, 0.5]),
        stigma: life4Name(S, "Stigma", [xs[1] + 0.2, 2.8, 0.5]),
      };
    mk(bee, ball, 0xf2c94c, [0, 0, 0], [0.78, 0.52, 0.52]);
    [-0.25, 0.25].forEach((x) => mk(bee, ball, 0x222222, [x, 0, 0], [0.11, 0.54, 0.54]));
    mk(bee, ball, 0x222222, [0.95, 0.05, 0], [0.3, 0.3, 0.3]);
    [1, -1].forEach((side) => {
      const w = mk(bee, ball, 0xdff4ff, [-0.1, 0.55, side * 0.4], [0.6, 0.05, 0.3]);
      w.rotation.x = side * 0.5;
      w.material.transparent = true;
      w.material.opacity = 0.6;
    });
    for (let i = 0; i < 80; i++) {
      const p = onBee(i, 80),
        up = new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), p.clone().normalize());
      hairs.setMatrixAt(i, m4.compose(p.clone().multiplyScalar(1.02), up, new T.Vector3(1, 1, 1)));
    }
    bee.add(hairs, load);
    bee.scale.setScalar(1.25);
    scene.add(bee);
    n23Point(S, [xs[0] - 0.2, 2.6, 0.5], [xs[0] + 0.5, 1.0, 0.3]);
    n23Point(S, [xs[1] + 0.2, 2.6, 0.5], [xs[1], 0.7, 0.3]);
    let fuzz = 0.9,
      trip = 2.4,
      playing = !S.calm,
      auto = false;
    const draw = () => {
      const cap = Math.round(2 + fuzz * 22),
        got = [],
        last = Math.floor(trip + 1e-6);
      let carried = 0;
      for (let k = 0; k <= last; k++) {
        got[k] = k ? Math.round(carried * 0.45) : 0; // what the stigma gets from the bee's body
        carried = cap;
      }
      flowers.forEach((f, k) => {
        const n = got[k] || 0;
        for (let i = 0; i < 10; i++) {
          const a = i * 0.63;
          f.grains.userData.put(i, Math.cos(a) * 0.28, Math.sin(a) * 0.28, 0, i < n ? 1 : 0.001);
        }
        f.grains.userData.done();
        f.stigma.material.color.set(n >= 3 ? 0xffe066 : 0x2e9d5a);
      });
      const done = got.filter((n) => n >= 3).length,
        hold = Math.min(24, last >= 0 ? carried : 0),
        frac = trip - last,
        near = Math.min(trip, 3),
        x = simMix(xs[0], xs[3], near / 3);
      for (let i = 0; i < 24; i++) {
        const p = onBee(i, 24).multiplyScalar(1.08);
        load.userData.put(i, p.x, p.y, p.z, i < hold ? 1 : 0.001);
      }
      load.userData.done();
      hairs.count = Math.round(fuzz * 80);
      bee.position.set(x, 0.6 + 0.9 * Math.sin(Math.PI * (last < 3 ? frac : 0)) + 0.15, 1.1);
      tags.bee.userData.set(fuzz < 0.15 ? "Smooth bee" : "Hairy bee");
      tags.bee.position.set(x, bee.position.y + 1.2, 1.1);
      tags.count.userData.set(`Pollinated: ${done}`);
      S.say(
        done
          ? `${fuzz < 0.15 ? "A smooth bee" : "The hairs"} ${fuzz < 0.15 ? "carries only a few grains" : "trap many grains"} and drop some on the stigma. ${done} flower${done > 1 ? "s" : ""} pollinated so far.`
          : "The bee takes pollen from a flower and brushes it on the next one. A flower needs a few grains on the stigma.",
      );
    };
    n23Look(S, [0, 0.8, 12.5], [0, 0.3, 0], 7, 18);
    const tripS = S.slider("Bee's trip", [0, 3, 2.4, 0.05], "", (v) => {
      if (!auto) playing = false;
      trip = v;
      draw();
    });
    S.slider("Bee's hair", [0, 1, 0.9, 0.05], "", (v) => ((fuzz = v), draw()));
    S.buttons([["Fly again", () => ((playing = !S.calm), (auto = true), tripS.set(0), (auto = false))]]);
    S.frame((dt) => {
      if (!playing) return;
      auto = true;
      tripS.set(trip + dt * 0.35 > 3 ? 0 : trip + dt * 0.35);
      auto = false;
    });
  },
};

// "The queen starts a colony": a cut-open nest, months from 0 to 12
SIMS["colony-begins"] = {
  title: "How an ant colony begins",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(23),
      // the rooms: where, how big, and from which month they exist
      rooms = [
        { at: [-1.2, -1.4], r: 1.1, from: 0, name: "Queen's room" },
        { at: [2.6, -1.8], r: 1.15, from: 2.6, name: "Nursery" },
        { at: [-3.4, -2.9], r: 1.05, from: 4.5, name: "Food store" },
        { at: [0.9, -3.4], r: 1.0, from: 8, name: "New room" },
      ],
      links = [
        [
          [-1.2, 0.1],
          [-1.2, -1.4],
        ],
        [
          [-1.2, -1.4],
          [2.6, -1.8],
        ],
        [
          [-1.2, -1.4],
          [-3.4, -2.9],
        ],
        [
          [2.6, -1.8],
          [0.9, -3.4],
        ],
      ],
      dark = simMat(T, 0x35200f, 0.9),
      roomMeshes = rooms.map((r) => n23Ball(S, 0x35200f, [r.at[0], r.at[1], 0.45], [r.r, r.r * 0.7, 0.3])),
      linkMeshes = links.map(([a, b]) => {
        const m = simRod(T, [...a, 0.45], [...b, 0.45], 0.2, dark);
        scene.add(m);
        return m;
      }),
      slots = (n, k) => Array.from({ length: n }, () => [(rnd() - 0.5) * 1.5 * k, (rnd() - 0.5) * 1.0 * k]),
      eggs = waveDots(T, 14, 0xffffff, 0.12),
      grubs = waveDots(T, 12, 0xf5e6b8, 0.17),
      pupae = waveDots(T, 8, 0xd9b87a, 0.2),
      workers = waveDots(T, 48, 0xc2562a, 0.16),
      queen = n23Ball(S, 0xd4a017, [0, 0, 0.7], [0.45, 0.3, 0.3]),
      off = slots(64, 0.9),
      tags = {
        queen: life4Name(S, "Queen", [0, 0, 1]),
        eggs: life4Name(S, "Eggs", [0, 0, 1]),
        grubs: life4Name(S, "Grubs", [0, 0, 1]),
        pupae: life4Name(S, "Cocoons", [0, 0, 1]),
        workers: life4Name(S, "Workers", [0, 0, 1]),
      };
    scene.add(eggs, grubs, pupae, workers);
    n23Add(S, new T.BoxGeometry(11, 4.4, 1), 0x7a5230, [0, -2.3, 0]);
    n23Add(S, new T.BoxGeometry(11, 0.3, 1.1), 0x5a9e3a, [0, 0, 0]);
    let month = 7;
    const put = (dots, list) => {
      for (let i = 0; i < dots.count; i++) {
        const p = list[i];
        p ? dots.userData.put(i, p[0], p[1], 0.65) : dots.userData.put(i, 0, -99, 0, 0.001);
      }
      dots.userData.done();
    };
    const draw = (t = 0) => {
      const m = month,
        here = rooms.map((r) => m >= r.from),
        open = rooms.filter((r, i) => here[i]),
        n = {
          eggs: m < 0.4 ? 0 : Math.min(14, Math.round(4 + m * 1.2)),
          grubs: m < 1.2 ? 0 : Math.min(12, Math.round((m - 1) * 3)),
          pupae: m < 2 ? 0 : Math.min(8, Math.round((m - 1.8) * 3)),
          workers: m < 2.6 ? 0 : Math.min(48, Math.round(2.2 * (m - 2.2) ** 1.5)),
        },
        nursery = here[1] ? rooms[1] : rooms[0],
        inRoom = (r, i, k) => [r.at[0] + off[i][0] * k, r.at[1] + off[i][1] * k],
        outCount = Math.min(8, Math.max(0, Math.floor((n.workers - 4) / 2)));
      roomMeshes.forEach((r, i) => (r.visible = here[i]));
      linkMeshes.forEach((l, i) => (l.visible = i === 0 || here[i]));
      const q = m < 0.4 ? [-1.2, -0.5] : inRoom(rooms[0], 0, 0.5);
      queen.position.set(q[0], q[1], 0.7);
      put(
        eggs,
        Array.from({ length: n.eggs }, (_, i) => inRoom(rooms[0], i + 1, 0.75)),
      );
      put(
        grubs,
        Array.from({ length: n.grubs }, (_, i) => inRoom(nursery, i + 14, 0.85)),
      );
      put(
        pupae,
        Array.from({ length: n.pupae }, (_, i) => inRoom(nursery, i + 30, 0.85)),
      );
      const outside = Array.from({ length: outCount }, (_, i) => [
        -4.6 + i * 1.1 + (S.calm ? 0 : Math.sin(t * 2 + i) * 0.15),
        0.28,
      ]);
      put(
        workers,
        Array.from({ length: n.workers }, (_, i) =>
          i < outCount
            ? outside[i]
            : inRoom(open[1 + ((i - outCount) % Math.max(1, open.length - 1))] || open[0], i + 2, 0.9),
        ),
      );
      const at = (tag, x, y, show) => ((tag.visible = show), tag.position.set(x, y, 1));
      at(tags.queen, q[0] - 1.2, q[1] + 0.9, true);
      at(tags.eggs, rooms[0].at[0] + 0.3, rooms[0].at[1] - 1.1, n.eggs > 0);
      at(tags.grubs, nursery.at[0] - 0.3, nursery.at[1] + 1.0, n.grubs > 0);
      at(tags.pupae, nursery.at[0] + 0.3, nursery.at[1] - 1.1, n.pupae > 0);
      at(
        tags.workers,
        outCount > 0 ? -3.3 : rooms[0].at[0] - 2,
        outCount > 0 ? 0.95 : rooms[0].at[1] - 0.9,
        n.workers > 0,
      );
      S.say(
        m < 0.4
          ? "A new queen digs a small room all alone. Many queens live on their own body fat while they wait."
          : m < 2.6
            ? "She lays eggs. Eggs become grubs, then cocoons. She feeds the grubs herself, so the first workers are small."
            : m < 5
              ? "Workers have hatched. They dig new rooms, bring food and look after the grubs. The queen can just lay eggs."
              : "More workers, more rooms. The numbers are only to show the idea: each kind of ant is different.",
      );
    };
    n23Look(S, [0, -1.2, 12.5], [0, -1.6, 0], 8, 20);
    S.slider("Months", [0, 12, 7, 0.1], "", (v) => ((month = v), draw()));
    S.frame((dt, t) => !S.calm && draw(t));
  },
};

// "Your pulse and your breath": the heart beats and the lungs fill at a pace the child chooses
const N23_PACES = [
  ["Asleep", 65, 12],
  ["Sitting", 85, 16],
  ["Walking", 110, 24],
  ["Running", 160, 40],
];
SIMS["pulse-detective"] = {
  title: "Your pulse and your breath",
  run(S) {
    const { T, scene } = S,
      dots = waveDots(T, 110, 0xff6b6b, 0.085),
      heart = new T.Group(),
      lungs = [-1, 1].map((side) =>
        n23Ball(S, 0xf0a0a8, [side * 2.2, 0.7, 0], [1.1, 1.65, 0.8], { transparent: true, opacity: 0.9 }),
      ),
      tags = {
        heart: life4Name(S, "Heart: 85 beats a minute", [0, -1.7, 0.8]),
        lungs: life4Name(S, "Lungs: 16 breaths a minute", [0, 3.4, 0.8]),
        line: life4Name(S, "Pulse line", [-3.4, -4.1, 0.8]),
      },
      pace = N23_PACES;
    heart.add(
      simAt(new T.Mesh(new T.SphereGeometry(1, 24, 16), simMat(T, 0xc0392b, 0.55)), 0, 0, 0),
      simRod(T, [-0.3, 0.8, 0], [-0.5, 1.8, 0], 0.22, simMat(T, 0xa93226, 0.6)),
      simRod(T, [0.25, 0.8, 0], [0.6, 1.6, 0], 0.2, simMat(T, 0xd35447, 0.6)),
    );
    heart.children[0].scale.set(0.9, 1.1, 0.8);
    heart.position.set(0, -0.2, 0.7);
    heart.rotation.z = 0.25;
    scene.add(
      dots,
      heart,
      simRod(T, [0, 3, 0], [0, 1.2, 0], 0.15, simMat(T, 0xdcdce8, 0.6)),
      simRod(T, [0, 1.3, 0], [-1.7, 1.2, 0], 0.1, simMat(T, 0xdcdce8, 0.6)),
      simRod(T, [0, 1.3, 0], [1.7, 1.2, 0], 0.1, simMat(T, 0xdcdce8, 0.6)),
      simRod(T, [-4.8, -3.1, 0], [4.8, -3.1, 0], 0.025, new T.MeshBasicMaterial({ color: 0x8aa0c8 })),
    );
    let level = 1.6;
    const bpm = () => simMix(pace[Math.floor(level)][1], pace[Math.min(3, Math.floor(level) + 1)][1], level % 1),
      breaths = () => simMix(pace[Math.floor(level)][2], pace[Math.min(3, Math.floor(level) + 1)][2], level % 1),
      draw = (t = 0) => {
        const beat = 60 / bpm(),
          bs = 60 / breaths(),
          pulse = (tt) => Math.exp(-(((((tt % beat) + beat) % beat) / 0.1) ** 2));
        heart.scale.setScalar(1 + 0.16 * pulse(S.calm ? 0.1 : t));
        const b = 1 + 0.2 * (S.calm ? 0.5 : 0.5 - 0.5 * Math.cos((t * Math.PI * 2) / bs));
        lungs.forEach((l) => l.scale.set(1.1 * b, 1.65 * b, 0.8 * b));
        for (let i = 0; i < 110; i++) {
          const x = -4.6 + (i * 9.2) / 109,
            age = (4.6 - x) / 2.2;
          dots.userData.put(i, x, -3.1 + 0.9 * pulse((S.calm ? 0 : t) - age), 0);
        }
        dots.userData.done();
      },
      say = () => {
        const [name] = pace[Math.round(level)];
        tags.heart.userData.set(`Heart: ${Math.round(bpm())} beats a minute`);
        tags.lungs.userData.set(`Lungs: ${Math.round(breaths())} breaths a minute`);
        S.say(
          Math.round(level) === 1
            ? "Sitting: find your pulse on your wrist. Count for 15 seconds, then times four. Muscles at rest need little oxygen."
            : `${name}: the heart and lungs go at their own pace. Busy muscles need more oxygen, so both speed up together.`,
        );
      };
    n23Look(S, [0, 0.3, 16], [0, 0, 0], 9, 24);
    const act = S.slider("How busy", [0, 3, 1.6, 0.05], "", (v) => ((level = v), say()));
    S.buttons(pace.map(([name], i) => [name, () => act.set(i)]));
    S.frame((dt, t) => draw(t));
  },
};

// "The great swap in the lungs": one air bag cut in half, with a thin blood vessel wrapped round it
SIMS["great-swap"] = {
  title: "The great swap in the lungs",
  run(S) {
    const { T, scene } = S,
      wall = n23Ball(S, 0xff9aa8, [0, 0.5, 0], [2.1, 2.1, 2.1], { transparent: true, opacity: 0.3, depthWrite: false }),
      vesselMat = simMat(T, 0xb83a3e, 0.5, { transparent: true, opacity: 0.6, depthWrite: false }),
      vessel = new T.Mesh(new T.BufferGeometry(), vesselMat),
      cellsDark = waveDots(T, 16, 0x6b1218, 0.2),
      cellsBright = waveDots(T, 16, 0xff3b30, 0.2),
      oxygen = waveDots(T, 30, 0x66ccff, 0.13),
      carbon = waveDots(T, 14, 0x9aa0a6, 0.15),
      rnd = simRandom(5),
      homes = Array.from({ length: 44 }, () => {
        const a = rnd() * 6.28,
          b = Math.acos(2 * rnd() - 1),
          r = 0.4 + rnd() * 1.1;
        return [Math.sin(b) * Math.cos(a) * r, 0.5 + Math.cos(b) * r, Math.sin(b) * Math.sin(a) * r, rnd()];
      }),
      cells = Array.from({ length: 16 }, (_, i) => i / 16),
      tags = {
        sac: life4Name(S, "Air sac", [-3.9, 3.2, 0.5]),
        wall: life4Name(S, "Wall", [3.7, 3.2, 0.5]),
        vessel: life4Name(S, "Blood vessel", [4.0, -2.6, 0.5]),
        o2: life4Name(S, "Oxygen", [-4.4, -2.1, 0.5]),
        co2: life4Name(S, "Carbon dioxide", [-3.6, -3.0, 0.5]),
        speed: life4Name(S, "Swap: quick", [0, -3.5, 0.5]),
      };
    n23Ball(S, 0x66ccff, [-5.5, -2.1, 0.5], [0.2, 0.2, 0.2]);
    n23Ball(S, 0x9aa0a6, [-5.5, -3.0, 0.5], [0.2, 0.2, 0.2]);
    n23Ball(S, 0x9fd8ff, [0, 0.5, 0], [2, 2, 2], { transparent: true, opacity: 0.22, depthWrite: false });
    n23Point(S, [-3.3, 3.0, 0.5], [-0.9, 1.4, 0.8]);
    n23Point(S, [3.3, 3.0, 0.5], [1.5, 2.0, 0.3]);
    n23Point(S, [3.7, -2.4, 0.5], [2.3, -1.2, 0.3]);
    scene.add(vessel, cellsDark, cellsBright, oxygen, carbon);
    let curve = null,
      thick = 1,
      height = 0,
      rate = 1;
    const wallOf = () => 0.05 + (thick - 1) * 0.07,
      path = (w) => {
        const R = 2 + w + 0.25;
        return Array.from({ length: 41 }, (_, i) => {
          const s = (i / 40) * 2 - 1,
            h = s * 2.1,
            r = Math.sqrt(Math.max(0.05, R * R - h * h));
          return new T.Vector3(r * Math.cos(s * 7), 0.5 + h, r * Math.sin(s * 7));
        });
      },
      rebuild = () => {
        const w = wallOf();
        curve = new T.CatmullRomCurve3(path(w));
        simReshape(vessel, new T.TubeGeometry(curve, 160, 0.17, 8));
        wall.scale.setScalar(2 + w);
      },
      draw = (time = 0) => {
        const clock = S.calm ? 0 : time,
          done = simMix(0.9, 0.12, simClamp(rate));
        cells.forEach((c, i) => {
          const u = (c + clock * 0.06) % 1,
            p = curve.getPointAt(u),
            bright = u > done;
          cellsDark.userData.put(i, p.x, p.y, p.z, bright ? 0.001 : 1);
          cellsBright.userData.put(i, p.x, p.y, p.z, bright ? 1 : 0.001);
        });
        cellsDark.userData.done();
        cellsBright.userData.done();
        const outer = 2 + wallOf(),
          nOx = Math.round(30 * Math.exp(-height / 8000));
        homes.forEach(([x, y, z, ph], i) => {
          const u = (ph + clock * rate * 0.16) % 1,
            len = Math.hypot(x, y - 0.5, z) || 1,
            sc = [x / len, (y - 0.5) / len, z / len],
            toward = (k) => [sc[0] * k, 0.5 + sc[1] * k, sc[2] * k];
          const jig = S.calm ? 0 : Math.sin(clock * 3 + i * 7) * 0.05;
          if (i < 30) {
            // oxygen: from inside the bag, through the wall, into the blood
            const k = u < 0.5 ? simMix(len, 2, u * 2) : simMix(2, outer + 0.3, (u - 0.5) * 2),
              q = toward(k);
            oxygen.userData.put(i, q[0] + jig, q[1] + jig, q[2], i < nOx && u < 0.95 ? 1 : 0.001);
          } else {
            // carbon dioxide: from the blood, through the wall, into the bag
            const j = i - 30,
              k = u < 0.5 ? simMix(outer + 0.3, 2, u * 2) : simMix(2, len * 0.6, (u - 0.5) * 2),
              q = toward(k);
            carbon.userData.put(j, q[0] + jig, q[1] + jig, q[2], 1);
          }
        });
        oxygen.userData.done();
        carbon.userData.done();
      },
      say = () => {
        rate = Math.exp(-height / 8000) / (1 + (wallOf() - 0.05) * 9);
        tags.speed.userData.set(rate > 0.66 ? "Swap: quick" : rate > 0.33 ? "Swap: slower" : "Swap: slow");
        S.say(
          height > 3000
            ? "High up the air holds less oxygen, so fewer dots can cross each moment. Mountain climbers breathe faster to make up for it."
            : thick > 3
              ? "A thick wall is hard to cross, so the swap is slow. Real walls are far thinner than a hair."
              : "Oxygen crosses the thin wall into the blood, and carbon dioxide crosses the other way. Dots are for show, not a true count.",
        );
      };
    rebuild();
    n23Look(S, [0, 1.6, 13], [0, 0.4, 0], 8, 20);
    S.slider("Wall", [1, 8, 1, 0.25], "", (v) => ((thick = v), rebuild(), say()));
    S.slider("Mountain", [0, 8000, 0, 250], " m", (v) => ((height = v), say()));
    S.frame((dt, t) => draw(t));
    say();
    draw();
  },
};

// "Three heart plans": a fish, a frog and a person drawn as a pipe diagram; each point of a path is [across, up, how much
// oxygen the blood holds (0 to 1)]. Rooms are [across, up, size].
const N23_PLANS = {
  fish: {
    heart: "Heart: 2 rooms",
    organs: [
      ["Gills", [0, 2.6]],
      ["Body", [0, -3.3]],
    ],
    rooms: [
      [0, -1, 0.45],
      [0, 0.4, 0.55],
    ],
    path: [
      [0, -1, 0],
      [0, 0.4, 0],
      [-1.7, 1, 0],
      [-1.7, 1.7, 0.15],
      [0, 2.6, 0.5],
      [1.7, 1.7, 1],
      [2.3, -1.4, 1],
      [0, -3.3, 0.5],
    ],
    say: "Fish: one loop. Blood goes heart, gills, body, heart. It passes through the heart once on each lap.",
  },
  frog: {
    heart: "Heart: 3 rooms",
    organs: [
      ["Lungs, skin", [0, 2.6]],
      ["Body", [0, -3.3]],
    ],
    rooms: [
      [-0.9, 0.4, 0.38],
      [0.9, 0.4, 0.38],
      [0, -1, 0.62],
    ],
    path: [
      [-0.9, 0.4, 0],
      [0, -1, 0.1],
      [-1.7, -0.3, 0.1],
      [-1.7, 1.5, 0.15],
      [0, 2.6, 0.55],
      [1.7, 1.5, 1],
      [0.9, 0.4, 1],
      [0, -1, 0.7],
      [1.7, -1.6, 0.7],
      [0, -3.3, 0.35],
      [-2.6, -2.2, 0],
      [-2.6, 0.35, 0],
    ],
    say: "Frog: two loops but one big room at the bottom. Blood passes it twice, and a little rich and poor blood mix there.",
  },
  person: {
    heart: "Heart: 4 rooms",
    organs: [
      ["Lungs", [0, 2.6]],
      ["Body", [0, -3.3]],
    ],
    rooms: [
      [-0.9, 0.4, 0.38],
      [0.9, 0.4, 0.38],
      [-0.85, -0.95, 0.5],
      [0.85, -0.95, 0.5],
    ],
    path: [
      [-0.9, 0.4, 0],
      [-0.85, -0.95, 0],
      [-1.7, -0.3, 0],
      [-1.7, 1.5, 0.05],
      [0, 2.6, 0.5],
      [1.7, 1.5, 1],
      [0.9, 0.4, 1],
      [0.85, -0.95, 1],
      [1.7, -1.6, 1],
      [0, -3.3, 0.5],
      [-2.6, -2.2, 0],
      [-2.6, 0.35, 0],
    ],
    say: "Person: four rooms, two loops. The right side sends blood to the lungs, the left side to the body. Brighter red means more oxygen.",
  },
};
SIMS["heart-plans"] = {
  title: "Three heart plans",
  run(S) {
    const { T, scene } = S,
      root = new T.Group(),
      dark = new T.Color(0x7a1620),
      bright = new T.Color(0xf0382e),
      blood = (o) => dark.clone().lerp(bright, o),
      drop = n23Ball(S, 0xf0382e, [0, 0, 0.5], [0.34, 0.34, 0.34]),
      tags = [
        life4Name(S, "Gills", [0, -9, 0]),
        life4Name(S, "Body", [0, -9, 0]),
        life4Name(S, "Heart: 4 rooms", [0, -9, 0]),
      ],
      dropTag = life4Name(S, "Blood drop", [0, 0, 1]);
    scene.add(root);
    let plan = N23_PLANS.person,
      line = [],
      total = 1,
      u = 0.1,
      playing = !S.calm,
      auto = false;
    const show = () => {
      root.clear();
      const pts = [...plan.path, plan.path[0]];
      line = [0];
      for (let i = 1; i < pts.length; i++)
        line.push(line[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
      total = line[line.length - 1];
      pts.forEach((p, i) => {
        if (i) {
          const q = pts[i - 1];
          root.add(simRod(T, [q[0], q[1], 0], [p[0], p[1], 0], 0.1, simMat(T, blood((p[2] + q[2]) / 2), 0.5)));
        }
        root.add(simShape(T, new T.SphereGeometry(0.1, 10, 8), blood(p[2]), [p[0], p[1], 0]));
      });
      plan.organs.forEach(([, [x, y]], i) => {
        const o = simShape(T, new T.SphereGeometry(1, 20, 14), i ? 0xd9a066 : 0xf0a0a8, [x, y, -0.1]);
        o.scale.set(1.3, 0.6, 0.4);
        root.add(o);
      });
      plan.rooms.forEach(([x, y, r]) => {
        root.add(simShape(T, new T.SphereGeometry(r * 1.2, 20, 14), 0xb03a2e, [x, y, 0.05]));
      });
      plan.organs.forEach(
        ([name, [x, y]], i) => (tags[i].userData.set(name), tags[i].position.set(x, y + (i ? -1 : 1) * 0.9, 0.8)),
      );
      tags[2].userData.set(plan.heart);
      tags[2].position.set(3.3, -0.2, 0.8);
      S.say(plan.say);
      draw();
    };
    const draw = () => {
      const d = u * total;
      let k = 1;
      while (k < line.length - 1 && line[k] < d) k++;
      const pts = [...plan.path, plan.path[0]],
        a = pts[k - 1],
        b = pts[k],
        f = (d - line[k - 1]) / (line[k] - line[k - 1] || 1),
        x = simMix(a[0], b[0], f),
        y = simMix(a[1], b[1], f);
      drop.position.set(x, y, 0.5);
      drop.material.color.copy(blood(simMix(a[2], b[2], f)));
      dropTag.position.set(x, y + 0.85, 1);
    };
    n23Look(S, [0, -0.2, 15], [0, -0.2, 0], 9, 24);
    const pick = (p) => () => ((plan = N23_PLANS[p]), show());
    S.buttons([
      ["Fish", pick("fish")],
      ["Frog", pick("frog")],
      ["Person", pick("person")],
    ]);
    const follow = S.slider("Follow the drop", [0, 1, 0.1, 0.005], "", (v) => {
      if (!auto) playing = false;
      u = v;
      if (line.length) draw();
    });
    show();
    S.frame((dt) => {
      if (!playing) return;
      auto = true;
      follow.set((u + dt * 0.045) % 1);
      auto = false;
    });
  },
};

// the place a fraction f (0 to 1) of the way along a line of points [[x, y], …]
const n23Along = (pts, f) => {
  const seg = pts.map((p, i) => (i ? Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]) : 0));
  let d = f * seg.reduce((a, b) => a + b, 0),
    k = 1;
  while (k < pts.length - 1 && seg[k] < d) (d -= seg[k]), k++;
  const g = d / (seg[k] || 1);
  return [simMix(pts[k - 1][0], pts[k][0], g), simMix(pts[k - 1][1], pts[k][1], g)];
};
// "One-way air in a bird": the air a bird breathes goes through the lung one way; a person's goes in and out
const N23_BIRD = {
  // the pipe each stage follows: in 1 (to the back bags), out 1 (through the lung), in 2 (to the front bags), out 2
  stages: [
    [
      [-4.7, 1.6],
      [-3.4, 1.1],
      [-2.4, 0.5],
      [-2.0, -1.4],
      [2.2, -1.4],
      [2.9, -0.5],
    ],
    [
      [2.9, -0.5],
      [1.1, 0.3],
      [-1.0, 0.3],
    ],
    [
      [-1.0, 0.3],
      [-1.7, -0.3],
      [-2.0, -0.6],
    ],
    [
      [-2.0, -0.6],
      [-2.4, 0.5],
      [-3.4, 1.1],
      [-4.7, 1.6],
    ],
  ],
  say: [
    "Breath in: the blue air runs down the windpipe, past the lung, into the back air bags.",
    "Breath out: the blue air is squeezed from the back bags through the lung. It always flows back to front.",
    "Second breath in: the blue air moves on into the front bags. Fresh orange air fills the back bags.",
    "Second breath out: the blue air leaves. One mouthful took two breaths.",
  ],
};
SIMS["bird-one-way"] = {
  title: "One-way air in a bird",
  run(S) {
    const { T, scene } = S,
      pipe = simMat(T, 0xcfd6e4, 0.5),
      lung = n23Add(S, new T.BoxGeometry(2.2, 1.0, 0.8), 0xf0a0a8, [0, 0.3, 0]),
      sacs = [
        n23Ball(S, 0x9fd8ff, [2.9, -0.5, 0], [1.1, 1.0, 0.7], { transparent: true, opacity: 0.55 }),
        n23Ball(S, 0x9fd8ff, [-1.9, -0.7, 0], [0.7, 0.8, 0.6], { transparent: true, opacity: 0.55 }),
      ],
      dotsA = waveDots(T, 14, 0x33aaff, 0.16),
      dotsB = waveDots(T, 14, 0xff9a2e, 0.16),
      rnd = simRandom(11),
      spread = Array.from({ length: 14 }, () => [(rnd() - 0.5) * 0.7, (rnd() - 0.5) * 0.7]),
      tags = {
        pipe: life4Name(S, "Windpipe", [-3.7, 2.5, 0.8]),
        lung: life4Name(S, "Lung", [0.3, 1.9, 0.8]),
        back: life4Name(S, "Back bags", [3.3, 1.5, 0.8]),
        front: life4Name(S, "Front bags", [-1.3, -2.4, 0.8]),
        a: life4Name(S, "Blue air: 1st breath", [-3.0, -3.7, 0.8]),
        b: life4Name(S, "Orange air: 2nd breath", [3.0, -3.7, 0.8]),
      },
      // where the air of a breath is at moment m (0 to 4), along the pipe of its stage
      stage = (m) => n23Along(N23_BIRD.stages[Math.floor(m) % 4], m - Math.floor(m)),
      // a person's air goes in to the lung (first half) and comes out the same way (second half)
      inOut = (m) =>
        n23Along(
          [
            [-4.7, 1.6],
            [-3.4, 1.1],
            [-2.4, 0.5],
            [-1.0, 0.3],
            [0.4, 0.3],
          ],
          m < 2 ? m / 2 : (4 - m) / 2,
        ),
      fill = (s) => (s < 1 ? s : s < 2 ? 2 - s : 0),
      fillFront = (s) => (s < 2 ? 0 : s < 3 ? s - 2 : 4 - s);
    n23Ball(S, 0x4a6fa5, [-0.4, -0.2, 0], [4.7, 2.2, 1.2], {
      transparent: true,
      opacity: 0.16,
      depthWrite: false,
    });
    const birdOnly = [];
    [
      [-3.4, 1.1, -2.4, 0.5],
      [-2.4, 0.5, -2.0, -1.4],
      [-2.0, -1.4, 2.2, -1.4],
      [2.2, -1.4, 2.9, -0.5],
      [1.1, 0.3, 2.9, -0.5],
      [-1.0, 0.3, -2.0, -0.6],
      [-2.4, 0.5, -2.0, -0.6],
      [-4.7, 1.6, -3.4, 1.1],
    ].forEach(([a, b, c, d], i) => {
      const rod = simRod(T, [a, b, 0], [c, d, 0], 0.07, pipe);
      scene.add(rod);
      if (i > 0 && i < 7) birdOnly.push(rod);
    });
    const direct = simRod(T, [-2.4, 0.5, 0], [-0.6, 0.3, 0], 0.07, pipe);
    direct.visible = false;
    scene.add(
      direct,
      dotsA,
      dotsB,
      simShape(T, new T.SphereGeometry(0.55, 16, 12), 0x4a6fa5, [-4.3, 1.5, 0], { transparent: true, opacity: 0.3 }),
    );
    n23Point(S, [-3.7, 2.3, 0.8], [-3.0, 1.0, 0.2]);
    n23Point(S, [0.3, 1.7, 0.8], [0.3, 0.8, 0.5]);
    birdOnly.push(n23Point(S, [3.3, 1.3, 0.8], [3.0, 0.2, 0.5]), n23Point(S, [-1.3, -2.2, 0.8], [-1.9, -1.2, 0.5]));
    n23Ball(S, 0x33aaff, [-5.4, -3.7, 0.8], [0.22, 0.22, 0.22]);
    n23Ball(S, 0xff9a2e, [1.3, -3.7, 0.8], [0.22, 0.22, 0.22]);
    lung.material.opacity = 1;
    let s = 0.4,
      person = false,
      playing = !S.calm,
      auto = false;
    const draw = () => {
      const sB = (s + 2) % 4,
        cell = (dots, at, hide) =>
          spread.forEach(([dx, dy], i) => dots.userData.put(i, at[0] + dx, at[1] + dy, 0.4, hide ? 0.001 : 1)),
        pA = person ? inOut(s) : stage(s),
        pB = stage(sB);
      cell(dotsA, pA, false);
      cell(dotsB, pB, person);
      dotsA.userData.done();
      dotsB.userData.done();
      const fb = fill(s) + fill(sB),
        ff = fillFront(s) + fillFront(sB);
      sacs[0].scale.set(1.1 * (0.75 + 0.45 * fb), 1.0 * (0.75 + 0.45 * fb), 0.7);
      sacs[1].scale.set(0.7 * (0.75 + 0.45 * ff), 0.8 * (0.75 + 0.45 * ff), 0.6);
      S.say(
        person
          ? "A person's lung is a dead end: the air goes in and comes back out the same way."
          : N23_BIRD.say[Math.floor(s) % 4],
      );
    };
    n23Look(S, [0, 0, 13.5], [-0.3, -0.6, 0], 8, 22);
    const breath = S.slider("Breath", [0, 4, 0.4, 0.02], "", (v) => {
      if (!auto) playing = false;
      s = v % 4;
      draw();
    });
    S.toggle("Person's lung", false, (on) => {
      person = on;
      [...sacs, ...birdOnly].forEach((m) => (m.visible = !on));
      lung.scale.setScalar(on ? 1.5 : 1);
      direct.visible = on;
      tags.back.visible = tags.front.visible = tags.b.visible = !on;
      tags.a.userData.set(on ? "Blue air" : "Blue air: 1st breath");
      draw();
    });
    S.frame((dt) => {
      if (!playing) return;
      auto = true;
      breath.set((s + dt * 0.4) % 4);
      auto = false;
    });
  },
};

// "Lungs are never empty": the air a grown-up's lungs hold, in litres, from the hardest breath out to the biggest breath in
const N23_VOLUMES = [
  ["Always left", 1.2, 0xc0392b],
  ["Spare out", 1.1, 0xe67e22],
  ["Quiet breath", 0.5, 0x2ecc71],
  ["Spare in", 3.0, 0x3498db],
];
SIMS["never-empty"] = {
  title: "Lungs are never empty",
  run(S) {
    const { T, scene } = S,
      top = 5.8,
      high = 5.4,
      bands = [],
      lungs = [-1, 1].map((side) =>
        n23Ball(S, 0xf0a0a8, [-3.3 + side * 1.15, 0.8, 0], [1.15, 1.9, 0.9], { transparent: true, opacity: 0.8 }),
      ),
      dots = waveDots(T, 70, 0xbfe9ff, 0.12),
      rnd = simRandom(9),
      homes = Array.from({ length: 70 }, () => {
        const a = rnd() * 6.28,
          r = Math.sqrt(rnd());
        return [Math.cos(a) * r, Math.sin(a) * r, (rnd() - 0.5) * 0.5];
      }),
      marker = n23Add(S, new T.BoxGeometry(1.5, 0.08, 0.2), 0xffffff, [3.4, 0, 0.5]),
      tags = {
        now: life4Name(S, "Air now: 2.3 litres", [-3.3, -2.0, 0.8], 0.68),
        lungs: life4Name(S, "Lungs", [-3.3, 3.6, 0.8]),
      };
    let start = 0;
    N23_VOLUMES.forEach(([name, size, color]) => {
      const y0 = (start / top) * high - 1.9,
        h = (size / top) * high,
        dim = n23Add(S, new T.BoxGeometry(1.2, h, 0.5), color, [1.4, y0 + h / 2, 0], {
          transparent: true,
          opacity: 0.25,
        }),
        full = n23Add(S, new T.BoxGeometry(1.2, 1, 0.5), color, [1.4, y0, 0.05]);
      bands.push({ y0, h, start, size, full, dim });
      life4Name(S, name, [5.1, y0 + h / 2, 0.8], 0.55);
      start += size;
    });
    scene.add(dots);
    let volume = 2.3,
      rest = !S.calm,
      auto = false;
    const draw = () => {
      bands.forEach((b) => {
        const f = simClamp((volume - b.start) / b.size);
        b.full.visible = f > 0.01;
        b.full.scale.y = Math.max(0.001, f * b.h);
        b.full.position.y = b.y0 + (f * b.h) / 2;
      });
      marker.position.y = (volume / top) * high - 1.9;
      const k = 0.62 + 0.38 * (volume / top);
      lungs.forEach((l) => l.scale.set(1.15 * k, 1.9 * k, 0.9 * k));
      const n = Math.round(14 + (56 * (volume - 1.2)) / (top - 1.2));
      homes.forEach(([x, y, z], i) =>
        dots.userData.put(i, -3.3 + (i % 2 ? 1.15 : -1.15) + x * 0.95 * k, 0.8 + y * 1.7 * k, z, i < n ? 1 : 0.001),
      );
      dots.userData.done();
      tags.now.userData.set(`Air now: ${volume.toFixed(1)} litres`);
      S.say(
        volume < 1.4
          ? "Even after the hardest breath out, about 1.2 litres stay in a grown-up's lungs. Lungs are never empty. A child's lungs hold less."
          : volume > 5.4
            ? "The biggest breath in fills a grown-up's lungs with about 5.8 litres. Most of it is spare."
            : "A quiet breath moves only about half a litre. There is a big spare breath you can use to run, sing or blow.",
      );
    };
    n23Look(S, [0, 0.4, 14], [0.5, 0.2, 0], 8, 22);
    const slide = S.slider("Air in lungs", [1.2, top, 2.3, 0.1], " L", (v) => {
      if (!auto) rest = false;
      volume = v;
      draw();
    });
    S.buttons([
      [
        "Quiet breath",
        () => {
          rest = !S.calm;
          if (!rest) slide.set(2.5);
        },
      ],
      ["Breathe out hard", () => ((rest = false), slide.set(1.2))],
      ["Big breath in", () => ((rest = false), slide.set(top))],
    ]);
    S.frame((dt, t) => {
      if (!rest) return;
      auto = true;
      slide.set(+(2.55 + 0.25 * Math.sin(t * 1.3)).toFixed(2));
      auto = false;
    });
  },
};

// "Doubling and limits": trees on an island, doubling with no limit or slowing as the island fills
SIMS["doubling-limits"] = {
  title: "Doubling cannot go on for ever",
  run(S) {
    const { T, scene } = S,
      STEPS = 12,
      graph = n23Graph(S, [2.9, 0.5], 5, 3.8, [0xffb347, 0x6fe38f]),
      trees = waveDots(T, 160, 0x4caf50, 0.14),
      over = waveDots(T, 100, 0xff5a5a, 0.14),
      mark = n23Ball(S, 0xffffff, [0, 0, 0.3], [0.17, 0.17, 0.17]),
      tags = {
        count: life4Name(S, "Trees: 1", [-3.5, -1.9, 0.5]),
        full: life4Name(S, "No room!", [-3.5, 4.4, 0.5]),
        free: life4Name(S, "No limits", [0, 0, 0.5]),
        lim: life4Name(S, "With limits", [0, 0, 0.5]),
        room: life4Name(S, "Room for 100", [0, 0, 0.5]),
        time: life4Name(S, "Time: doubling steps", [2.9, -2.3, 0.5]),
      };
    n23Ball(S, 0x2a5a8a, [-3.5, 1.4, -0.1], [3, 2.6, 0.1]);
    n23Ball(S, 0x6b5a3a, [-3.5, 1.4, 0], [2.4, 2, 0.12]);
    scene.add(trees, over);
    n23Add(S, new T.BoxGeometry(5, 0.03, 0.04), 0xffffff, [2.9, graph.y(0.625), 0.1], {
      transparent: true,
      opacity: 0.5,
    });
    let t = 6,
      room = 100,
      limits = true;
    const grow = (tt) => (limits ? room / (1 + (room - 1) * 2 ** -tt) : 2 ** tt),
      top = () => room * 1.6,
      draw = () => {
        const N = grow(t),
          shown = Math.min(Math.round(N), 160 + 100),
          inside = Math.min(shown, room);
        for (let i = 0; i < 160; i++) {
          const a = i * 2.399963,
            r = Math.sqrt((i + 0.5) / room);
          trees.userData.put(i, -3.5 + Math.cos(a) * r * 2.2, 1.4 + Math.sin(a) * r * 1.8, 0.2, i < inside ? 1 : 0.001);
        }
        for (let i = 0; i < 100; i++) {
          const a = i * 2.399963,
            r = 1.12 + 0.12 * ((i * 7) % 5) * 0.2;
          over.userData.put(
            i,
            -3.5 + Math.cos(a) * r * 2.4,
            1.4 + Math.sin(a) * r * 2,
            0.2,
            i < shown - inside ? 1 : 0.001,
          );
        }
        trees.userData.done();
        over.userData.done();
        tags.count.userData.set(`Trees: ${Math.round(N)}`);
        tags.full.visible = shown > inside;
        const f = t / STEPS;
        graph.at(f);
        mark.position.set(graph.x(f), graph.y(Math.min(1, N / top())), 0.3);
        graph.plot(0, (g) => 2 ** (g * STEPS) / top());
        graph.plot(1, (g) => room / (1 + (room - 1) * 2 ** -(g * STEPS)) / top());
        const tJ = Math.log2(top() * 0.85) / STEPS;
        tags.free.position.set(graph.x(tJ) - 0.9, graph.y(0.9), 0.5);
        tags.lim.position.set(graph.x(0.8), graph.y(0.625) + 0.5, 0.5);
        tags.room.userData.set(`Room for ${room}`);
        tags.room.position.set(graph.x(0.3), graph.y(0.625) - 0.45, 0.5);
        S.say(
          limits
            ? "With limits, growth slows as the island fills, then settles near its room. Slide the room: the settling point moves too."
            : "With no limits, doubling never stops, so the island is soon full and there is no room. Doubling cannot go on for ever.",
        );
      };
    n23Look(S, [0, 0.2, 13.5], [-0.4, 0.3, 0], 9, 24);
    S.slider("Time", [0, STEPS, 6, 0.25], " steps", (v) => ((t = v), draw()));
    S.slider("Room", [40, 160, 100, 10], " trees", (v) => ((room = v), draw()));
    S.toggle("Limits", true, (on) => ((limits = on), draw()));
  },
};

// "Reindeer island": reindeer and lichen on an island, worked out year by year from the reindeer the child starts with
const n23Herd = (start) => {
  // R reindeer and L lichen (1 is all of it); the herd feels the lichen with a delay, which is what makes it overshoot
  let R = start,
    L = 1,
    C = 1;
  const out = [];
  for (let i = 0; i <= 600; i++) {
    if (i % 10 === 0) out.push([R, L]);
    const f = C / (C + 0.3);
    C += (L - C) / 50;
    L = Math.max(0.001, L + (0.2 * L * (1 - L) - 0.00009 * R * L) * 0.1);
    R = Math.max(3, R + R * (0.5 * f - 0.08 - (1 - f) ** 2) * 0.1);
  }
  return out;
};
SIMS["reindeer-island"] = {
  title: "Reindeer on an island",
  run(S) {
    const { T, scene } = S,
      graph = n23Graph(S, [2.9, 0.9], 5, 3.4, [0xffb347, 0x6fe38f], 60),
      lichen = waveDots(T, 150, 0x9fd88a, 0.17),
      herd = waveDots(T, 80, 0x8b5a2b, 0.2),
      rnd = simRandom(17),
      spots = Array.from({ length: 150 }, () => {
        const a = rnd() * 6.28,
          r = Math.sqrt(rnd());
        return [Math.cos(a) * r * 2.2, Math.sin(a) * r * 1.8];
      }),
      beasts = Array.from({ length: 80 }, () => {
        const a = rnd() * 6.28,
          r = Math.sqrt(rnd());
        return [Math.cos(a) * r * 2.1, Math.sin(a) * r * 1.7, rnd() * 6.28];
      }),
      mark = [0, 1].map((i) => n23Ball(S, i ? 0x6fe38f : 0xffb347, [0, 0, 0.3], [0.17, 0.17, 0.17])),
      tags = {
        name: life4Name(S, "St Matthew Island, Alaska", [-3.6, 5.1, 0.5]),
        year: life4Name(S, "Year 20", [-3.6, -1.6, 0.5]),
        r: life4Name(S, "Reindeer: 0000", [-3.6, -2.4, 0.5]),
        l: life4Name(S, "Lichen: 100%", [-3.6, -3.2, 0.5]),
        gr: life4Name(S, "Reindeer", [1.9, -1.7, 0.5]),
        gl: life4Name(S, "Lichen (food)", [2.5, -2.5, 0.5]),
      };
    n23Ball(S, 0x2a5a8a, [-3.6, 1.8, -0.1], [3, 2.6, 0.1]);
    n23Ball(S, 0x6b5a3a, [-3.6, 1.8, 0], [2.5, 2.1, 0.12]);
    n23Ball(S, 0xffb347, [0.3, -1.7, 0.3], [0.2, 0.2, 0.2]);
    n23Ball(S, 0x6fe38f, [0.3, -2.5, 0.3], [0.2, 0.2, 0.2]);
    scene.add(lichen, herd);
    let run = n23Herd(29),
      peak = 0,
      year = 18,
      playing = !S.calm,
      auto = false;
    const MAXR = 6500,
      plot = () => {
        peak = run.reduce((best, [r], i) => (r > run[best][0] ? i : best), 0);
        graph.plot(0, (f) => run[Math.round(f * 60)][0] / MAXR);
        graph.plot(1, (f) => run[Math.round(f * 60)][1]);
      },
      draw = (time = 0) => {
        const [R, L] = run[Math.min(60, Math.round(year))],
          nHerd = R < 1 ? 0 : Math.max(2, Math.round((80 * R) / MAXR)),
          nLichen = Math.round(150 * L),
          wob = S.calm ? 0 : 1;
        spots.forEach(([x, y], i) => lichen.userData.put(i, -3.6 + x, 1.8 + y, 0.2, i < nLichen ? 1 : 0.001));
        beasts.forEach(([x, y, ph], i) =>
          herd.userData.put(
            i,
            -3.6 + x + Math.sin(time * 0.8 + ph) * 0.15 * wob,
            1.8 + y + Math.cos(time * 0.7 + ph) * 0.15 * wob,
            0.35,
            i < nHerd ? 1 : 0.001,
          ),
        );
        lichen.userData.done();
        herd.userData.done();
        graph.at(year / 60);
        mark[0].position.set(graph.x(year / 60), graph.y(Math.min(1, R / MAXR)), 0.3);
        mark[1].position.set(graph.x(year / 60), graph.y(L), 0.3);
        tags.year.userData.set(`Year ${Math.round(year)}`);
        tags.r.userData.set(`Reindeer: ${Math.round(R)}`);
        tags.l.userData.set(`Lichen: ${Math.round(L * 100)}%`);
        S.say(
          year > peak && L < 0.3
            ? "Most starve: the island cannot feed so many. In the real story only 42 were left by 1966, after a hard winter."
            : year > peak
              ? "Only a few reindeer are left and the lichen is growing back slowly. The herd will take years to grow again."
              : L < 0.6
                ? "The lichen is running short, but the herd still grows for a while. Hungry mothers cannot feed their young."
                : "Plenty of lichen, so the herd grows fast. On the real island, 29 reindeer in 1944 became about 6,000 by 1963.",
        );
      };
    n23Look(S, [0, 0.4, 15.5], [-0.4, 0.3, 0], 9, 24);
    plot();
    const when = S.slider("Years", [0, 60, 18, 1], "", (v) => {
      if (!auto) playing = false;
      year = v;
      draw();
    });
    S.slider("Start with", [2, 80, 29, 1], " reindeer", (v) => {
      run = n23Herd(v);
      plot();
      draw();
    });
    S.frame((dt, time) => {
      if (playing) {
        auto = true;
        when.set(Math.min(60, year + dt * 2.5));
        auto = false;
        if (year >= 60) playing = false;
      }
      draw(time);
    });
  },
};

// "Fierce and mild virus": a field of rabbits who meet their neighbours; the virus kills after a number of days
const n23Chance = (a, b, c) => {
  // the same number between 0 and 1 for the same three whole numbers every time
  let h = (a * 374761393 + b * 668265263 + c * 2147483647) >>> 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177) >>> 0;
  return (h ^ (h >>> 16)) / 4294967296 + 0.5;
};
SIMS["fierce-mild-virus"] = {
  title: "A fierce virus and a mild virus",
  run(S) {
    const { T, scene } = S,
      COLS = 9,
      ROWS = 7,
      N = COLS * ROWS,
      DAYS = 40,
      at = (i) => [-5.6 + (i % COLS) * 0.68 + (Math.floor(i / COLS) % 2) * 0.2, 2.9 - Math.floor(i / COLS) * 0.68],
      graph = n23Graph(S, [3, 1.2], 4.6, 3.2, [0xff7a45, 0x9aa0a6], 41),
      well = waveDots(T, N, 0xe3c39b, 0.22),
      sick = waveDots(T, N, 0xff5a2a, 0.26),
      gone = waveDots(T, N, 0x555a62, 0.14),
      tags = {
        well: life4Name(S, "Healthy", [-4.6, -1.9, 0.5], 0.55),
        sick: life4Name(S, "Sick", [-2.5, -1.9, 0.5], 0.55),
        gone: life4Name(S, "Died", [-1.0, -1.9, 0.5], 0.55),
        count: life4Name(S, "Caught it: 63  Died: 63", [-3.3, -2.8, 0.5]),
        time: life4Name(S, "Rabbits over the days", [3, -0.8, 0.5], 0.6),
      },
      friends = Array.from({ length: N }, (_, i) =>
        [i - 1, i + 1, i - COLS, i + COLS].filter(
          (j) => j >= 0 && j < N && (j % COLS === i % COLS || Math.floor(j / COLS) === Math.floor(i / COLS)),
        ),
      );
    scene.add(well, sick, gone);
    n23Ball(S, 0xe3c39b, [-6, -1.9, 0.5], [0.2, 0.2, 0.2]);
    n23Ball(S, 0xff5a2a, [-3.3, -1.9, 0.5], [0.2, 0.2, 0.2]);
    n23Ball(S, 0x555a62, [-1.8, -1.9, 0.5], [0.2, 0.2, 0.2]);
    let kill = 3,
      day = 12,
      when = [],
      playing = !S.calm,
      auto = false;
    const spread = () => {
        // the day each rabbit catches it (or -1); a sick rabbit meets each neighbour every day and passes it on about 1 time in 8
        when = Array(N).fill(-1);
        when[COLS * 3 + 1] = 0;
        for (let d = 0; d < DAYS; d++)
          for (let i = 0; i < N; i++)
            if (when[i] >= 0 && d >= when[i] && d < when[i] + kill)
              friends[i].forEach((j) => when[j] < 0 && n23Chance(i, j, d) < 0.12 && (when[j] = d + 1));
        const sickAt = (d) => when.filter((w) => w >= 0 && w <= d && d < w + kill).length,
          diedAt = (d) => when.filter((w) => w >= 0 && d >= w + kill).length;
        graph.plot(0, (f) => sickAt(Math.round(f * DAYS)) / N);
        graph.plot(1, (f) => diedAt(Math.round(f * DAYS)) / N);
      },
      draw = () => {
        let caught = 0,
          died = 0;
        when.forEach((w, i) => {
          const [x, y] = at(i),
            state = w < 0 || w > day ? 0 : day < w + kill ? 1 : 2;
          caught += state > 0;
          died += state === 2;
          well.userData.put(i, x, y, 0.2, state === 0 ? 1 : 0.001);
          sick.userData.put(i, x, y, 0.2, state === 1 ? 1 : 0.001);
          gone.userData.put(i, x, y, 0.2, state === 2 ? 1 : 0.001);
        });
        well.userData.done();
        sick.userData.done();
        gone.userData.done();
        graph.at(day / DAYS);
        tags.count.userData.set(`Caught it: ${caught}  Died: ${died}`);
        S.say(
          kill <= 3
            ? "The fierce virus kills in a few days, so sick rabbits die before they meet many others. She soon dies out."
            : "The milder virus lets sick rabbits live longer, meeting many friends. She spreads far. Viruses change by chance, and the ones that spread best last.",
        );
      };
    n23Add(S, new T.BoxGeometry(7.2, 5.2, 0.05), 0x4f6b3a, [-2.95, 1.0, -0.05]);
    n23Look(S, [0, 0.4, 14.5], [-0.3, 0.2, 0], 9, 24);
    spread();
    const dayS = S.slider("Day", [0, DAYS, 12, 1], "", (v) => {
      if (!auto) playing = false;
      day = v;
      draw();
    });
    S.slider("Days to kill", [1, 12, 3, 1], "", (v) => {
      kill = v;
      spread();
      draw();
    });
    S.frame((dt) => {
      if (!playing) return;
      auto = true;
      dayS.set(Math.min(DAYS, day + dt * 3));
      auto = false;
      if (day >= DAYS) playing = false;
    });
  },
};

// "Rabbits in Australia": the coast as [east, north] in degrees (a rough outline, no borders inside), where the rabbits were
// set free, and the line of the rabbit-proof fence in the west
const N23_COAST = [
  [113.5, -22],
  [114.2, -26],
  [115, -30],
  [115, -34.3],
  [118, -35],
  [122, -34],
  [126, -32.3],
  [131, -31.5],
  [134, -32.5],
  [136, -34.5],
  [138, -35.5],
  [139.5, -36],
  [141, -38],
  [144, -38.4],
  [146, -39],
  [148, -37.8],
  [150, -37],
  [151, -34],
  [153, -30],
  [153.5, -27],
  [152, -24],
  [149, -21],
  [146, -18.5],
  [145.3, -15],
  [143.5, -14],
  [142.5, -10.7],
  [141.5, -13],
  [141.5, -17],
  [139.5, -17.5],
  [136, -15],
  [136.8, -12],
  [132.5, -11.5],
  [130, -12.5],
  [129.5, -14.8],
  [126, -14],
  [123, -17],
  [122, -18],
  [118, -20.5],
  [114, -22],
];
const N23_ISLAND = [
  [144.7, -40.7],
  [148.3, -40.9],
  [148, -43],
  [146.5, -43.6],
  [145, -42],
];
const N23_FENCE = [
  [120.1, -33.9],
  [120.9, -31],
  [121.5, -29],
  [121, -27],
  [120, -25],
  [120.5, -23],
  [120, -21],
  [119.6, -19.4],
];
const N23_START = [144, -38.2];
// is the point inside the outline?
const n23Inside = (poly, x, y) =>
  poly.reduce((on, [ax, ay], i) => {
    const [bx, by] = poly[(i + 1) % poly.length];
    return ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax ? !on : on;
  }, false);
SIMS["rabbits-australia"] = {
  title: "Rabbits spread over Australia",
  run(S) {
    const { T, scene } = S,
      K = 0.2,
      sx = (lon) => (lon - 133) * K,
      sy = (lat) => (lat + 25) * K,
      shape = (poly) => new T.Shape(poly.map(([lon, lat]) => new T.Vector2(sx(lon), sy(lat)))),
      land = new T.Mesh(
        new T.ExtrudeGeometry([shape(N23_COAST), shape(N23_ISLAND)], { depth: 0.15, bevelEnabled: false }),
        simMat(T, 0x8a7a4a, 0.9),
      ),
      rnd = simRandom(31),
      // rabbit dots: where, the year the rabbits get there, and a chance for the virus years
      dots = [],
      rabbits = waveDots(T, 900, 0xfff1de, 0.055),
      fence = N23_FENCE.slice(1).map(([lon, lat], i) => {
        const [a, b] = [N23_FENCE[i], [lon, lat]];
        return simRod(
          T,
          [sx(a[0]), sy(a[1]), 0.2],
          [sx(b[0]), sy(b[1]), 0.2],
          0.035,
          new T.MeshBasicMaterial({ color: 0xffd23f }),
        );
      }),
      tags = {
        year: life4Name(S, "1890", [0, 3.6, 0.5], 0.9),
        start: life4Name(S, "Set free 1859", [sx(147.5), sy(-46.6), 0.5]),
        fence: life4Name(S, "Fence", [sx(112), sy(-26), 0.5]),
        key: life4Name(S, "Rabbits (many per dot)", [sx(121.5), sy(-45.5), 0.5], 0.55),
      };
    scene.add(land, rabbits, ...fence);
    n23Point(S, [sx(147.2), sy(-45.6), 0.5], [sx(144.4), sy(-38.9), 0.3]);
    const fencePointer = n23Point(S, [sx(113), sy(-25.2), 0.5], [sx(120.4), sy(-25), 0.3]);
    n23Ball(S, 0xfff1de, [sx(113.5), sy(-45.5), 0.3], [0.09, 0.09, 0.09]);
    while (dots.length < 900) {
      const lon = 113 + rnd() * 41,
        lat = -44 + rnd() * 34;
      if (!n23Inside(N23_COAST, lon, lat) || lat > -19 || (lon > 122 && lon < 140 && lat > -31 && rnd() < 0.5))
        continue;
      dots.push([sx(lon), sy(lat), 1859 + Math.hypot(lon - N23_START[0], lat - N23_START[1]) / 0.8 + rnd() * 4, rnd()]);
    }
    let year = 1890,
      fenceOn = true,
      virusOn = true;
    const draw = () => {
      // after 1950 the virus thins the rabbits out, a little less each year after the first shock
      const thin =
        virusOn && year > 1950 ? simMix(1, 0.2, simSpan(year, 1950, 1953)) + 0.15 * simSpan(year, 1953, 1960) : 1;
      dots.forEach(([x, y, from, chance], i) =>
        rabbits.userData.put(i, x, y, 0.22, year >= from && chance < thin ? 1 : 0.001),
      );
      rabbits.userData.done();
      fence.forEach((f) => (f.visible = fenceOn && year >= 1901));
      tags.fence.visible = fencePointer.visible = fenceOn && year >= 1901;
      tags.year.userData.set(String(Math.round(year)));
      S.say(
        year > 1950 && virusOn
          ? "In 1950 a virus was set free to cut the rabbits. It killed most at first. Some saw a cure for crop loss, others a cruel death. Rabbits later grew resistant."
          : year >= 1901 && fenceOn
            ? "A fence 1,833 km long was built in the west by 1907, but rabbits had already got past it in places."
            : year < 1875
              ? "Settlers set rabbits free for hunting and food, as at home. Here they found lots of grass and few enemies. In Spain, lynx, eagles and disease hold them back."
              : "Rabbits spread about 100 km a year and ate the grass that sheep and native animals, such as bilbies, needed.",
      );
    };
    n23Look(S, [sx(133.5), sy(-28), 15.5], [sx(133.5), sy(-28), 0], 9, 24);
    S.slider("Year", [1859, 1960, 1890, 1], "", (v) => ((year = v), draw()));
    S.toggle("Fence", true, (on) => ((fenceOn = on), draw()));
    S.toggle("Virus 1950", true, (on) => ((virusOn = on), draw()));
  },
};

// "Two ways to grow up": a grasshopper grows up bit by bit, a butterfly changes completely in a chrysalis
const n23Cast = (T, color, parts) => {
  // a little group of stretched balls: [across, up, size across, size up, colour or null for the main colour]
  const g = new T.Group();
  parts.forEach(([x, y, w, h, c, z = 0]) => {
    const m = new T.Mesh(new T.SphereGeometry(1, 16, 12), simMat(T, c ?? color, 0.6));
    m.scale.set(w, h, Math.min(w, h));
    m.position.set(x, y, z);
    g.add(m);
  });
  return g;
};
const N23_GROW = {
  hopper: {
    title: "Grasshopper",
    stages: [
      ["Egg", () => [[0, 0, 0.2, 0.32, 0xf0e2b0]]],
      [
        "Nymph",
        () => [
          [0, 0, 0.45, 0.22, 0x7fae3c],
          [0.4, 0.1, 0.18, 0.16],
          [-0.1, -0.25, 0.4, 0.05, 0x4d6a26],
        ],
      ],
      [
        "Bigger nymph",
        () => [
          [0, 0, 0.8, 0.38, 0x7fae3c],
          [0.75, 0.15, 0.3, 0.26],
          [-0.2, -0.45, 0.7, 0.07, 0x4d6a26],
        ],
      ],
      [
        "Adult",
        () => [
          [0, 0, 1, 0.42, 0x7fae3c],
          [0.95, 0.15, 0.34, 0.28],
          [-0.1, 0.35, 1.0, 0.1, 0xe8d9a0, 0.2],
          [-0.2, -0.5, 0.9, 0.08, 0x4d6a26],
        ],
      ],
    ],
  },
  butterfly: {
    title: "Butterfly",
    stages: [
      ["Egg", () => [[0, 0, 0.2, 0.2, 0xe8f0a0]]],
      [
        "Caterpillar",
        () =>
          [-0.9, -0.45, 0, 0.45, 0.9].map((x, i) => [
            x,
            Math.sin(i * 1.3) * 0.08,
            0.3,
            0.3,
            i === 4 ? 0x2f6b2f : 0x8bc34a,
          ]),
      ],
      [
        "Chrysalis",
        () => [
          [0, 0, 0.35, 0.75, 0x9c7a4a],
          [0, 0.85, 0.05, 0.4, 0x6b5a3a],
        ],
      ],
      [
        "Butterfly",
        () => [
          [0, 0, 0.12, 0.5, 0x222222],
          [-0.55, 0.3, 0.55, 0.45, 0xf2c94c, 0.05],
          [0.55, 0.3, 0.55, 0.45, 0xf2c94c, 0.05],
          [-0.4, -0.35, 0.4, 0.32, 0x6bb36b, 0.05],
          [0.4, -0.35, 0.4, 0.32, 0x6bb36b, 0.05],
        ],
      ],
    ],
  },
};
SIMS["grow-up-two-ways"] = {
  title: "Two ways to grow up",
  run(S) {
    const { T, scene } = S,
      rows = Object.values(N23_GROW),
      xs = [-4.5, -1.5, 1.5, 4.5],
      figs = rows.map((row, r) =>
        row.stages.map(([name, parts], i) => {
          const g = n23Cast(T, 0xffffff, parts());
          g.position.set(xs[i], r ? -2 : 2.3, 0);
          g.traverse((m) => m.isMesh && ((m.material.transparent = true), (m.material.opacity = 1)));
          scene.add(g);
          life4Name(S, name, [xs[i], (r ? -2 : 2.3) - 1.4, 0.5], 0.5);
          return g;
        }),
      ),
      names = rows.map((row, r) => life4Name(S, row.title, [-3.6, (r ? -2 : 2.3) + 1.5, 0.5], 0.7));
    let stage = 1.4;
    names.forEach((tag) => (tag.visible = true));
    const draw = () => {
      const k = Math.min(3, Math.floor(stage));
      figs.forEach((row) =>
        row.forEach((g, i) => {
          const on = i === k;
          g.scale.setScalar(on ? 1.6 : 1.1);
          g.traverse((m) => m.isMesh && (m.material.opacity = on ? 1 : 0.35));
        }),
      );
      S.say(
        [
          "Both start as an egg. What hatches from it is very different.",
          "The grasshopper nymph is a tiny copy of the adult, with no wings. The caterpillar looks nothing like a butterfly.",
          "The nymph sheds the hard skin as she grows. The caterpillar turns into a chrysalis and changes completely inside.",
          "The grasshopper gets wings after the last moult. The butterfly comes out of the chrysalis with wings.",
        ][k],
      );
    };
    n23Look(S, [0, 0.2, 14], [0, 0.1, 0], 9, 22);
    S.slider("Time", [0, 3.99, 1.4, 0.05], "", (v) => ((stage = v), draw()));
  },
};
