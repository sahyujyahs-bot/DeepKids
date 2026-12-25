/* 3D scenes about things growing with heat, water leaving and landing, clouds and rain, wind and rivers (list:
   app/content/3d_sims/MASTER.md, batches 9 and 10). Engine and the way a scene is written: 12-sim-engine.js. The
   helpers `wx*` are shared by the scenes in this file; `heatRand` (12-sims-heat.js) gives the same random numbers at every start. */
// a mesh of the given shape and colour put in the scene at [x, y, z]
const wxAdd = (S, geo, color, [x, y, z], o) => {
  const m = new S.T.Mesh(geo, simMat(S.T, color, 0.75, o));
  m.position.set(x, y, z);
  S.scene.add(m);
  return m;
};
// a straight bar (a box one long, one wide, one tall) stretched between the points a and b, w thick (a wire, a rail)
const wxBar = (m, a, b, w) => {
  const [dx, dy, dz] = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
  m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
  m.rotation.order = "YZX";
  m.rotation.set(0, Math.atan2(-dz, dx), Math.atan2(dy, Math.hypot(dx, dz)));
  m.scale.set(Math.hypot(dx, dy, dz) + 0.02, w, w);
};
// sizes every name tag for a view d away (they are made for 10.5), so they read the same at any distance
const wxTagSize = (S, d) =>
  S.scene.traverse((tag) => {
    if (!tag.userData.set) return;
    const f = d / 10.5 / (tag.userData.k ?? 1);
    tag.scale.multiplyScalar(f);
    tag.userData.tw *= f;
    tag.userData.k = d / 10.5;
  });
// puts the view d away from `at`, seen from the direction `dir`, a little lower than that point so the action sits in the
// top two thirds of the picture (the text panel covers the bottom third), and sizes the name tags for the distance
const wxView = (S, at, dir, d) => {
  const { camera, orbit, T } = S;
  orbit.target.set(...at);
  camera.position.set(...at).addScaledVector(new T.Vector3(...dir).normalize(), d);
  camera.lookAt(orbit.target);
  const down = new T.Vector3(0, 1, 0).applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * d);
  camera.position.add(down);
  orbit.target.add(down);
  wxTagSize(S, d);
};

/* states.expanding-when-hot: a block of particles on springs. Heat makes each one jiggle harder, and the spaces between
   them grow, because the pull between two particles gives way more easily than it pushes back. The growth is drawn
   hundreds of times too big so that it can be seen. */
SIMS["expand-jiggle"] = {
  title: "Jiggle and room",
  run(S) {
    const { T, scene } = S,
      N = 5,
      SP = 0.5, // gap between middles of neighbours when cold
      GROW = 0.4, // how much bigger that gap is drawn at 100 °C (in life: about 0.1 % for steel)
      n = N ** 3,
      rnd = heatRand(7),
      ph = Float32Array.from({ length: n * 3 }, () => rnd() * 6.283),
      fr = Float32Array.from({ length: n * 3 }, () => 5 + rnd() * 5),
      balls = new T.InstancedMesh(new T.SphereGeometry(0.2, 14, 10), simMat(T, 0x58b7ff, 0.75, { roughness: 0.4 }), n),
      dummy = new T.Object3D(),
      size0 = (N - 1) * SP + 0.4,
      plate = wxAdd(S, new T.BoxGeometry(4.6, 0.2, 4.6), 0x555b6e, [1, -0.12, 1]),
      ghost = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(size0, size0, size0)),
        new T.LineBasicMaterial({ color: 0xffffff }),
      ),
      gaugeBase = wxAdd(S, new T.BoxGeometry(1, 0.1, 0.1), 0x8890a8, [0, 4.1, 1]),
      gauge = wxAdd(S, new T.BoxGeometry(1, 0.2, 0.2), 0xffc83d, [0, 4.1, 1]),
      bars = new T.Group(),
      kinds = [
        ["steel 12", 12, 0x9aa7bd],
        ["water 210", 210, 0x4aa3ff],
        ["air 3,400", 3400, 0xffa24a],
      ];
    balls.instanceMatrix.setUsage(T.DynamicDrawUsage);
    balls.frustumCulled = false;
    ghost.position.set(1, size0 / 2 - 0.2, 1);
    gaugeBase.scale.x = size0;
    gaugeBase.position.x = -0.2 + size0 / 2;
    scene.add(balls, ghost, bars);
    kinds.forEach(([name, v, color], i) => {
      const len = Math.sqrt(v) * 0.06,
        bar = wxAdd(S, new T.BoxGeometry(len, 0.2, 0.2), color, [-0.2 + len / 2, 5.5 + i * 0.65, 1]);
      bars.add(bar);
      bars.add(life4Name(S, name, [len + 1.1, 5.5 + i * 0.65, 1], 0.45));
    });
    bars.add(life4Name(S, "how much each grows", [1.5, 7.4, 1], 0.5));
    life4Name(S, "blue dots: particles", [-1.9, 1.6, 1.2], 0.55);
    life4Name(S, "white box: cold size", [5, 0.9, 1.2], 0.55);
    life4Name(S, "gold bar: room taken", [1.2, 4.8, 1], 0.55);
    life4Name(S, "hot plate", [-2.3, 0, 2.6], 0.55);
    plate.material.emissive.set(0xff6a2b);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 24;
    // the view makes room for the bars when they are shown
    const view = (all) =>
      all ? wxView(S, [1.5, 3.7, 1.2], [0.2, 0.3, 1], 17.5) : wxView(S, [1.5, 2.3, 1.2], [0.2, 0.3, 1], 10.5);
    view(false);
    let temp = 30,
      t = 0,
      numbers = false;
    const draw = () => {
      const h = temp / 100,
        s = SP * (1 + GROW * h),
        a = 0.01 + 0.11 * Math.sqrt(h);
      for (let i = 0; i < n; i++) {
        const [x, y, z] = [i % N, Math.floor(i / N) % N, Math.floor(i / (N * N))];
        dummy.position.set(
          x * s + a * Math.sin(fr[i * 3] * t + ph[i * 3]),
          0.2 + y * s + a * Math.sin(fr[i * 3 + 1] * t + ph[i * 3 + 1]),
          z * s + a * Math.sin(fr[i * 3 + 2] * t + ph[i * 3 + 2]),
        );
        dummy.updateMatrix();
        balls.setMatrixAt(i, dummy.matrix);
      }
      balls.instanceMatrix.needsUpdate = true;
      plate.material.emissiveIntensity = h * 0.8;
      const room = (N - 1) * s + 0.4;
      gauge.scale.x = room;
      gauge.position.x = -0.2 + room / 2;
      return room;
    };
    const tell = () => {
      const room = draw(),
        more = Math.round((room / size0 - 1) * 100),
        feel =
          temp < 15
            ? "Cold: the particles jiggle a little and sit close."
            : temp < 60
              ? "Warm: the particles jiggle harder and need a little more room."
              : "Hot: the particles jiggle hard and push each other apart.",
        wide = more > 0 ? more + " % wider" : "its cold size";
      S.say(
        numbers
          ? `${feel} Block: ${wide}. Warmed 100 °C, 1 m of steel grows 1.2 mm; water about 20 times more, air about 300 times. (Block drawn too big.)`
          : `${feel} The block is ${wide}; the particles stay the same size. (Growth drawn hundreds of times too big.)`,
      );
    };
    S.slider("Heat", [0, 100, temp, 1], " °C", (v) => {
      temp = v;
      if (S.calm) t += 1.7;
      tell();
    });
    S.toggle("Compare steel, water, air", false, (on) => {
      numbers = on;
      bars.visible = on;
      view(on);
      tell();
    });
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      draw();
    });
  },
};

/* states.expanding-when-hot: a rail, and a hanging wire, on a slider from a cold night to a hot afternoon. The growth
   is drawn about 1,500 times too big (a real 13 m rail grows 0.16 mm for each degree). */
SIMS["expand-rail"] = {
  title: "Rail and wire in the heat",
  run(S) {
    const { T, scene } = S,
      P = 4, // the room for one rail
      PER_DEG = 0.0075, // growth of a rail drawn for each degree
      PIECES = 3,
      SEG = 10,
      rail = new T.Group(),
      wire = new T.Group(),
      steel = simMat(T, 0xa9b4c8, 0.75, { metalness: 0.6, roughness: 0.4 }),
      segs = [],
      wires = [],
      sun = wxAdd(S, new T.SphereGeometry(0.6, 20, 12), 0xffc83d, [-5.8, 3.8, -2], { emissive: 0xffc83d }),
      when = life4Name(S, "hot sun", [-4.4, 3.2, -2], 0.6),
      gap = life4Name(S, "gap", [P / 2, 0.8, 0.9], 0.6),
      railNames = [
        life4Name(S, "steel rail", [-4.6, 1.2, 0.9], 0.6),
        life4Name(S, "wooden sleepers", [3.2, -0.7, 1.5], 0.6),
      ],
      wireNames = [
        life4Name(S, "pole", [-3.4, 0.4, 0.6], 0.6),
        life4Name(S, "pole", [3.4, 0.4, 0.6], 0.6),
        life4Name(S, "wire", [0, 4.6, 0.3], 0.6),
      ];
    for (let i = 0; i < PIECES; i++)
      for (const side of [-0.55, 0.55]) {
        const row = [];
        for (let k = 0; k < SEG; k++) {
          const m = new T.Mesh(new T.BoxGeometry(1, 1.5, 1), steel);
          rail.add(m);
          row.push(m);
        }
        segs.push({ i, side, row });
      }
    for (let k = -9; k <= 9; k++) {
      const sleeper = wxAdd(S, new T.BoxGeometry(0.28, 0.1, 1.9), 0x6b4a2f, [k * 0.62, -0.14, 0]);
      rail.add(sleeper);
    }
    for (const x of [-3.4, 3.4]) {
      wire.add(wxAdd(S, new T.CylinderGeometry(0.1, 0.14, 4.4, 10), 0x7a5a3a, [x, 1.8, 0]));
      wire.add(wxAdd(S, new T.BoxGeometry(0.9, 0.1, 0.1), 0x7a5a3a, [x, 3.9, 0]));
    }
    for (let k = 0; k < 24; k++) {
      const m = new T.Mesh(new T.BoxGeometry(1, 1, 1), simMat(T, 0xe3e6ee, 0.75));
      wire.add(m);
      wires.push(m);
    }
    scene.add(rail, wire);
    wxView(S, [0, 1.8, 0], [0, 0.45, 0.9], 12.5);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let temp = 38,
      room = true,
      mode = "rail",
      numbers = false;
    const shape = () => {
      const buckled = !room && temp > 20,
        grow = PER_DEG * (temp - 20),
        len = room ? P - 0.35 + PER_DEG * (temp - 5) : Math.min(P, P + grow), // a rail with room is cut short; one without fits exactly at 20 °C and then has nowhere to grow
        shut = room ? P - len : 0,
        // sideways bend when the growth has nowhere to go: the arc length is the length plus a half of the slope squared
        bend = buckled ? (2 / Math.PI) * Math.sqrt(P * grow) : 0;
      for (const { i, side, row } of segs) {
        const mid = (i - (PIECES - 1) / 2) * P,
          at = (k) => {
            const u = k / SEG;
            return [mid + (u - 0.5) * len, 0.1, side + (i % 2 ? -1 : 1) * bend * Math.sin(Math.PI * u)];
          };
        row.forEach((m, k) => wxBar(m, at(k), at(k + 1), 0.13));
      }
      const pull = !room && temp < 20 ? PER_DEG * (20 - temp) : 0;
      gap.position.x = P / 2;
      gap.userData.set(room ? (shut < 0.03 ? "gap shut" : "gap") : pull > 0.03 ? "gap opens" : "no gap");
      return { shut, bend };
    };
    const hang = () => {
      // a wire hangs lower the longer it is: sag = square root of (3/8 x span x extra length)
      const span = 6.8,
        extra = 0.0256 + 0.0055 * (temp + 5),
        sag = Math.sqrt(0.375 * span * extra),
        at = (k) => [(k / 24 - 0.5) * span, 3.9 - sag * (1 - (2 * (k / 24) - 1) ** 2), 0];
      wires.forEach((m, k) => wxBar(m, at(k), at(k + 1), 0.09));
    };
    const tell = () => {
      const hot = temp > 30,
        look = shape();
      hang();
      sun.scale.setScalar(0.5 + Math.max(0, temp) / 50);
      sun.material.color.set(hot ? 0xffc83d : temp > 12 ? 0xffe9a8 : 0xdde6ff);
      sun.material.emissive.set(sun.material.color);
      when.userData.set(temp > 35 ? "hot sun" : temp < 12 ? "cold moon" : "sun");
      let words;
      if (mode === "wire")
        words =
          "A warm wire grows longer, so it hangs lower. A cold wire shrinks and hangs tighter. Wires are hung with slack so a cold night does not snap them.";
      else if (room)
        words =
          look.shut < 0.03
            ? "The gap has shut: the rails used up all their room. Any hotter and they would push on each other."
            : "Each rail has a gap beside it. A hot rail is longer, so the gap shrinks. Engineers leave it so the rail can grow.";
      else if (look.bend > 0)
        words =
          "No gaps! The hot rails have nowhere to grow, so they push on each other and bend sideways: buckling, dangerous for trains.";
      else
        words =
          temp < 20
            ? "No gaps. Cold rails shrink, so gaps open or the rail is pulled tight. Long real rails are welded and held down hard."
            : "No gaps. The rails fit exactly at 20 °C. Hotter, and they would have nowhere to grow.";
      if (numbers)
        words +=
          mode === "wire"
            ? " Steel grows 12 millionths of its length per °C: 100 m of wire grows 36 mm for 30 °C."
            : ` Steel grows 12 millionths of its length per °C: a 13 m rail grows ${((temp - 20) * 0.156).toFixed(1)} mm for ${temp - 20} °C.`;
      S.say(`${words} (Growth drawn about 1,500 times too big.)`);
    };
    const pick = (m) => {
      mode = m;
      rail.visible = m === "rail";
      wire.visible = m === "wire";
      gap.visible = railNames[0].visible = railNames[1].visible = m === "rail";
      wireNames.forEach((n) => (n.visible = m === "wire"));
      heatShow([spaceControl], m === "rail");
      tell();
    };
    S.buttons([
      ["Railway", () => pick("rail")],
      ["Hanging wire", () => pick("wire")],
    ]);
    S.slider("Temperature", [-5, 50, temp, 1], " °C", (v) => {
      temp = v;
      tell();
    });
    S.toggle("Leave gaps", true, (on) => {
      room = on;
      tell();
    });
    const spaceControl = heatLastControl(S);
    S.toggle("Show steel numbers", false, (on) => {
      numbers = on;
      tell();
    });
    pick("rail");
  },
};

/* states.expanding-when-hot: two metals stuck together bend when warmed, because one grows more than the other; and a
   steel lid on a glass jar, where the lid grows more than the glass. Both are drawn with the growth much too big. */
SIMS["expand-bimetal"] = {
  title: "Two metals and a stuck lid",
  run(S) {
    const { T, scene } = S,
      N = 20,
      LONG = 4,
      BEND = 0.0025, // how much the strip curls for each degree (1 / radius of the curl)
      TOUCH = 0.1, // the curl at which the tip meets the contact
      strip = new T.Group(),
      jar = new T.Group(),
      brass = [],
      steel = [],
      brassMat = simMat(T, 0xd4a017, 0.75, { metalness: 0.6, roughness: 0.35 }),
      steelMat = simMat(T, 0x8a96a8, 0.75, { metalness: 0.6, roughness: 0.35 }),
      lamp = wxAdd(S, new T.SphereGeometry(0.4, 18, 12), 0xffe9a8, [3.3, 0.5, 0]),
      says = life4Name(S, "not touching: lamp off", [3.1, 1.9, 0], 0.55),
      ring = wxAdd(S, new T.TorusGeometry(1, 0.07, 10, 40), 0x9aa7bd, [0, 2.2, 0], { metalness: 0.6 }),
      cap = wxAdd(S, new T.CylinderGeometry(1, 1, 0.12, 40), 0x9aa7bd, [0, 2.4, 0], { metalness: 0.6 }),
      neck = wxAdd(S, new T.CylinderGeometry(0.9, 0.9, 0.5, 40), 0x9fd6c9, [0, 2.15, 0], {
        transparent: true,
        opacity: 0.6,
      }),
      gapSay = life4Name(S, "lid is loose", [0, 3.5, 0], 0.55);
    ring.rotation.x = Math.PI / 2;
    for (const [list, mat] of [
      [brass, brassMat],
      [steel, steelMat],
    ])
      for (let k = 0; k < N; k++) {
        const m = new T.Mesh(new T.BoxGeometry(LONG / N + 0.03, 0.17, 0.7), mat);
        strip.add(m);
        list.push(m);
      }
    strip.add(
      wxAdd(S, new T.BoxGeometry(0.5, 1, 1), 0x555b6e, [-2.25, 1.2, 0]),
      wxAdd(S, new T.BoxGeometry(0.3, 0.8, 0.7), 0xb04a2f, [1.95, -0.1, 0]), // the contact
      wxAdd(S, new T.BoxGeometry(1.4, 0.06, 0.06), 0x333844, [2.65, 0.2, 0]), // wire to the lamp
    );
    jar.add(
      wxAdd(S, new T.CylinderGeometry(1.3, 1.3, 2, 40), 0x9fd6c9, [0, 1, 0], { transparent: true, opacity: 0.45 }),
      wxAdd(S, new T.CylinderGeometry(1.15, 1.15, 0.1, 40), 0xe8c070, [0, 0.4, 0]), // jam
    );
    jar.add(ring, cap, neck);
    scene.add(strip, jar);
    const names = [
      life4Name(S, "brass (top): grows more", [-1.2, 2.3, 0.8], 0.5),
      life4Name(S, "steel (bottom): grows less", [-0.2, 0.2, 0.8], 0.5),
      life4Name(S, "wall clamp", [-3.2, 0.5, 0.8], 0.5),
      life4Name(S, "contact", [1.1, -1.0, 0], 0.5),
      life4Name(S, "wire", [2.85, 0.85, 0], 0.5),
      life4Name(S, "lamp", [3.4, -0.4, 0], 0.5),
      lamp,
      says,
    ];
    const jarNames = [
      gapSay,
      life4Name(S, "steel lid", [-2.7, 2.6, 0.5], 0.5),
      life4Name(S, "glass neck", [2.7, 1.9, 0.5], 0.5),
      life4Name(S, "glass jar", [-2.5, 1.0, 0.9], 0.5),
      life4Name(S, "jam", [2.2, 0.4, 0.9], 0.5),
    ];
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    let temp = 70,
      mode = "strip";
    const bend = () => {
      const k = -Math.min(BEND * (temp - 20), TOUCH) || -1e-6,
        at = (u, off) => {
          const th = k * u;
          return [-2 + Math.sin(th) / k - Math.sin(th) * off, 1.2 + (1 - Math.cos(th)) / k + Math.cos(th) * off, th];
        };
      for (const [list, off] of [
        [brass, 0.085],
        [steel, -0.085],
      ])
        list.forEach((m, i) => {
          const [x, y, th] = at(((i + 0.5) / N) * LONG, off);
          m.position.set(x, y, 0);
          m.rotation.z = th;
        });
      const touching = BEND * (temp - 20) >= TOUCH - 1e-9;
      lamp.material.emissive.set(touching ? 0xffd25a : 0x000000);
      lamp.material.color.set(touching ? 0xffe9a8 : 0x6d7280);
      says.userData.set(touching ? "touching: lamp ON" : "not touching: lamp off");
    };
    const lid = () => {
      const grow = (temp - 20) / 80,
        loose = 0.1 * Math.max(0, grow);
      ring.scale.setScalar(0.96 + loose);
      cap.scale.set(1.04 + loose, 1, 1.04 + loose);
      neck.scale.set(1 + 0.01 * grow, 1, 1 + 0.01 * grow);
      gapSay.userData.set(loose > 0.04 ? "lid is loose" : "lid is tight");
    };
    const tell = () => {
      bend();
      lid();
      if (mode === "strip")
        S.say(
          `Brass grows more than steel when warm, so the strip curls towards the steel. At about 60 °C the tip touches the contact and the lamp lights, like a thermostat. (Bend drawn far too big.)`,
        );
      else
        S.say(
          `Steel grows more than glass when warm, so hot water makes the lid wider than the glass neck, and it turns easily. Hot water burns: ask a grown-up. (Gap drawn too big.)`,
        );
    };
    const pick = (m) => {
      mode = m;
      strip.visible = m === "strip";
      names.forEach((o) => (o.visible = m === "strip"));
      jar.visible = m === "jar";
      jarNames.forEach((o) => (o.visible = m === "jar"));
      if (m === "jar") wxView(S, [0, 1.8, 0], [0, 0.6, 1], 9);
      else wxView(S, [0.6, 1, 0], [0, 0.2, 1], 10.5);
      tell();
    };
    S.buttons([
      ["Bimetal strip", () => pick("strip")],
      ["Stuck lid", () => pick("jar")],
    ]);
    S.slider("Temperature of the metal", [0, 100, temp, 1], " °C", (v) => {
      temp = v;
      tell();
    });
    pick("strip");
  },
};

/* states.evaporation-and-condensation: a glass of water. Particles leave the surface all the time, and particles from
   the air land on it all the time. The scene counts both. The dots are drawn so you can see them: real vapour cannot
   be seen, and each dot here stands for a great many particles. */
SIMS["evap-leave-land"] = {
  title: "Water leaves and lands",
  run(S) {
    const { T, scene } = S,
      H = 4.4, // height of the glass
      VOLUME = 6.3, // the water, as a base area times a depth
      WATER = 400, // water units at the start
      MAX = 260,
      rnd = heatRand(11),
      px = new Float32Array(MAX),
      py = new Float32Array(MAX),
      pz = new Float32Array(MAX),
      vx = new Float32Array(MAX),
      vy = new Float32Array(MAX),
      vz = new Float32Array(MAX),
      on = new Uint8Array(MAX), // 0 free, 1 left the water, 2 came in from the room
      dots = new T.InstancedMesh(new T.SphereGeometry(0.1, 8, 6), new T.MeshBasicMaterial({ color: 0xdff1ff }), MAX),
      dummy = new T.Object3D(),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(1, 1, 1)),
        new T.LineBasicMaterial({ color: 0xa9c0f0 }),
      ),
      water = wxAdd(S, new T.BoxGeometry(1, 1, 1), 0x3d8ef0, [0, 0, 0], { transparent: true, opacity: 0.6 }),
      lidPlate = wxAdd(S, new T.BoxGeometry(1, 0.1, 1), 0xd8deea, [0, H + 0.05, 0]),
      table = wxAdd(S, new T.BoxGeometry(9, 0.2, 4), 0x6b4a2f, [1.5, -0.1, 0]),
      leaveBar = wxAdd(S, new T.BoxGeometry(0.4, 1, 0.4), 0xffa24a, [3.6, 0, 0]),
      landBar = wxAdd(S, new T.BoxGeometry(0.4, 1, 0.4), 0x4aa3ff, [6.6, 0, 0]),
      leaveName = life4Name(S, "orange: leaving 10", [3.6, 0, 0], 0.5),
      landName = life4Name(S, "blue: landing 10", [6.6, 0, 0], 0.5),
      lidName = life4Name(S, "lid", [-2.4, H + 0.5, 0], 0.5);
    dots.frustumCulled = false;
    dots.instanceMatrix.setUsage(T.DynamicDrawUsage);
    glass.position.y = H / 2;
    table.position.x = 1.8;
    scene.add(dots, glass);
    life4Name(S, "glass", [-2.5, 3.3, 0.5], 0.5);
    life4Name(S, "water", [0, 0.6, 1.5], 0.5);
    life4Name(S, "table", [-2.6, 0.45, 1.5], 0.5);
    life4Name(S, "white dots: water vapour", [1.4, H + 1.2, 0], 0.5);
    life4Name(S, "bars: particles each second", [5.1, 4.3, 0], 0.5);
    wxView(S, [2.3, 2.5, 0], [0, 0.3, 1], 12.5);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    let width = 2.2,
      temp = 25,
      damp = 30,
      lid = false,
      wind = false,
      water0 = WATER,
      owed = 0,
      leaveRate = 0,
      landRate = 0,
      ownRate = 0,
      events = [0, 0, 0],
      since = 1;
    const level = () => (VOLUME * (water0 / WATER)) / (width * width),
      spawn = (kind, x, y, z, ux, uy, uz) => {
        const i = on.indexOf(0);
        if (i < 0) return;
        on[i] = kind;
        [px[i], py[i], pz[i], vx[i], vy[i], vz[i]] = [x, y, z, ux, uy, uz];
      },
      room = () => rnd() * (width - 0.2) - (width - 0.2) / 2,
      // a short moment: particles leave (and come in from the room if the glass is open), fly, land or fly out
      step = (dt) => {
        const lvl = level(),
          leaving = 5 * (width / 2.2) ** 2 * 1.07 ** (temp - 25);
        owed += leaving * dt * (0.5 + rnd());
        for (; owed >= 1; owed--) {
          if (water0 < 1) break;
          water0--;
          spawn(1, room(), lvl, room(), (rnd() - 0.5) * 1.6, 0.5 + rnd() * 1.2, (rnd() - 0.5) * 1.6);
          events[0]++;
        }
        // air from the room lands as often as `damp` per cent of the leaving: air full of vapour (100) gives back as many
        // as leave, whatever the water's own particles that fall back
        const inflow = lid ? 0 : Math.max(0, (damp / 100) * leaving * (wind ? 0.35 : 1) - ownRate);
        if (rnd() < inflow * dt) spawn(2, room(), H, room(), (rnd() - 0.5) * 0.8, -1.4 - rnd(), (rnd() - 0.5) * 0.8);
        for (let i = 0; i < MAX; i++) {
          if (!on[i]) continue;
          px[i] += vx[i] * dt;
          py[i] += vy[i] * dt;
          pz[i] += vz[i] * dt;
          vx[i] += (rnd() - 0.5) * 6 * dt;
          vz[i] += (rnd() - 0.5) * 6 * dt;
          const edge = width / 2 - 0.08;
          if (Math.abs(px[i]) > edge) (px[i] = Math.sign(px[i]) * edge), (vx[i] *= -1);
          if (Math.abs(pz[i]) > edge) (pz[i] = Math.sign(pz[i]) * edge), (vz[i] *= -1);
          if (py[i] <= lvl) {
            events[1]++;
            if (on[i] === 1) events[2]++;
            on[i] = 0;
            water0++;
          } else if (py[i] >= H - 0.08 && lid) (py[i] = H - 0.08), (vy[i] = -Math.abs(vy[i]));
          else if (py[i] > H + 0.4 || (wind && py[i] > lvl + 1.2 && rnd() < 0.8 * dt)) on[i] = 0;
        }
        // the rates are the counts of the last few seconds, smoothed
        const k = Math.min(1, dt / 3);
        leaveRate += (events[0] / dt - leaveRate) * k;
        landRate += (events[1] / dt - landRate) * k;
        ownRate += (events[2] / dt - ownRate) * k;
        events = [0, 0, 0];
      },
      draw = () => {
        const lvl = level();
        glass.scale.set(width, H, width);
        water.scale.set(width, Math.max(lvl, 0.001), width);
        water.position.y = lvl / 2;
        lidPlate.scale.set(width + 0.1, 1, width + 0.1);
        lidPlate.visible = lid;
        for (let i = 0; i < MAX; i++) {
          dummy.position.set(px[i], py[i], pz[i]);
          dummy.scale.setScalar(on[i] ? 1 : 0);
          dummy.updateMatrix();
          dots.setMatrixAt(i, dummy.matrix);
        }
        dots.instanceMatrix.needsUpdate = true;
        for (const [bar, v, tag] of [
          [leaveBar, leaveRate, leaveName],
          [landBar, landRate, landName],
        ]) {
          bar.scale.y = Math.max(0.02, v * 0.2);
          bar.position.y = bar.scale.y / 2;
          tag.position.y = bar.scale.y + 0.55;
        }
        lidName.visible = lid;
      },
      tell = () => {
        const net = leaveRate - landRate,
          left = Math.round((water0 / WATER) * 100),
          first =
            water0 < 1
              ? "All the water has gone into the air."
              : net > 0.15 * leaveRate + 0.4
                ? "More particles leave than land, so the water level goes down."
                : net < -0.15 * leaveRate - 0.4
                  ? "More particles land than leave, so the level goes up."
                  : "As many land as leave, so the level stays the same (they never stop).";
        S.say(
          `${first} Water left: ${left} %. ${lid ? "The lid keeps the vapour in, so it lands again. " : ""}Real vapour cannot be seen: each dot stands for many particles.`,
        );
      };
    for (let i = 0; i < 60; i++) step(0.1);
    water0 = Math.max(water0, 0);
    draw();
    S.slider("Warmth of the water", [10, 45, temp, 1], " °C", (v) => ((temp = v), tell()));
    S.slider("Damp air", [0, 100, damp, 5], " %", (v) => ((damp = v), tell()));
    S.slider("Wide or narrow", [1.4, 3.2, width, 0.1], "", (v) => {
      width = v;
      draw();
      tell();
    });
    S.toggle("Put a lid on", false, (on) => ((lid = on), draw(), tell()));
    S.toggle("Wind blows", false, (on) => ((wind = on), tell()));
    if (S.calm)
      S.buttons([
        [
          "Next moment",
          () => {
            for (let i = 0; i < 20; i++) step(0.1);
            draw();
            tell();
          },
        ],
      ]);
    S.frame((dt) => {
      if (!S.calm && dt > 0) {
        step(Math.min(dt, 0.05));
        draw();
        since += dt;
      }
      if (since > 0.4) {
        since = 0;
        leaveName.userData.set(`orange: leaving ${Math.round(leaveRate)}`);
        landName.userData.set(`blue: landing ${Math.round(landRate)}`);
        tell();
      }
    });
  },
};

// how fast a water drop of width `um` (micrometres) falls through still air, in metres each second: from 0.003 for a
// cloud drop of 10 µm to about 6.5 for a big raindrop of 2 mm (log-log between known points)
const WX_FALL = [
  [10, 0.003],
  [20, 0.012],
  [50, 0.07],
  [100, 0.27],
  [200, 0.7],
  [500, 2],
  [1000, 4],
  [2000, 6.5],
];
const wxFall = (um) => {
  let k = 1;
  while (k < WX_FALL.length - 1 && um > WX_FALL[k][0]) k++;
  const [[x0, y0], [x1, y1]] = [WX_FALL[k - 1], WX_FALL[k]],
    f = Math.log(um / x0) / Math.log(x1 / x0);
  return Math.exp(Math.log(y0) + f * (Math.log(y1) - Math.log(y0)));
};
const wxWidth = (um) => (um < 100 ? `${Math.round(um)} thousandths of a millimetre` : `${+(um / 1000).toFixed(1)} mm`);

/* weather.clouds-and-rain: drops in rising air. A drop falls through still air at a speed that depends on its size; the
   air rises at the updraught's speed; the drop's own movement is the difference. Tiny drops fall so slowly that any
   rising air carries them up: that is why a cloud hangs there. */
SIMS["cloud-drops"] = {
  title: "Tiny drops, big drops",
  run(S) {
    const { T, scene } = S,
      n = 70,
      TOP = 7.2,
      BASE = 4.4,
      rnd = heatRand(5),
      x = Float32Array.from({ length: n }, () => (rnd() - 0.5) * 4),
      z = Float32Array.from({ length: n }, () => (rnd() - 0.5) * 1.6),
      y = Float32Array.from({ length: n }, () => BASE + 0.2 + rnd() * (TOP - BASE - 0.4)),
      drops = new T.InstancedMesh(
        new T.SphereGeometry(1, 12, 8),
        new T.MeshStandardMaterial({ color: 0x8fd0ff, roughness: 0.2 }),
        n,
      ),
      dummy = new T.Object3D(),
      arrows = [-1.6, -0.5, 0.6, 1.7].map((ax) => {
        const a = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(ax, 0.3, 1.2), 1, 0xffd25a, 0.4, 0.25);
        scene.add(a);
        return a;
      }),
      cloud = new T.Group();
    drops.frustumCulled = false;
    for (const [cx, cy, cs] of [
      [-1.8, 6.2, 1.1],
      [-0.6, 6.7, 1.4],
      [0.8, 6.8, 1.3],
      [2, 6.3, 1.0],
      [0.1, 6, 1.5],
    ])
      cloud.add(
        wxAdd(S, new T.SphereGeometry(cs, 16, 12), 0xdfe6f2, [cx, cy + 0.9, -1.6], {
          transparent: true,
          opacity: 0.6,
        }),
      );
    wxAdd(S, new T.BoxGeometry(9, 0.2, 4), 0x3f7a4a, [0, -0.1, 0]);
    scene.add(drops, cloud);
    life4Name(S, "cloud: tiny drops of water", [-4.3, 7.4, 0], 0.55);
    life4Name(S, "ground", [-3.6, 0.5, 0], 0.55);
    life4Name(S, "yellow arrows: rising air", [4.3, 1.4, 1.2], 0.55);
    life4Name(S, "blue dots: water drops", [4.3, 5.4, 0.5], 0.55);
    wxView(S, [0, 4.6, 0], [0, 0.12, 1], 16);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    let um = 22,
      up = 1,
      numbers = false;
    const radius = () => 0.05 + (0.35 * (Math.log10(um) - 1)) / 2.3,
      draw = () => {
        const r = radius();
        for (let i = 0; i < n; i++) {
          dummy.position.set(x[i], y[i], z[i]);
          dummy.scale.setScalar(r);
          dummy.updateMatrix();
          drops.setMatrixAt(i, dummy.matrix);
        }
        drops.instanceMatrix.needsUpdate = true;
      },
      tell = () => {
        const fall = wxFall(um),
          net = up - fall,
          speed =
            fall < 0.5
              ? `${Math.max(0.1, fall * 100).toFixed(fall < 0.1 ? 1 : 0)} cm each second`
              : `${fall.toFixed(1)} m each second`,
          outcome =
            net > 0.03
              ? "The air rises faster than the drop falls, so the drop is carried up."
              : net > -0.03
                ? "The drop falls about as fast as the air rises, so it hangs where it is."
                : "The drop falls faster than the air rises, so it falls out of the cloud as rain.";
        S.say(
          `A drop ${wxWidth(um)} wide falls ${speed} in still air. ${outcome}${numbers ? ` Net: ${(up - fall).toFixed(2)} m each second (minus is down).` : ""} (Drops drawn far too big.)`,
        );
      };
    S.slider("Drop size (small to big)", [0, 100, 15, 1], "", (v) => {
      um = 10 * 10 ** ((2.3 * v) / 100);
      if (S.calm) for (let i = 0; i < n; i++) y[i] += (up - wxFall(um)) * 0.5 * 1.5;
      draw();
      tell();
    });
    S.slider("Rising air", [0, 10, up, 0.5], " m/s", (v) => {
      up = v;
      arrows.forEach((a) => {
        a.visible = v > 0.05;
        a.setLength(Math.max(0.9, v * 0.5), 0.4, 0.25);
      });
      tell();
    });
    S.toggle("Show numbers", false, (on) => ((numbers = on), tell()));
    S.frame((dt) => {
      if (S.calm) return;
      const v = (up - wxFall(um)) * 0.5 * dt;
      for (let i = 0; i < n; i++) {
        y[i] += v;
        if (y[i] > TOP) [y[i], x[i]] = [BASE + 0.1, (rnd() - 0.5) * 4];
        else if (y[i] < 0.2) [y[i], x[i]] = [BASE + 0.2 + rnd() * (TOP - BASE - 0.4), (rnd() - 0.5) * 4];
      }
      draw();
    });
  },
};

/* weather.clouds-and-rain: one drop falls through a cloud of tiny drops and sweeps some of them up. The growth follows
   the rule for a falling drop: the water it gains for each metre it falls is the water in that metre-wide column of
   cloud that it catches, so it ends up as big as the cloud is thick and wet, whatever its speed. Small drops catch few
   (they are pushed aside by the air), so the drop's catching rate is low until it is big. */
SIMS["growing-raindrop"] = {
  title: "The growing raindrop",
  run(S) {
    const { T, scene } = S,
      TOP = 8.2,
      BASE = 3.2,
      R0 = 40, // radius of the drop at the start, micrometres: a lucky big one
      n = 240,
      rnd = heatRand(3),
      cx = Float32Array.from({ length: n }, () => (rnd() - 0.5) * 3.4),
      cy = Float32Array.from({ length: n }, () => BASE + 0.2 + rnd() * (TOP - BASE - 0.4)),
      cz = Float32Array.from({ length: n }, () => (rnd() - 0.5) * 1.4),
      specks = new T.InstancedMesh(new T.SphereGeometry(0.05, 6, 4), new T.MeshBasicMaterial({ color: 0xffffff }), n),
      dummy = new T.Object3D(),
      drop = wxAdd(S, new T.SphereGeometry(1, 20, 14), 0x4aa3ff, [0, TOP, 0.2]),
      bits = [1, -1].map(() => wxAdd(S, new T.SphereGeometry(1, 14, 10), 0x4aa3ff, [0, 0, 0.2])),
      sizeName = life4Name(S, "raindrop: 0.08 mm wide", [3.6, TOP, 0.2], 0.5);
    specks.frustumCulled = false;
    wxAdd(S, new T.BoxGeometry(4.2, TOP - BASE + 0.4, 2), 0xdfe6f2, [0, (TOP + BASE) / 2, 0], {
      transparent: true,
      opacity: 0.25,
    });
    wxAdd(S, new T.BoxGeometry(9, 0.2, 4), 0x3f7a4a, [0, -0.1, 0]);
    scene.add(specks);
    life4Name(S, "cloud of tiny drops", [-4.3, 7.4, 0], 0.5);
    life4Name(S, "white dots: tiny cloud drops", [-4.6, 5.4, 0.5], 0.5);
    life4Name(S, "ground", [-3.2, 0.5, 0], 0.5);
    wxView(S, [0, 4.5, 0], [0, 0.12, 1], 17);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 26;
    let thick = 3000,
      wet = 1,
      prog = 0, // share of the cloud's thickness fallen through, then on to the ground
      R = R0,
      minutes = 0,
      broke = false;
    const yAt = () => (prog <= 1 ? TOP - (TOP - BASE) * prog : Math.max(0.4, BASE - 1.6 * (prog - 1) * 3)),
      restart = () => {
        [prog, R, minutes, broke] = [0, R0, 0, false];
        show();
      },
      // grow by the part of the fall from `from` to `to` (shares of the cloud's thickness)
      grow = (to) => {
        const steps = 40;
        for (let k = 0; k < steps; k++) {
          const dz = ((to - prog) * thick) / steps,
            E = Math.min(1, Math.max(0, (R - 15) / 60));
          minutes += dz / wxFall(2 * R) / 60;
          R += E * wet * 0.25 * dz; // µm for each metre: the cloud's water (g/m³ x 0.25 µm) caught by the drop
          if (R > 3000 && !broke) (broke = true), (R *= 0.6);
        }
        prog = to;
      },
      show = () => {
        const y = yAt(),
          sweep = 0.25 + (R / 3000) * 0.6,
          r = 0.12 + (R / 3000) * 0.6,
          bun = 1 - 0.4 * Math.min(1, Math.max(0, (R - 500) / 2500));
        for (let i = 0; i < n; i++) {
          const swept = Math.abs(cx[i]) < sweep && cy[i] > y;
          dummy.position.set(cx[i], cy[i], cz[i]);
          dummy.scale.setScalar(swept ? 0 : 1);
          dummy.updateMatrix();
          specks.setMatrixAt(i, dummy.matrix);
        }
        specks.instanceMatrix.needsUpdate = true;
        drop.position.set(0, y, 0.2);
        drop.scale.set(r, r * bun, r);
        bits.forEach((b, k) => {
          b.visible = broke;
          b.position.set((k ? -1 : 1) * r * 1.6, y + r * 0.4 * (k ? 1 : -1), 0.2);
          b.scale.setScalar(r * 0.75);
        });
        sizeName.position.y = y + 0.1;
        sizeName.userData.set(`raindrop: ${+((2 * R) / 1000).toFixed(2)} mm wide`);
        const end = prog >= 1.3,
          D = (2 * R) / 1000,
          kind = D < 0.5 ? "a drizzle drop" : D < 2 ? "a rain drop" : "a big rain drop",
          mins = Math.round(minutes);
        S.say(
          `${
            end
              ? `It reaches the ground as ${kind}.`
              : prog < 0.02
                ? "A slightly bigger drop starts to fall through the cloud."
                : "It sweeps up tiny drops as it falls, and grows."
          } Now ${wxWidth(2 * R)} wide, after about ${mins} minutes. ${broke ? "Too big to hold together, it broke into smaller drops. " : D > 1 ? "Big drops are flat underneath, like a bun. " : ""}(Sped up; tiny drops drawn far too big.)`,
        );
      };
    S.slider("Cloud thickness", [500, 6000, thick, 250], " m", (v) => ((thick = v), restart()));
    S.slider("Water in the cloud", [0.1, 2, wet, 0.1], " g/m³", (v) => ((wet = v), restart()));
    S.buttons([["Drop it again", restart]]);
    if (S.calm)
      S.buttons([
        [
          "Next moment",
          () => {
            grow(Math.min(1.3, prog + 0.1));
            show();
          },
        ],
      ]);
    S.frame((dt) => {
      if (S.calm || prog >= 1.3 || dt <= 0) return;
      grow(Math.min(1.3, prog + dt * 0.05));
      show();
    });
  },
};

/* weather.wind-and-air: a coast seen from the side, with the loop of air that a hot land makes in the day and a cool land
   makes at night. Land warms and cools faster than the sea, so the difference between them swings with the time of day.
   The loop turns the way the difference says. The air is drawn as dots, coloured by warmth. */
SIMS["sea-breeze"] = {
  title: "Sea breeze and land breeze",
  run(S) {
    const { T, scene } = S,
      RINGS = [
        [0.55, 14],
        [0.78, 20],
        [1, 26],
      ],
      n = RINGS.reduce((s, [, c]) => s + c, 0),
      A = 4.4,
      B = 1.55,
      MID = 2.3,
      phi = Float32Array.from({ length: n }, (_, i) => (i * 2.399) % (2 * Math.PI)),
      ring = Uint8Array.from({ length: n }, (_, i) => (i < RINGS[0][1] ? 0 : i < RINGS[0][1] + RINGS[1][1] ? 1 : 2)),
      air = new T.InstancedMesh(new T.SphereGeometry(0.11, 10, 8), new T.MeshBasicMaterial(), n),
      dummy = new T.Object3D(),
      warm = new T.Color(0xff8a3d),
      cool = new T.Color(0x8fd0ff),
      tint = new T.Color(),
      land = wxAdd(S, new T.BoxGeometry(6.5, 0.8, 3), 0x6aa84f, [3.25, -0.4, 0]),
      sun = wxAdd(S, new T.SphereGeometry(0.55, 20, 12), 0xffc83d, [0, 5, -1.2], { emissive: 0xffc83d }),
      moon = wxAdd(S, new T.SphereGeometry(0.4, 20, 12), 0xdde6ff, [0, 5, -1.2], { emissive: 0x8890a8 }),
      flag = wxAdd(S, new T.BoxGeometry(0.5, 0.25, 0.03), 0xff4a3d, [-3.2, 1.5, 0.6]),
      name = life4Name(S, "hardly any wind", [0, 5.8, 0.5], 0.62),
      landT = life4Name(S, "", [3.3, -0.2, 1.7], 0.5),
      seaT = life4Name(S, "", [-3.3, -0.2, 1.7], 0.5),
      bodyName = life4Name(S, "sun", [0, 0, -1.2], 0.5);
    wxAdd(S, new T.BoxGeometry(6.5, 0.8, 3), 0x2f6fd0, [-3.25, -0.4, 0]); // the sea
    wxAdd(S, new T.CylinderGeometry(0.04, 0.04, 1.2, 8), 0x333844, [-3.2, 1.0, 0.6]); // the boat's mast
    air.frustumCulled = false;
    air.instanceMatrix.setUsage(T.DynamicDrawUsage);
    scene.add(air);
    wxAdd(S, new T.BoxGeometry(1.5, 0.3, 0.6), 0x8a5a2f, [-3.2, 0.15, 0.6]); // a fishing boat
    wxAdd(S, new T.CylinderGeometry(0.12, 0.2, 1.7, 8), 0x7a5a3a, [4.8, 0.85, 0.8]); // a palm
    for (const k of [0, 1, 2, 3, 4]) {
      const leaf = wxAdd(S, new T.ConeGeometry(0.12, 1.1, 6), 0x2e8b4f, [4.8, 1.8, 0.8]);
      leaf.rotation.set(0, k * 1.25, 1.2);
      leaf.position.set(4.8 + Math.cos(k * 1.25) * 0.45, 1.7, 0.8 - Math.sin(k * 1.25) * 0.45);
    }
    life4Name(S, "orange dots: warm air", [-4.6, 5.8, 0.5], 0.5);
    life4Name(S, "blue dots: cool air", [4.6, 5.8, 0.5], 0.5);
    life4Name(S, "boat", [-4.7, 0.9, 0.8], 0.5);
    life4Name(S, "flag: shows the wind", [-3.2, 2.6, 0.6], 0.5);
    life4Name(S, "palm tree", [4.8, 2.9, 0.8], 0.5);
    wxView(S, [0, 2.6, 0], [0, 0.1, 1], 14);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    let hour = 14,
      flow = 0;
    const landTemp = () => 28 + 7 * Math.sin(((hour - 9) / 24) * 2 * Math.PI),
      draw = () => {
        const diff = landTemp() - 28;
        for (let i = 0; i < n; i++) {
          const [s] = RINGS[ring[i]],
            x = A * s * Math.cos(phi[i]),
            // the warm air is on the side of the hotter surface
            hot = (diff >= 0 ? 1 : -1) * x > 0 && Math.abs(diff) > 1.2;
          dummy.position.set(x, MID + B * s * Math.sin(phi[i]) - 0.2, 0.3 * ((i % 5) - 2));
          dummy.updateMatrix();
          air.setMatrixAt(i, dummy.matrix);
          air.setColorAt(i, tint.copy(hot ? warm : cool));
        }
        air.instanceMatrix.needsUpdate = air.instanceColor.needsUpdate = true;
      },
      tell = () => {
        const diff = landTemp() - 28;
        flow = Math.max(-1, Math.min(1, diff / 5));
        land.material.color.lerpColors(
          new T.Color(0x6aa84f),
          new T.Color(diff > 0 ? 0xd88a3a : 0x3f6b8f),
          Math.min(1, Math.abs(diff) / 7),
        );
        const a = (Math.PI * (((hour - 6 + 24) % 24) % 12)) / 12,
          day = hour >= 6 && hour < 18;
        for (const [body, show] of [
          [sun, day],
          [moon, !day],
        ]) {
          body.visible = show;
          body.position.set(-5 + 10 * (a / Math.PI), 2.2 + 3.2 * Math.sin(a), -1.2);
          if (show) bodyName.position.set(body.position.x, body.position.y - 0.95, -1.2);
        }
        bodyName.userData.set(day ? "sun" : "moon");
        flag.scale.x = flow >= 0 ? 1 : -1;
        flag.position.x = -3.2 + 0.25 * (flow >= 0 ? 1 : -1);
        landT.userData.set(`land ${Math.round(landTemp())} °C`);
        seaT.userData.set("sea 28 °C");
        name.userData.set(flow > 0.15 ? "sea breeze" : flow < -0.15 ? "land breeze" : "hardly any wind");
        S.say(
          flow > 0.15
            ? "The land is hotter. Warm air rises over it, and cooler, heavier sea air pushes in underneath: near the ground the wind blows from the sea."
            : flow < -0.15
              ? "The land has cooled more than the sea, so cool air flows out from the land. Many fisherfolk ride this land breeze out at dawn."
              : "Land and sea are about as warm, so the air hardly moves. Slide the time to afternoon, or to the middle of the night.",
        );
      };
    S.slider("Time of day", [0, 24, hour, 0.5], " h", (v) => {
      hour = v;
      tell();
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      for (let i = 0; i < n; i++) phi[i] += (flow * 1.1 * dt) / RINGS[ring[i]][0];
      draw();
    });
  },
};

/* water.rivers: the journey of a river from a mountain stream to its delta, drawn like the Ganga. One long strip of land,
   mountains on the left and the sea on the right. Height is drawn squeezed (low ground is lifted so that the slope can be
   seen), the river is far shorter and straighter than the real one, and the delta is a made-up fan. */
const WX_STAGES = [
  {
    name: "Mountain stream",
    from: 0,
    dots: "boulders",
    size: 0.22,
    color: 0x8c8479,
    speed: 2.2,
    says: "Steep and fast: the water cuts a V-shaped valley and is strong enough to roll boulders along.",
  },
  {
    name: "Foothills",
    from: 0.22,
    dots: "pebbles",
    size: 0.14,
    color: 0xb9ad98,
    speed: 1.4,
    says: "A gentler slope, so the river slows and widens. It carries only stones and pebbles now; the boulders were left behind.",
  },
  {
    name: "Plains",
    from: 0.4,
    dots: "sand",
    size: 0.08,
    color: 0xd9c08a,
    speed: 0.7,
    says: "A very gentle slope: the river swings in loops (meanders), cutting one bend and dropping sand on the other. Floods leave rich silt for farms.",
  },
  {
    name: "Near the sea",
    from: 0.72,
    dots: "fine silt",
    size: 0.045,
    color: 0x8a6a48,
    speed: 0.35,
    says: "Almost flat. The river is wide and slow, and carries only the finest silt.",
  },
  {
    name: "Delta",
    from: 0.85,
    dots: "silt",
    size: 0.04,
    color: 0x8a6a48,
    speed: 0.25,
    says: "The river meets the sea and drops its silt, splitting into many channels that build new land: a delta, like the Sundarbans.",
  },
];
SIMS["river-journey"] = {
  title: "A river's journey",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -18,
      X1 = 18,
      COAST = 12, // where the river starts to split
      END = 16.5,
      BRANCH_Z = [-3.2, -1.1, 1.1, 3.2],
      smooth = (a, b, x) => {
        const u = Math.min(1, Math.max(0, (x - a) / (b - a)));
        return u * u * (3 - 2 * u);
      },
      share = (x) => (x - X0) / (X1 - X0),
      // the real height of the Ganga from its start to the sea (metres) at a share t of its length
      real = (t) => 3900 * Math.exp(-25 * t) + 300 * (1 - t) ** 2,
      bed = (x) => 6 * (real(Math.min(1, Math.max(0, share(x)))) / 4200) ** 0.55,
      mountain = (x) => Math.max(0, 1 - share(x) / 0.3),
      mid = (x) => {
        const t = share(x),
          amp = smooth(0.38, 0.85, t) * (1 - smooth(0.84, 0.92, t)) * 2.8;
        return amp * Math.sin((2 * Math.PI * x) / 9) + 0.5 * mountain(x) * Math.sin(x * 0.9);
      },
      // the water's path: the river itself, then (beyond COAST) the branch of the delta given
      pathZ = (x, k) => {
        const z0 = mid(Math.min(x, COAST));
        return x <= COAST ? z0 : z0 + (BRANCH_Z[k] - z0) * smooth(COAST, END, x);
      },
      land = (x, z) => {
        const d = Math.abs(z - mid(x)),
          m = mountain(x),
          b = bed(x);
        let y = b + Math.min((0.12 + 2 * m) * d ** 1.15, 0.4 + 4.2 * m);
        y += m * 0.5 * Math.sin(x * 1.3 + z) * Math.sin(z * 1.1) * smooth(0, 3, d);
        const sea = smooth(COAST, 15.5, x);
        y = y * (1 - sea) - 0.35 * sea;
        return y + 0.45 * Math.exp(-(((x - 14.5) / 2.4) ** 2 + (z / 3) ** 2));
      },
      colorOf = (y, x, c) =>
        y < 0.02
          ? c.set(x > COAST ? 0xd9c9a0 : 0x7a9a5a)
          : y < 1
            ? c.set(share(x) > 0.9 ? 0x9bbf6a : 0xb7d46a)
            : y < 3
              ? c.set(0x5a8f4a)
              : y < 5.2
                ? c.set(0x8c8479)
                : c.set(0xf4f6fa),
      NX = 144,
      NZ = 56,
      geo = new T.PlaneGeometry(X1 - X0, 14, NX, NZ),
      pos = geo.attributes.position,
      col = new Float32Array(pos.count * 3),
      paint = new T.Color();
    geo.rotateX(-Math.PI / 2);
    for (let i = 0; i < pos.count; i++) {
      const [x, z] = [pos.getX(i), pos.getZ(i)],
        y = land(x, z);
      pos.setY(i, y);
      colorOf(y, x, paint);
      col.set([paint.r, paint.g, paint.b], i * 3);
    }
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    geo.computeVertexNormals();
    scene.add(new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, flatShading: true })));
    wxAdd(S, new T.PlaneGeometry(7.5, 14), 0x2f6fd0, [14.25, 0, 0], { transparent: true, opacity: 0.55 }).rotation.x =
      -Math.PI / 2;
    // the water: a strip of blue along each path, wider as the river grows
    const waterY = (x, z) => Math.max(land(x, z), 0.02) + 0.04,
      strip = (k, from, to, main) => {
        const steps = Math.round((to - from) / 0.2),
          verts = [],
          idx = [];
        for (let i = 0; i <= steps; i++) {
          const x = from + (i / steps) * (to - from),
            z = pathZ(x, k),
            w = main ? 0.18 + 0.6 * smooth(0.1, 0.8, share(x)) : 0.6 - 0.3 * smooth(COAST, END, x);
          verts.push(x, waterY(x, z - w), z - w, x, waterY(x, z + w), z + w);
        }
        for (let i = 0; i < steps; i++) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
        const g = new T.BufferGeometry();
        g.setAttribute("position", new T.Float32BufferAttribute(verts, 3));
        g.setIndex(idx);
        g.computeVertexNormals();
        scene.add(
          new T.Mesh(g, new T.MeshStandardMaterial({ color: 0x3aa0ff, emissive: 0x1c5fb0, side: T.DoubleSide })),
        );
      };
    strip(0, X0 + 0.5, COAST, true);
    BRANCH_Z.forEach((_, k) => strip(k, COAST, END, false));
    const marker = wxAdd(S, new T.SphereGeometry(0.28, 16, 12), 0xffc83d, [0, 0, 0], { emissive: 0xffc83d }),
      nameTag = life4Name(S, "Mountain stream", [0, 0, 0], 0.6),
      youName = life4Name(S, "yellow ball: you", [0, 0, 0], 0.5),
      dotsName = life4Name(S, "dots: fine silt", [0, 0, 0], 0.5),
      N = 30,
      rnd = heatRand(9),
      phase = Float32Array.from({ length: N }, () => rnd() * 3 - 1.5),
      side = Float32Array.from({ length: N }, () => rnd() * 2 - 1),
      bits = new T.InstancedMesh(new T.SphereGeometry(1, 8, 6), new T.MeshStandardMaterial({ roughness: 1 }), N),
      dummy = new T.Object3D(),
      LEN = END - X0 - 0.5;
    bits.frustumCulled = false;
    scene.add(bits);
    // names of the places along the whole river; they show only when the whole river is in view
    const places = [
      life4Name(S, "mountains: ice and snow", [-14, 12, 0], 0.6),
      life4Name(S, "sea", [14.5, 1.2, -4.5], 0.6),
      life4Name(S, "delta", [13.3, 1.5, 5.2], 0.6),
    ];
    places.forEach((n) => (n.visible = false));
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 56;
    let along = 15, // how far along the river, per cent
      numbers = false,
      playing = !S.calm,
      whole = false,
      stage = WX_STAGES[0],
      said = "";
    const place = () => {
        const x = X0 + 0.5 + (along / 100) * LEN,
          z = pathZ(x, 1),
          y = waterY(x, z);
        stage = [...WX_STAGES].reverse().find((st) => along / 100 >= st.from);
        marker.position.set(x, y + 0.25, z);
        nameTag.position.set(x, y + 1.1, z);
        nameTag.userData.set(whole ? `${stage.name}: yellow ball` : stage.name);
        places[2].visible = whole && stage.name !== "Delta";
        youName.visible = dotsName.visible = !whole;
        const k = camera.position.distanceTo(S.orbit.target) / 10.5; // the names grow as the view moves back
        nameTag.position.y = y + 1.1 * k;
        youName.position.set(x, y + 0.1, z + 1.4 * k);
        dotsName.position.set(x + 3.4 * k, y + 0.1, z + 1.6 * k);
        dotsName.userData.set(`dots: ${stage.dots}`);
        bits.material.color.set(stage.color);
        // the camera goes along with the water, unless the whole river is in view; it looks a little below the water, so
        // the water sits in the top two thirds of the picture
        const d = camera.position.distanceTo(S.orbit.target),
          to = new T.Vector3(...(whole ? [0, 1, 0] : [x, y, z])).add(
            new T.Vector3(0, 1, 0).applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * d),
          );
        if (!whole) camera.position.add(to.clone().sub(S.orbit.target));
        S.orbit.target.copy(to);
        wxTagSize(S, d);
        const t = Math.min(1, along / 100),
          words = `${stage.says}${numbers ? ` About ${Math.round(real(t))} m above the sea and ${Math.round(t * 2500)} km from the start, if this were the Ganga.` : ""} Like the Ganga, but shorter and straighter.`;
        if (words !== said) S.say((said = words));
      },
      carry = (dt) => {
        const x0 = X0 + 0.5 + (along / 100) * LEN;
        for (let i = 0; i < N; i++) {
          phase[i] += stage.speed * dt * 0.5;
          if (phase[i] > 1.5) phase[i] -= 3;
          const x = Math.min(END, Math.max(X0 + 0.5, x0 + phase[i])),
            z = pathZ(x, 1) + side[i] * 0.25;
          dummy.position.set(x, waterY(x, z) + stage.size, z);
          dummy.scale.setScalar(stage.size * (0.8 + 0.2 * (i % 3)));
          dummy.updateMatrix();
          bits.setMatrixAt(i, dummy.matrix);
        }
        bits.instanceMatrix.needsUpdate = true;
      },
      slider = S.slider("Follow the river", [0, 100, along, 0.5], " %", (v) => {
        along = v;
        place();
      });
    S.buttons([["Play or pause", () => (playing = !playing)]]);
    S.toggle("See the whole river", false, (on) => {
      whole = on;
      places[0].visible = places[1].visible = on;
      camera.position.set(on ? 0 : S.orbit.target.x, on ? 30 : 4.5, on ? 33 : 8.5 + S.orbit.target.z);
      place();
    });
    S.toggle("Show numbers", false, (on) => ((numbers = on), place()));
    S.frame((dt) => {
      if (playing && !S.calm) slider.set(along + dt * 3 > 100 ? 0 : along + dt * 3);
      carry(S.calm ? 0 : dt);
    });
  },
};
