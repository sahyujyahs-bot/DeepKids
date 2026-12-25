/* 3D scenes for the topics about people and places: what each chair sees, a shadow on a cloth, the Sun patch in a room,
   room to stop, a ramp at a step, Moon-months in a Sun-year, a message's journey, a habit moving in, the Mango Machine,
   lost links, seen in the dark, and a memory walk (list: app/content/3d_sims/MASTER.md, batches 1, 2, 6, 7 and 10).
   Engine: 12-sim-engine.js. lifeMat, lifeMesh and lifeButtons come from 12-sims-life.js; sunSlider and sunClockSlider
   from 12-sims-sunsky.js; MONTH_NAMES from 12-sims-seasons.js. */

// ---- Shared pieces -----------------------------------------------------------------------------------------------
const socBox = (T, size, color, at, extra) => lifeMesh(T, new T.BoxGeometry(...size), lifeMat(T, color, 1, extra), at);
const socRod = (T, [rTop, rBottom, h], color, at, extra) =>
  lifeMesh(T, new T.CylinderGeometry(rTop, rBottom, h, 24), lifeMat(T, color, 1, extra), at);
const socBall = (T, r, color, at, extra) =>
  lifeMesh(T, new T.SphereGeometry(r, 24, 16), lifeMat(T, color, 1, extra), at);
// a simple person, h tall: a body and a head
const socPerson = (T, color, h) => {
  const g = new T.Group();
  g.add(
    socRod(T, [h * 0.15, h * 0.21, h * 0.62], color, [0, h * 0.31, 0]),
    socBall(T, h * 0.17, 0xc98a5e, [0, h * 0.8, 0]),
  );
  return g;
};
// a straight pipe or cable from a to b
const socPipe = (T, a, b, r, color, extra) => {
  const [p, q] = [new T.Vector3(...a), new T.Vector3(...b)],
    m = socRod(T, [r, r, p.distanceTo(q)], color, [0, 0, 0], extra);
  m.position.copy(p).add(q).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), q.sub(p).normalize());
  return m;
};
// where the child looks from, what at, and how far the view may pull back; the view never dips under the ground
const socLook = (S, from, to, far) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...to);
  S.orbit.minDistance = 2;
  S.orbit.maxDistance = far;
  S.orbit.maxPolarAngle = Math.PI / 2 - 0.03;
};
const socChosen = (buttons, i) => buttons.forEach((b, j) => b.setAttribute("aria-pressed", i === j));

// ---- The other chair (me-and-others) -----------------------------------------------------------------------------
const CHAIR_VIEWS = [
  "The banana is right of the tumbler. The tumbler hides the lime.",
  "The lime shows, right of the tumbler. The banana lies in front.",
  "The lime is in front. The banana is left of the tumbler.",
  "The lime is left of the tumbler. The tumbler hides most of the banana.",
];
SIMS["other-chair"] = {
  title: "The other chair",
  run(S) {
    const { T, scene } = S,
      eye = new T.PerspectiveCamera(42, 1, 0.1, 50),
      card = lifeMesh(T, new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({ color: 0x24345c }), [0, 0, -0.3]),
      banana = lifeMesh(T, new T.TorusGeometry(0.34, 0.075, 10, 20, 1.7), lifeMat(T, 0xf2cf3a), [1.02, 1.13, 0.05]),
      chairNames = [0, 1, 2, 3].map((k) =>
        S.label("", [Math.sin((k * Math.PI) / 2) * 3.2, 2.3, Math.cos((k * Math.PI) / 2) * 3.2], 0.6),
      ),
      people = [0, 1, 2, 3].map((k) => {
        const a = (k * Math.PI) / 2,
          [x, z] = [Math.sin(a) * 2.75, Math.cos(a) * 2.75],
          chair = new T.Group(),
          who = socPerson(T, 0x8a93a8, 1.25);
        chair.add(socBox(T, [0.8, 0.1, 0.8], 0x9a6a3c, [0, 0.6, 0]), socBox(T, [0.8, 0.9, 0.1], 0x9a6a3c, [0, 1, 0.4]));
        chair.position.set(x, 0, z);
        chair.rotation.y = a;
        who.position.set(x, 0.65, z);
        scene.add(chair, who);
        return who;
      });
    let seat = 0;
    const show = () => {
      const a = (seat * Math.PI) / 2;
      people.forEach((who, k) => who.children[0].material.color.set(k === seat ? 0xff8a3d : 0x8a93a8));
      chairNames.forEach((n, k) => n.userData.set(k === seat ? `Chair ${k + 1}: you` : `Chair ${k + 1}`));
      eye.position.set(Math.sin(a) * 2.75, 1.67, Math.cos(a) * 2.75);
      eye.lookAt(0, 1.2, 0);
      S.say(`Chair ${seat + 1} (orange) sees this: ${CHAIR_VIEWS[seat]} Every chair's view is true.`);
    };
    banana.rotation.set(Math.PI / 2, 0, Math.PI / 2 - 0.85);
    card.layers.set(2);
    eye.layers.enable(2);
    eye.add(card);
    scene.add(
      eye,
      banana,
      socRod(T, [1.75, 1.75, 0.1], 0xd9b98a, [0, 1, 0]),
      socRod(T, [0.25, 0.4, 1], 0x8a5a2c, [0, 0.5, 0]),
      socRod(T, [3.9, 3.9, 0.06], 0x4d6b57, [0, -0.03, 0]),
      socRod(T, [0.24, 0.2, 0.62], 0xc9d3dc, [0, 1.36, 0], { metalness: 0.7, roughness: 0.3 }),
      socBall(T, 0.14, 0x9bd23c, [0, 1.19, -0.55]),
    );
    S.label("Tumbler", [-0.2, 2.2, 0.2], 0.55);
    S.label("Banana", [1.6, 1.6, 0.8], 0.55);
    S.label("Lime", [-1.1, 1.5, -0.9], 0.55);
    S.label("Table", [1.2, 0.9, 1.6], 0.55);
    S.label("Rug", [3.4, 0.1, -1.6], 0.55);
    socLook(S, [4.6, 7.4, 9], [-1.2, -1.4, 1.0], 18);
    S.inset(eye, "Orange's view", [0.02, 0.6, 0.3]);
    S.slider("Chair", [1, 4, 1, 1], "", (v) => ((seat = v - 1), show()));
    S.toggle("Guess first: hide the small view", false, (on) => (card.visible = on));
  },
};

// ---- The shadow screen (what-is-real) ----------------------------------------------------------------------------
const SHADOW_THINGS = [
  { name: "ball", geo: (T) => new T.SphereGeometry(0.6, 32, 20), color: 0xe2574c },
  { name: "tumbler", geo: (T) => new T.CylinderGeometry(0.6, 0.6, 1.4, 32), color: 0xc9d3dc },
  { name: "plate", geo: (T) => new T.CylinderGeometry(0.6, 0.6, 0.07, 32), color: 0xf3f1e7 },
];
// the shape a thing's shadow has when its round end is turned `a` degrees away from the cloth
const shadowShape = (name, a) =>
  name === "ball" || a < 8
    ? "a round disc"
    : name === "tumbler"
      ? a > 82
        ? "a rectangle"
        : "a box with round ends"
      : a > 82
        ? "a thin line"
        : "an oval";
SIMS["shadow-screen"] = {
  title: "The shadow screen",
  run(S) {
    const { T, scene } = S,
      AT = [0.1, 1.7, -1.9],
      cloth = () =>
        new T.MeshBasicMaterial({ color: 0xf3ead2, side: T.DoubleSide, transparent: true, depthWrite: false }),
      dark = new T.MeshBasicMaterial({
        color: 0x23232e,
        polygonOffset: true,
        polygonOffsetFactor: -4,
        polygonOffsetUnits: -4,
      }),
      front = lifeMesh(T, new T.PlaneGeometry(4, 3.2), cloth(), [0, 1.7, 0]),
      side = lifeMesh(T, new T.PlaneGeometry(4, 3.2), cloth(), [2, 1.7, -2]),
      thing = new T.Mesh(SHADOW_THINGS[1].geo(T), lifeMat(T, 0xffffff)),
      // a far lamp throws a shadow the same size and shape as the thing seen from the lamp: the thing pressed flat
      flat = (at, squash) => {
        const g = new T.Group(),
          m = new T.Mesh(thing.geometry, dark);
        g.position.set(...at);
        g.scale.set(...squash);
        g.add(m);
        scene.add(g);
        return m;
      },
      onFront = flat([AT[0], AT[1], 0], [1, 1, 0.012]),
      onSide = flat([2, AT[1], AT[2]], [0.012, 1, 1]),
      lamps = [
        [AT[0], AT[1], -5.6],
        [-3.6, AT[1], AT[2]],
      ].map((at) => socBall(T, 0.22, 0xffd45a, at, { emissive: 0xffc83d })),
      names = [S.label("Lamp", [AT[0], 2.5, -5.6], 0.8), S.label("Side lamp", [-3.6, 2.5, AT[2]], 0.8)],
      thingName = S.label("", [AT[0], 2.8, AT[2]], 0.8),
      shadowNames = [S.label("Shadow", [AT[0], 0.6, 0.05], 0.8), S.label("Side shadow", [2, 0.6, AT[2]], 0.8)];
    let which = 1,
      turn = 0,
      second = false,
      peek = false;
    const show = () => {
      const { name, color, geo } = SHADOW_THINGS[which],
        [a, b] = [shadowShape(name, turn), shadowShape(name, 90 - turn)];
      if (thing.userData.is !== which) {
        thing.geometry.dispose();
        thing.geometry = onFront.geometry = onSide.geometry = geo(T);
        thing.userData.is = which;
      }
      thing.material.color.set(color);
      for (const m of [thing, onFront, onSide]) m.rotation.set(Math.PI / 2, 0, (-turn * Math.PI) / 180);
      thing.visible = lamps[0].visible = names[0].visible = thingName.visible = peek;
      lamps[1].visible = names[1].visible = peek && second;
      onSide.visible = shadowNames[1].visible = second;
      thingName.userData.set(name[0].toUpperCase() + name.slice(1));
      front.material.opacity = side.material.opacity = peek ? 0.55 : 1;
      S.say(
        (second
          ? `The front cloth shows ${a}. The side cloth shows ${b}. Two views tell more than one.`
          : `The cloth shows ${a}. ${a === "a round disc" ? "A ball, tumbler or plate can all make this shadow: it is true but leaves things out." : "Turning the thing changed the shadow, not the thing."}`) +
          (peek ? ` Behind the cloth: a ${name}.` : " Guess what is behind, then peek."),
      );
    };
    thing.position.set(...AT);
    side.rotation.y = Math.PI / 2;
    scene.add(front, side, thing, ...lamps, socBox(T, [9, 0.1, 9], 0x4a4f63, [-0.5, 0.02, -2]));
    S.label("Front cloth", [0, 3.6, 0], 0.8);
    S.label("Side cloth", [2, 3.6, -2.2], 0.8);
    socLook(S, [6.3, 3.4, 5.6], [0.9, 0.7, -0.9], 18);
    const buttons = lifeButtons(
      S,
      SHADOW_THINGS.map(({ name }, i) => [name[0].toUpperCase() + name.slice(1), () => pick(i)]),
    );
    const pick = (i) => ((which = i), socChosen(buttons, i), show());
    S.slider("Turn the thing", [0, 90, 0, 5], "°", (v) => ((turn = v), show()));
    S.toggle("Light the side lamp too", false, (on) => ((second = on), show()));
    S.toggle("Peek behind the cloth", false, (on) => ((peek = on), show()));
    pick(1);
  },
};

// ---- The Sun patch (my-house) ------------------------------------------------------------------------------------
SIMS["sun-patch"] = {
  title: "The Sun patch",
  run(S) {
    const { T, scene } = S,
      H = 2.7, // how high the walls are
      wall = lifeMat(T, 0xe9dcc0),
      unseen = new T.MeshBasicMaterial({ colorWrite: false, depthWrite: false }), // throws a shadow but is not drawn
      eastWall = new T.Group(),
      beamGeo = new T.BufferGeometry(),
      beam = new T.Mesh(
        beamGeo,
        new T.MeshBasicMaterial({
          color: 0xffe27a,
          transparent: true,
          opacity: 0.2,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      sunBall = socBall(T, 0.45, 0xffc83d, [0, 0, 0], { emissive: 0xffb300 }),
      sunName = S.label("Sun", [0, 0, 0], 0.8),
      patchName = S.label("Sun patch", [0, 0, 0], 0.75),
      solid = (size, at, mat = wall) => {
        const m = lifeMesh(T, new T.BoxGeometry(...size), mat, at);
        m.castShadow = m.receiveShadow = true;
        return m;
      };
    let hour = 8.5,
      big = false;
    const show = () => {
      const e = ((hour - 6) / 12) * Math.PI, // how high the Sun is: it rises in the east (+x) and sets in the west
        dir = new T.Vector3(Math.cos(e), Math.sin(e), 0.22).normalize(),
        [z0, y0, y1] = big ? [1.15, 0.5, 2.2] : [0.6, 1, 1.9],
        // the window's four corners, and where a straight line from the Sun through each one lands (floor or far wall)
        corners = [
          [-z0, y0],
          [z0, y0],
          [z0, y1],
          [-z0, y1],
        ].map(([z, y]) => new T.Vector3(2, y, z)),
        lands = corners.map((c) => c.clone().addScaledVector(dir, -Math.min(c.y / Math.max(dir.y, 1e-4), 4 / dir.x))),
        pts = [...corners, ...lands].flatMap((p) => [p.x, p.y + 0.012, p.z]);
      eastWall.clear();
      eastWall.add(
        solid([0.14, y0, 4.14], [2.07, y0 / 2, 0]),
        solid([0.14, H - y1, 4.14], [2.07, (H + y1) / 2, 0]),
        solid([0.14, y1 - y0, 2 - z0 + 0.07], [2.07, (y0 + y1) / 2, -(2 + z0 + 0.07) / 2]),
        solid([0.14, y1 - y0, 2 - z0 + 0.07], [2.07, (y0 + y1) / 2, (2 + z0 + 0.07) / 2]),
      );
      S.sun.position.copy(dir).multiplyScalar(14);
      S.sun.intensity = dir.y > 0.02 ? 3 : 0;
      sunBall.position
        .copy(dir)
        .multiplyScalar(4.7)
        .setY(Math.max(0.3, dir.y * 4.7));
      sunName.position.copy(sunBall.position).add(new T.Vector3(0.6, 0.9, 0));
      beam.visible = patchName.visible = dir.x > 0.03 && dir.y > 0.02;
      if (beam.visible) {
        patchName.position
          .set(0, 0, 0)
          .add(lands[0])
          .add(lands[1])
          .add(lands[2])
          .add(lands[3])
          .multiplyScalar(0.25)
          .add(new T.Vector3(-0.3, 0.7, 0.9));
        beamGeo.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
        beamGeo.setIndex(
          [
            [0, 1, 5, 4],
            [1, 2, 6, 5],
            [2, 3, 7, 6],
            [3, 0, 4, 7],
          ].flatMap(([a, b, c, d]) => [a, b, c, a, c, d]),
        );
      }
      S.say(
        hour >= 17.9 || hour <= 6.1
          ? "The Sun is at the edge of the sky and the room is dim. Slide the time to bring the Sun up."
          : !beam.visible
            ? "The Sun is in the west now. Light cannot bend round a wall, so no patch comes in the east window. Light bounced from sky and ground still softly lights the room."
            : `The Sun is ${e < 0.6 ? "low in the east" : e < 1.2 ? "climbing" : "high"}. Its light goes straight through the window and makes a patch ${e < 0.6 ? "far across the room" : e < 1.2 ? "on the floor" : "close under the window"}. The patch moves as the Sun moves.`,
      );
    };
    S.gl.shadowMap.enabled = true;
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(2048, 2048);
    Object.assign(S.sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 });
    S.sun.shadow.bias = -0.0006;
    S.ambient.intensity = 0.75;
    beam.frustumCulled = false; // its corners move
    scene.add(
      eastWall,
      beam,
      sunBall,
      solid([4.28, 0.1, 4.28], [0, -0.05, 0], lifeMat(T, 0xb98a5a)),
      solid([4.28, H, 0.14], [0, H / 2, -2.07]),
      solid([0.14, H, 4.14], [-2.07, H / 2, 0]),
      solid([4.28, 0.1, 4.28], [0, H + 0.05, 0], unseen),
      solid([4.28, H, 0.14], [0, H / 2, 2.07], unseen),
      solid([1.1, 0.5, 1.6], [-1.3, 0.25, -1.1], lifeMat(T, 0x5b8fd0)),
      socRod(T, [8, 8, 0.06], 0x6c8f4e, [0, -0.14, 0]),
    );
    S.label("East window", [2.1, 3.3, 0], 0.8);
    S.label("West wall", [-2.1, 3.3, 0], 0.8);
    S.label("Box", [-1.3, 1.1, -1.1], 0.8);
    S.label("Floor", [0.2, 0.05, 1.7], 0.8);
    socLook(S, [1.2, 7, 10.8], [0, 0.6, 0], 22);
    sunClockSlider(S, "Time", [6, 18, 8.5], (v) => ((hour = v), show()));
    S.toggle("A bigger window", false, (on) => ((big = on), show()));
  },
};

// ---- Room to stop (getting-around) -------------------------------------------------------------------------------
const STOP_M = 0.2; // one metre in the picture
const STOP_BUS = 12; // a city bus is about 12 metres long
// how far a bus rolls while the driver is still reacting (about one second), and then while braking, in metres
const stopRoom = (kmh, wet) => {
  const v = kmh / 3.6;
  return [v * 1, (v * v) / (2 * 9.8 * (wet ? 0.4 : 0.6))];
};
SIMS["stopping-distance"] = {
  title: "Room to stop",
  run(S) {
    const { T, scene } = S,
      bus = new T.Group(),
      strip = (color) => lifeMesh(T, new T.BoxGeometry(1, 0.04, 0.7), lifeMat(T, color), [0, 0.03, 1.15]),
      [think, brake] = [strip(0xffd23f), strip(0xf0603a)],
      road = socBox(T, [18, 0.1, 3.2], 0x3d4150, [4.6, -0.05, 0.2]),
      names = [S.label("Thinking", [0, 0.25, 2.1], 0.8), S.label("Braking", [0, 0.8, 1.15], 0.8)],
      busName = S.label("Bus", [0, 2.35, -0.3], 0.8),
      lamp = socBall(T, 0.2, 0xff3b30, [0, 2.1, -1.5], { emissive: 0xff2010 });
    let kmh = 30,
      wet = false,
      metres = false,
      drive = null; // seconds since the bus set off, while it is being driven
    const where = (t) => {
      // the bus's nose, in metres past the place where the driver sees red, t seconds after passing it
      const v = kmh / 3.6,
        [a, b] = stopRoom(kmh, wet),
        tb = (2 * b) / v; // braking evenly from v to 0 over b metres takes this long
      return t < 1 ? v * t : t < 1 + tb ? a + v * (t - 1) - (v * (t - 1) ** 2) / (2 * tb) : a + b;
    };
    const show = () => {
      const [a, b] = stopRoom(kmh, wet),
        buses = ((a + b) / STOP_BUS).toFixed(1);
      think.scale.x = a * STOP_M;
      think.position.x = (a * STOP_M) / 2;
      brake.scale.x = b * STOP_M;
      brake.position.x = (a + b / 2) * STOP_M;
      names[0].position.x = (a * STOP_M) / 2;
      names[1].position.x = (a + b / 2) * STOP_M;
      names[0].userData.set(metres ? `Thinking ${Math.round(a)} m` : "Thinking");
      names[1].userData.set(metres ? `Braking ${Math.round(b)} m` : "Braking");
      road.material.color.set(wet ? 0x2a3550 : 0x3d4150);
      road.material.roughness = wet ? 0.15 : 0.9;
      if (drive === null) bus.position.x = (a + b) * STOP_M;
      busName.position.x = bus.position.x - (STOP_BUS * STOP_M) / 2;
      S.say(
        `At ${kmh} km/h on a ${wet ? "wet" : "dry"} road the bus needs about ${buses} bus-lengths to stop. Yellow: still reacting. Red: braking.${metres ? " Rough figures: real room varies." : kmh >= 40 ? " Twice the speed needs four times the braking room." : ""}`,
      );
    };
    bus.add(
      socBox(T, [STOP_BUS * STOP_M, 0.95, 0.8], 0xd9382e, [(-STOP_BUS * STOP_M) / 2, 0.68, -0.3]),
      socBox(T, [STOP_BUS * STOP_M - 0.3, 0.3, 0.82], 0xbfe3ff, [(-STOP_BUS * STOP_M) / 2 - 0.05, 0.86, -0.3]),
      ...[-0.5, -2.4].flatMap((x) => [0.12, -0.72].map((z) => socRod(T, [0.2, 0.2, 0.1], 0x15171c, [x, 0.2, z]))),
    );
    bus.children.slice(2).forEach((w) => (w.rotation.x = Math.PI / 2));
    scene.add(bus, think, brake, road, lamp, socRod(T, [0.05, 0.05, 2.1], 0x8a8f9c, [0, 1.05, -1.5]));
    scene.add(
      socBox(T, [0.08, 0.02, 3.2], 0xffffff, [0, 0.02, 0.2]),
      socBox(T, [19, 0.08, 8], 0x55704a, [4.6, -0.12, 0]),
    );
    for (let n = 1; n * STOP_BUS * STOP_M < 11.5; n++) {
      scene.add(socBox(T, [0.05, 0.5, 0.05], 0xffffff, [n * STOP_BUS * STOP_M, 0.25, -1.4]));
      S.label(n === 1 ? "1 bus" : `${n} buses`, [n * STOP_BUS * STOP_M, 0.75, -1.4], 0.8);
    }
    S.label("Red light", [0, 2.8, -1.5], 0.8);
    S.label("Road", [-2.2, 0.1, 0.4], 0.8);
    socLook(S, [4.6, 5.6, 12.6], [4.6, -1.8, 0], 26);
    S.slider("Speed", [10, 60, 30, 5], " km/h", (v) => ((kmh = v), (drive = null), show()));
    S.toggle("Wet road", false, (on) => ((wet = on), (drive = null), show()));
    S.toggle("Show metres", false, (on) => ((metres = on), show()));
    S.buttons([
      [
        "Drive",
        () => {
          const [a, b] = stopRoom(kmh, wet);
          drive = S.calm ? null : -3 / (kmh / 3.6); // set off 3 metres before the red lamp comes into view
          if (S.calm) bus.position.x = (a + b) * STOP_M;
        },
      ],
    ]);
    S.frame((dt) => {
      if (drive === null) return;
      drive += dt;
      bus.position.x = (drive < 0 ? (drive * kmh) / 3.6 : where(drive)) * STOP_M;
      busName.position.x = bus.position.x - (STOP_BUS * STOP_M) / 2;
      if (drive > 1 + (2 * stopRoom(kmh, wet)[1]) / (kmh / 3.6) + 0.5) drive = null;
    });
  },
};

// ---- A ramp at a step (caring-for-others) ------------------------------------------------------------------------
const RAMP_RISE = 0.45; // the climb to the door, in metres: three steps of 15 cm
SIMS["wheelchair-ramp"] = {
  title: "A ramp at the step",
  run(S) {
    const { T, scene } = S,
      ramp = socBox(T, [1, 0.08, 1.3], 0xc9b28a, [0, 0, 0]),
      chair = new T.Group(),
      arrow = (color) => {
        const g = new T.Group();
        g.add(
          socRod(T, [0.05, 0.05, 1], color, [0, 0.5, 0]),
          lifeMesh(T, new T.ConeGeometry(0.14, 0.3, 16), lifeMat(T, color), [0, 1.15, 0]),
        );
        scene.add(g);
        return g;
      },
      // an arrow from a point, `len` long, leaning `lean` radians from straight up towards the door
      aim = (g, [x, y, z], len, lean) => {
        g.position.set(x, y, z);
        g.rotation.z = -lean;
        g.children[0].scale.y = Math.max(len - 0.3, 0.01);
        g.children[0].position.y = Math.max(len - 0.3, 0.01) / 2;
        g.children[1].position.y = Math.max(len - 0.15, 0.15);
      },
      [push, lift] = [arrow(0xff8a3d), arrow(0x6fb7ff)],
      names = [S.label("Orange: push", [0, 0, 0], 0.7), S.label("Blue: lift up", [0.2, 3.2, -1.6], 0.7)],
      rampName = S.label("Ramp", [0, 0, 0.9], 0.7),
      chairName = S.label("Wheelchair", [0, 0, 0.9], 0.7),
      wheel = (z) => lifeMesh(T, new T.TorusGeometry(0.3, 0.035, 8, 24), lifeMat(T, 0x2a2d36), [0, 0.3, z]),
      rider = socPerson(T, 0x7a4fb5, 0.95);
    let run = 1.5,
      wet = false,
      numbers = false;
    const show = () => {
      const long = Math.hypot(run, RAMP_RISE),
        tilt = Math.atan2(RAMP_RISE, run),
        slips = RAMP_RISE / run > (wet ? 0.25 : 0.6), // wheels grip only while the slope is gentler than the grip of the surface
        gentle = run >= RAMP_RISE * 12 - 0.01,
        at = slips ? -run - 0.55 : -run / 2,
        up = slips ? 0 : RAMP_RISE / 2,
        times = long / RAMP_RISE;
      ramp.scale.x = long;
      ramp.position.set(-run / 2, RAMP_RISE / 2 - 0.04, 0);
      ramp.rotation.z = tilt;
      ramp.material.color.set(wet ? 0x8f8f7a : 0xc9b28a);
      ramp.material.roughness = wet ? 0.15 : 0.8;
      chair.position.set(at, up + 0.04, 0);
      chair.rotation.z = slips ? 0 : tilt;
      aim(push, [at - 0.5, up + 0.75, 0], (2.4 * RAMP_RISE) / long, Math.PI / 2 - (slips ? 0 : tilt));
      aim(lift, [0.2, 0.55, -1.6], 2.4, 0);
      push.visible = names[0].visible = !slips;
      names[0].position.set(at - 1.3, up + 1.7, 0);
      rampName.position.set(-run / 2, RAMP_RISE / 2 - 0.5, 0.9);
      chairName.position.set(at - 1.4, up + 0.7, 0.5);
      S.say(
        (slips
          ? "This wet ramp is so steep that the wheels slip. A longer or rougher ramp gives grip."
          : `The orange push is about ${times.toFixed(times < 5 ? 1 : 0)} times smaller than the blue lift. The way is longer by the same amount.${gentle ? " Gentle enough for most users to climb alone." : run < 2.5 ? " Still steep: the chair can roll back." : ""}`) +
          (numbers
            ? ` ${run.toFixed(2)} m of ramp for ${RAMP_RISE} m up. Many rules, India's too, ask 12 m per 1 m.`
            : ""),
      );
    };
    rider.position.set(0, 0.42, 0);
    chair.add(
      wheel(0.32),
      wheel(-0.32),
      socBox(T, [0.5, 0.07, 0.55], 0x3b6fb5, [0, 0.42, 0]),
      socBox(T, [0.07, 0.55, 0.55], 0x3b6fb5, [-0.25, 0.7, 0]),
      rider,
    );
    scene.add(
      ramp,
      chair,
      socBox(T, [2.4, RAMP_RISE, 4.4], 0xa9a39a, [1.2, RAMP_RISE / 2, 0]),
      socBox(T, [0.3, 2.6, 4.4], 0xe7d7b5, [2.25, RAMP_RISE + 1.3, 0]),
      socBox(T, [0.32, 1.9, 0.95], 0x7a4a2a, [2.24, RAMP_RISE + 0.95, 0]),
      socBox(T, [14, 0.1, 8], 0x6c8f4e, [-2.5, -0.05, 0]),
      ...[0, 1, 2].map((k) =>
        socBox(T, [0.3, (RAMP_RISE / 3) * (3 - k), 1.2], 0x8d877e, [-0.15 - k * 0.3, (RAMP_RISE / 6) * (3 - k), -1.6]),
      ),
    );
    S.label("Door", [2.2, 3.5, 0], 0.7);
    S.label("Stairs", [1.2, 0.8, -1.6], 0.7);
    S.label("Doorstep", [1.2, 0.95, 1.7], 0.7);
    S.label("Grass", [-6.5, 0.1, -1.5], 0.7);
    socLook(S, [-2.6, 3.2, 10.4], [-1.6, -0.5, 0], 22);
    S.slider("Ramp length", [1, 6, 1.5, 0.25], " m", (v) => ((run = v), show()));
    S.toggle("Wet ramp", false, (on) => ((wet = on), show()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), show()));
  },
};

// ---- Twelve Moon-months in one Sun-year (festivals) --------------------------------------------------------------
const SOC_MOON_MONTH = 29.53; // days from one new Moon to the next
const SOC_SUN_YEAR = 365.24; // days in one year of seasons
SIMS["moon-months"] = {
  title: "Twelve Moon-months in one Sun-year",
  run(S) {
    const { T, scene } = S,
      R = 3,
      turn = (days) => (days / SOC_SUN_YEAR) * 2 * Math.PI,
      // a piece of a ring, `days` long, in the flat circle of the year
      arc = (r, days, color, tube = 0.09) =>
        new T.Mesh(
          new T.TorusGeometry(r, tube, 8, 24, turn(days)),
          lifeMat(T, color, 1, { emissive: color, emissiveIntensity: 0.25 }),
        ),
      spot = (r, days) => [r * Math.cos(turn(days)), 0, -r * Math.sin(turn(days))],
      moonYear = new T.Group(),
      months = Array.from({ length: 13 }, (_, k) => {
        const m = arc(
          R + (k === 12 ? 0.8 : 0.45),
          SOC_MOON_MONTH - 1.2,
          k === 12 ? 0xffc83d : k % 2 ? 0x9fc4ff : 0xdfe9ff,
          0.12,
        ); // the thirteenth sits outside: it runs past the start
        m.rotation.z = turn(k * SOC_MOON_MONTH);
        moonYear.add(m);
        return m;
      }),
      GAP = SOC_SUN_YEAR - 12 * SOC_MOON_MONTH, // days by which twelve Moon-months fall short of a Sun-year
      gap = arc(R + 0.45, GAP, 0xff5a4d, 0.12),
      pin = lifeMesh(T, new T.ConeGeometry(0.16, 0.5, 12), lifeMat(T, 0xff8a3d), [R + 0.45, 0, 0.3]),
      startName = S.label("Start", [0, 0, 0], 0.85),
      gapName = S.label("11 days short", [0, 0, 0], 0.85),
      monthName = S.label("12 Moon-months", [0, 0, 0], 0.85);
    let year = 1,
      patch = false;
    const show = () => {
      // how many days before its first place this Moon-year starts, and whether it holds a thirteenth month
      let early = 0,
        extra = false;
      for (let y = 1; y <= year; y++) {
        extra = patch && early + GAP > SOC_MOON_MONTH; // the gap would pass a whole month: this year gets a thirteenth
        if (y < year) early += extra ? GAP - SOC_MOON_MONTH : GAP;
      }
      const from = 80 - early; // the day of the Sun-year on which this Moon-year starts
      moonYear.rotation.z = turn(from);
      months[12].visible = extra;
      gap.visible = !extra;
      startName.position.set(...spot(R + 1.3, from + 34));
      gapName.position.set(...spot(R + 1.3, from - (extra ? 45 : 40)));
      gapName.userData.set(extra ? "13th month" : "11 days short");
      monthName.position.set(...spot(R + 1.3, from + 8 * SOC_MOON_MONTH));
      S.say(
        year === 1
          ? "Twelve Moon-months (blue) end about 11 days short (red) of one Sun-year (white). A Sun calendar keeps Pongal in mid-January. Slide the years to see a Moon calendar."
          : `Year ${year}: the Moon-year starts ${Math.round(early % SOC_SUN_YEAR)} days earlier in the seasons.${
              extra
                ? " The gap is almost a month, so this year gets a 13th month (gold): adhika masa."
                : patch
                  ? " Many Indian calendars add a month once the gap nears one, so Diwali stays in its season."
                  : " Moon-only calendars, like the Islamic one, drift: Ramzan visits every season in about 33 years."
            }`,
      );
    };
    pin.rotation.x = Math.PI;
    gap.rotation.z = turn(12 * SOC_MOON_MONTH);
    moonYear.add(pin, gap);
    moonYear.rotation.x = -Math.PI / 2;
    const ring = arc(R, SOC_SUN_YEAR, 0xffffff, 0.04);
    ring.rotation.x = -Math.PI / 2;
    moonYear.rotation.order = "XYZ";
    scene.add(ring, moonYear, socBall(T, 0.55, 0xffc83d, [0, 0, 0], { emissive: 0xffb300 }));
    S.label("Sun", [0, 0.95, 0], 0.85);
    [0, 3, 6, 9].forEach((m) => S.label(MONTH_NAMES[m], spot(R - 0.8, 15 + m * 30.4), 0.8));
    S.label("White: Sun-year", spot(R + 1.0, 180), 0.8);
    scene.add(socBall(T, 0.13, 0x6fe08a, spot(R, 14), { emissive: 0x2f9a4a }));
    S.label("Pongal", spot(R + 1.0, 8), 0.8);
    S.camera.position.set(0, 12, 8.5);
    S.orbit.target.set(0, 0, 3);
    S.orbit.maxDistance = 22;
    S.slider("Year", [1, 34, 1, 1], "", (v) => ((year = v), show()));
    S.toggle("Add the 13th month", false, (on) => ((patch = on), show()));
  },
};

// ---- A message's journey (phones-and-internet) -------------------------------------------------------------------
const MESSAGE_STEPS = [
  "You tap Send. The phone turns your words into a signal.",
  "The phone sends radio waves (we cannot see them) through air and walls to the nearest tower.",
  "From the tower the message runs under the ground as flashes of light in a glass thread as thin as a hair.",
  "At the coast the cable dives into the sea. Sea cables, thick as a garden hose, join the countries.",
  "On the far shore, more glass cable carries the flashes to the tower nearest your friend.",
  "The tower sends radio waves to your friend's phone and your words appear, usually in under a second.",
];
SIMS["message-journey"] = {
  title: "A message's journey",
  run(S) {
    const { T, scene } = S,
      Z = 1.56, // the cut face of the land, where the buried cable shows
      // the stops on the way: each step of the journey ends at one of them
      way = [
        [[-4.9, 0.95, 0.6]],
        [[-3.3, 2.5, 0.6]],
        [
          [-3.3, 0, 0.6],
          [-3.3, -0.35, Z],
          [-1.75, -0.35, Z],
        ],
        [
          [-1.4, -1, Z],
          [1.4, -1, Z],
          [1.75, -0.35, Z],
        ],
        [
          [3.3, -0.35, Z],
          [3.3, 0, 0.6],
          [3.3, 2.5, 0.6],
        ],
        [[4.9, 0.95, 0.6]],
      ],
      stops = way.flat(),
      pulseName = S.label("Message", [0, 0, 0.6], 0.8),
      upTo = way.map((_, k) => way.slice(0, k + 1).flat().length - 1), // the stop that ends each step
      pulse = socBall(T, 0.17, 0xfff27a, [0, 0, 0], { emissive: 0xffe030 }),
      glow = new T.PointLight(0xffe27a, 3, 3),
      tower = (x) => {
        scene.add(
          socRod(T, [0.04, 0.12, 2.5], 0xd8dbe3, [x, 1.25, 0.6]),
          socBox(T, [0.36, 0.3, 0.1], 0xf2f4f8, [x, 2.3, 0.6]),
        );
        S.label("Phone tower", [x, 3.1, 0.6], 0.8);
      },
      home = (x, color, name) => {
        const who = socPerson(T, color, 0.95);
        who.position.set(x, 0, 0.6);
        scene.add(who, socBox(T, [0.14, 0.24, 0.04], 0x15171c, [x + (x < 0 ? 0.24 : -0.24), 0.9, 0.6]));
        scene.add(
          socBox(T, [1, 0.9, 1], 0xe7d7b5, [x, 0.45, -0.7]),
          lifeMesh(T, new T.ConeGeometry(0.85, 0.5, 4), lifeMat(T, 0xb4523a), [x, 1.15, -0.7]),
        );
        S.label(name, [x, 0.05, 1.5], 0.8);
        S.label("Radio waves", [x * 0.88, 2.35, 0.6], 0.7);
      },
      // a faint fan of radio waves leaving a phone towards its tower
      waves = (x, toRight) =>
        [0.5, 0.9, 1.3].map((r) => {
          const w = lifeMesh(T, new T.TorusGeometry(r, 0.02, 6, 20, 1.1), lifeMat(T, 0x9fd8ff, 0.7), [x, 0.95, 0.6]);
          w.rotation.z = toRight ? 0.25 : Math.PI - 1.35;
          scene.add(w);
          return w;
        });
    let step = 0,
      along = null; // how far the flying message has gone, counted in stops, while it is being sent
    const place = (f) => {
      const k = Math.min(Math.floor(f), stops.length - 2);
      pulse.position.fromArray(stops[k]).lerp(new T.Vector3(...stops[k + 1]), f - k);
      pulseName.position.copy(pulse.position).add(new T.Vector3(0, 0.6, 0.5));
    };
    const show = () => {
      if (along === null) place(upTo[step]);
      S.say(`${MESSAGE_STEPS[step]}${step === 3 ? " Not to scale: real sea cables are thousands of km long." : ""}`);
    };
    for (let k = 1; k < stops.length; k++)
      if (![1, stops.length - 1].includes(k)) scene.add(socPipe(T, stops[k - 1], stops[k], 0.05, 0xffa53d));
    waves(-4.9, true);
    waves(4.9, false);
    tower(-3.3);
    tower(3.3);
    home(-4.9, 0xff8a3d, "You");
    home(4.9, 0x3fb58a, "Friend");
    pulse.add(glow);
    scene.add(
      pulse,
      socBox(T, [4.1, 1.3, 3], 0x7a9a55, [-3.55, -0.65, 0]),
      socBox(T, [4.1, 1.3, 3], 0x7a9a55, [3.55, -0.65, 0]),
      socBox(T, [3, 0.25, 3], 0x8a6a45, [0, -1.18, 0]),
      lifeMesh(T, new T.BoxGeometry(3, 0.95, 2.98), lifeMat(T, 0x2f7fd0, 0.45, { depthWrite: false }), [0, -0.58, 0]),
      socBox(T, [0.5, 0.4, 0.5], 0xc9ccd6, [-1.85, 0.2, 1.2]),
      socBox(T, [0.5, 0.4, 0.5], 0xc9ccd6, [1.85, 0.2, 1.2]),
    );
    S.label("Glass cable", [-2.3, -0.9, Z], 0.7);
    S.label("Sea", [0, 0.45, 0], 0.8);
    S.label("Sea cable", [0, -1.65, Z], 0.7);
    S.label("Land", [-2.55, 0.1, 1.0], 0.7);
    S.camera.position.set(0, 3.4, 11.5);
    S.orbit.target.set(0, -0.6, 0);
    S.orbit.maxDistance = 24;
    const slider = S.slider("Step", [0, 5, 0, 1], "", (v) => ((step = v), (along = null), show()));
    S.buttons([
      [
        "Send",
        () => {
          if (S.calm) return slider.set((step + 1) % 6);
          slider.set(0);
          along = 0;
        },
      ],
    ]);
    S.frame((dt) => {
      if (along === null) return;
      along = Math.min(along + dt * 2.2, stops.length - 1);
      place(along);
      const now = upTo.findIndex((s) => along <= s);
      if (now !== step) (step = now), show();
      if (along >= stops.length - 1) (along = null), slider.set(5);
    });
  },
};

// ---- A habit moves in (brain-habits) -----------------------------------------------------------------------------
const HABIT_REPEATS = [1, 2, 5, 10, 20, 50, 100, 200, 500];
SIMS["habit-moves-in"] = {
  title: "A habit moves in",
  run(S) {
    const { T, scene } = S,
      front = socBall(T, 0.62, 0x4f8dff, [1.55, 0.55, 0], { emissive: 0x4f8dff }),
      deep = [
        [0.1, 0.05, 0.35],
        [0.1, 0.05, -0.35],
        [-0.25, -0.1, 0],
      ].map((at) => socBall(T, 0.3, 0xff9a3d, at, { emissive: 0xff9a3d })),
      names = [S.label("Front: plans", [1.7, 1.55, 0.8], 0.65), S.label("Deep: routines", [-0.1, 0.8, 0.9], 0.65)];
    let repeats = 1,
      surprise = false,
      share = 1; // how much of the work the planning front is doing, from 1 (all) to 0
    const show = () => {
      share = surprise ? 0.9 : 1 / (1 + repeats / 12);
      front.material.emissiveIntensity = 0.1 + share * 1.6;
      front.scale.setScalar(0.85 + share * 0.3);
      deep.forEach(
        (d) => ((d.material.emissiveIntensity = 0.1 + (1 - share) * 1.6), d.scale.setScalar(0.85 + (1 - share) * 0.4)),
      );
      names[0].material.opacity = 0.75 + share * 0.25;
      names[1].material.opacity = 1 - share * 0.25;
      S.say(
        surprise
          ? "A knot in the lace! The planning front steps back in at once. A habit is not fixed: the brain can take charge again."
          : repeats < 5
            ? "First tries at tying a lace: the front (blue) plans and pays attention, and works hard. A simple picture: real brain parts are not balls."
            : repeats < 60
              ? `After ${repeats} tries the deep clusters (orange), the basal ganglia, do more of the work. The front has less to do.`
              : `After ${repeats} tries the basal ganglia (orange) run the knot as one piece, freeing the front. Ann Graybiel saw this in maze-running rats; tries needed differ for everyone.`,
      );
    };
    scene.add(
      front,
      ...deep,
      lifeMesh(
        T,
        new T.SphereGeometry(1, 40, 28),
        lifeMat(T, 0xf0a9a0, 0.28, { depthWrite: false }),
        [0, 0.3, 0],
        [2.45, 1.75, 1.7],
      ),
      lifeMesh(
        T,
        new T.SphereGeometry(1, 24, 16),
        lifeMat(T, 0xd98f86, 0.45, { depthWrite: false }),
        [-1.6, -1, 0],
        [0.85, 0.6, 0.9],
      ),
      socRod(T, [0.28, 0.2, 1.3], 0xd9a79a, [-0.75, -1.75, 0]),
    );
    S.label("Forehead side", [3.0, -0.35, 0], 0.65);
    S.label("Brain", [-1.2, 2.1, 0], 0.7);
    S.label("Brain stem", [-1.4, -2.3, 0], 0.65);
    S.label("Little brain", [-2.7, -1.2, 0.6], 0.65);
    S.camera.position.set(0.6, 0, 10.5);
    S.orbit.target.set(0, -1.2, 0);
    S.orbit.maxDistance = 18;
    sunSlider(
      S,
      "Tries",
      [0, 8, 0, 1],
      (v) => String(HABIT_REPEATS[v]),
      (v) => ((repeats = HABIT_REPEATS[v]), show()),
    );
    S.toggle("Something new: a knot in the lace", false, (on) => ((surprise = on), show()));
    S.frame((dt, t) => {
      if (S.calm) return;
      const beat = 1 + 0.06 * Math.sin(t * 6);
      front.scale.setScalar((0.85 + share * 0.3) * (share > 0.5 ? beat : 1));
      deep.forEach((d) => d.scale.setScalar((0.85 + (1 - share) * 0.4) * (share > 0.5 ? 1 : beat)));
    });
  },
};

// ---- The Mango Machine (brains-and-computers) --------------------------------------------------------------------
const MANGOES = [
  [3, 0],
  [0, 3],
  [2, 2],
  [1, 1],
  [3, 2],
  [1, 3],
  [2, 1],
  [0, 1],
]; // each mango's softness and smell, scored 0 to 3
const MANGO_ENOUGH = 6; // the threshold: a total of 6 or more means "ripe"
const mangoRipe = ([soft, smell]) => 3 * soft + smell >= MANGO_ENOUGH; // what the person who knows mangoes says
SIMS["mango-machine"] = {
  title: "The Mango Machine",
  run(S) {
    const { T, scene } = S,
      UNIT = 0.15, // how tall one point of the total is drawn
      beans = [-0.9, 1].map((x) =>
        Array.from({ length: 4 }, (_, k) => {
          const b = lifeMesh(
            T,
            new T.SphereGeometry(0.16, 16, 10),
            lifeMat(T, 0x7a3b22),
            [x + Math.cos(k * 1.57 + 0.6) * 0.3, 0.22, Math.sin(k * 1.57 + 0.6) * 0.3],
            [1.3, 0.7, 0.9],
          );
          scene.add(b, socRod(T, [0.62, 0.5, 0.12], 0xe9e4d8, [x, 0.06, 0]));
          return b;
        }),
      ),
      total = socBox(T, [0.6, 1, 0.6], 0x8a93a8, [2.9, 0, 0]),
      mango = lifeMesh(T, new T.SphereGeometry(0.6, 28, 18), lifeMat(T, 0xf2b01e), [-2.9, 0.75, 0], [1.2, 0.95, 0.85]),
      names = [
        S.label("", [-2.9, 2.2, 0], 0.55),
        S.label("", [-2.9, 1.7, 0], 0.55),
        S.label("", [-0.9, 1.5, 0], 0.5),
        S.label("", [1.2, 1.5, 0], 0.5),
        S.label("", [2.9, 3.4, 0], 0.6),
      ],
      weights = [1, 1];
    let which = 0;
    const says = (m) => weights[0] * m[0] + weights[1] * m[1] >= MANGO_ENOUGH;
    const show = () => {
      const m = MANGOES[which],
        sum = weights[0] * m[0] + weights[1] * m[1],
        ripe = mangoRipe(m),
        right = MANGOES.filter((x) => says(x) === mangoRipe(x)).length;
      beans.forEach((pile, i) => pile.forEach((b, k) => (b.visible = k < weights[i])));
      total.scale.y = Math.max(sum * UNIT, 0.02);
      total.position.y = Math.max(sum * UNIT, 0.02) / 2;
      names[4].position.y = Math.max(sum, MANGO_ENOUGH) * UNIT + 0.5;
      total.material.color.set(sum >= MANGO_ENOUGH ? 0x57c27a : 0x8a93a8);
      mango.material.color.set(ripe ? 0xf2b01e : 0x8fba3a);
      names[0].userData.set(`Mango ${which + 1}: ${ripe ? "ripe" : "not ripe"}`);
      names[1].userData.set(`Machine: ${sum >= MANGO_ENOUGH ? "ripe" : "not ripe"}`);
      names[2].userData.set(`Soft ${m[0]} × ${weights[0]}`);
      names[3].userData.set(`Smell ${m[1]} × ${weights[1]}`);
      names[4].userData.set(`Total ${sum}`);
      S.say(
        `Total ${sum} ${sum >= MANGO_ENOUGH ? "reaches 6: the machine says ripe." : "is under 6: the machine says not ripe."} ${says(m) === ripe ? "Right." : `Wrong: Ajji, who knows mangoes, says ${ripe ? "ripe" : "not ripe"}. Tap Nudge.`} ${right === 8 ? "All 8 right! It only did sums: nothing here knows what a mango is." : `${right} of 8 mangoes right.`}`,
      );
    };
    scene.add(
      total,
      mango,
      socBox(T, [1, 0.04, 1], 0xff5a4d, [2.9, MANGO_ENOUGH * UNIT, 0]),
      socBox(T, [8.4, 0.1, 3], 0x6b5340, [0, -0.05, 0]),
    );
    S.label("Red plate: 6", [4.2, 0.5, 0.2], 0.5);
    S.label("Softness beans", [-0.9, 0.55, 0.9], 0.5);
    S.label("Smell beans", [1.1, 0.55, 0.9], 0.5);
    S.camera.position.set(0, 3.2, 8);
    S.orbit.target.set(0, -0.2, 0);
    S.orbit.maxDistance = 20;
    S.slider("Mango", [1, 8, 1, 1], "", (v) => ((which = v - 1), show()));
    const sliders = ["Softness beans", "Smell beans"].map((name, i) =>
      S.slider(name, [0, 4, 1, 1], "", (v) => ((weights[i] = v), show())),
    );
    S.buttons([
      [
        "Nudge",
        () => {
          // the perceptron rule: after a wrong answer, one bean more (or less) on each saucer whose score was above zero
          const m = MANGOES[which],
            by = says(m) === mangoRipe(m) ? 0 : mangoRipe(m) ? 1 : -1;
          m.forEach((score, i) => score && by && sliders[i].set(Math.max(0, Math.min(4, weights[i] + by))));
        },
      ],
      ["Next mango", () => ((which = (which + 1) % 8), show())],
    ]);
  },
};

// ---- Lost links (brains-that-struggle) ---------------------------------------------------------------------------
// the 24 links of a 4 by 4 grid of dots, as pairs of dot numbers (dot = row * 4 + column)
const LOST_LINKS = Array.from({ length: 16 }, (_, d) => [d % 4 < 3 && [d, d + 1], d < 12 && [d, d + 4]])
  .flat()
  .filter(Boolean);
// the links in a mixed-up order that is the same every time for a seed
const lostOrder = (seed) => {
  const order = LOST_LINKS.map((_, i) => i);
  for (let i = order.length - 1; i > 0; i--) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    const j = seed % (i + 1);
    [order[i], order[j]] = [order[j], order[i]];
  }
  return order;
};
// the shortest way from the left edge to the right edge over the links that are left: the list of links, or null
const lostWay = (alive) => {
  const from = new Map([0, 4, 8, 12].map((d) => [d, -1])),
    queue = [0, 4, 8, 12];
  for (let d = queue.shift(); d !== undefined; d = queue.shift()) {
    if (d % 4 === 3) {
      const way = [];
      for (let at = d; from.get(at) !== -1; at = LOST_LINKS[from.get(at)].find((x) => x !== at)) way.push(from.get(at));
      return way.reverse();
    }
    LOST_LINKS.forEach(([a, b], i) => {
      const next = a === d ? b : b === d ? a : -1;
      if (alive[i] && next >= 0 && !from.has(next)) from.set(next, i), queue.push(next);
    });
  }
  return null;
};
SIMS["lost-links"] = {
  title: "Lost links",
  run(S) {
    const { T, scene } = S,
      at = (d) => [((d % 4) - 1.5) * 1.5, (1.5 - Math.floor(d / 4)) * 1.2 + 2.2, 0],
      links = LOST_LINKS.map(([a, b]) => socPipe(T, at(a), at(b), 0.055, 0x9fb4d8, { transparent: true })),
      pulse = socBall(T, 0.2, 0xfff27a, at(0), { emissive: 0xffe030 }),
      mid = (i) => at(LOST_LINKS[i][0]).map((v, k) => (v + at(LOST_LINKS[i][1])[k]) / 2),
      names = [S.label("Lost link", [0, 0, 0], 0.7), S.label("Yellow way", [0, 0, 0], 0.7)],
      pulseName = S.label("Message", [0, 0, 0], 0.7);
    let lost = 6,
      seed = 7,
      way = null,
      stops = [];
    const show = () => {
      const order = lostOrder(seed),
        alive = LOST_LINKS.map((_, i) => order.indexOf(i) >= lost),
        ends = order.findIndex((_, k) => !lostWay(LOST_LINKS.map((__, i) => order.indexOf(i) > k))) + 1; // links lost when the message first fails
      way = lostWay(alive);
      links.forEach((l, i) => {
        const on = way?.includes(i);
        l.material.opacity = alive[i] ? 1 : 0.1;
        l.material.color.set(on ? 0xffd84a : 0x9fb4d8);
        l.material.emissive.set(on ? 0xa87a00 : 0x000000);
        l.scale.x = l.scale.z = on ? 1.7 : 1;
      });
      // the dots the message passes, in order, starting from the left edge
      stops = [];
      (way || []).forEach((i, k) => {
        const [a, b] = LOST_LINKS[i],
          first = k
            ? stops[stops.length - 1]
            : a % 4 === 0 && !(way[1] !== undefined && LOST_LINKS[way[1]].includes(a))
              ? a
              : b;
        if (!k) stops.push(first);
        stops.push(a === first ? b : a);
      });
      pulse.visible = pulseName.visible = names[1].visible = !!way;
      if (way) pulse.position.set(...at(stops[stops.length - 1]));
      pulseName.position.copy(pulse.position).y -= 0.5;
      names[0].visible = lost > 0;
      if (lost) names[0].position.set(...mid(order[0]));
      if (way) names[1].position.set(...mid(way[Math.floor(way.length / 2)]));
      names[1].position.y += 0.45;
      S.say(
        (lost === 0
          ? "All 24 links work. A message crosses from left to right by the yellow way."
          : way
            ? `${lost} of 24 links are lost, yet the message still crosses${way.length > 3 ? ` by a longer way of ${way.length} links` : ""}. Nothing looks wrong from outside.`
            : `${lost} links are lost and no way is left: the message stops. It stopped at link ${ends}, no bigger than the first one lost.`) +
          " A model of spare routes, not a real brain; illness is nobody's fault.",
      );
    };
    scene.add(pulse, ...links);
    for (let d = 0; d < 16; d++) scene.add(socBall(T, 0.17, 0xdfe6f5, at(d)));
    S.label("Message in", [-4.3, 4.0, 0], 0.55);
    S.label("Message out", [4.3, 4.0, 0], 0.55);
    S.label("Dot", [-3.5, 2.8, 0], 0.7);
    S.label("Link", [3.5, 2.2, 0], 0.7);
    S.camera.position.set(0, 2.6, 9.2);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.maxDistance = 20;
    S.slider("Links lost", [0, 24, 6, 1], "", (v) => ((lost = v), show()));
    S.buttons([["Lose them in another order", () => ((seed = seed === 7 ? 23 : seed === 23 ? 91 : 7), show())]]);
    S.frame((dt, t) => {
      if (S.calm || !way) return;
      const f = ((t * 2.2) % (stops.length + 1)) - 0.001,
        k = Math.min(Math.floor(f), stops.length - 2);
      pulse.position.fromArray(at(stops[k])).lerp(new T.Vector3(...at(stops[k + 1])), Math.min(f - k, 1));
      pulseName.position.copy(pulse.position).y -= 0.5;
    });
  },
};

// ---- Seen in the dark (transport-and-communication) --------------------------------------------------------------
const DARK_M = 0.5; // one metre in the picture
SIMS["seen-in-the-dark"] = {
  title: "Seen in the dark",
  run(S) {
    const { T, scene } = S,
      LAMP = 300, // how strong the headlight is
      beam = new T.SpotLight(0xfff4d6, LAMP, 0, 0.22, 0.6, 2),
      strips = new T.MeshBasicMaterial({ color: 0xffffff }),
      walkers = [
        ["Dark clothes", 0x1b1d24],
        ["White clothes", 0xf4f4f0],
        ["Dark + strips", 0x1b1d24],
      ].map(([name, cloth], k) => {
        const who = socPerson(T, cloth, 1.7 * DARK_M);
        who.children[0].material.roughness = 1;
        if (k === 2)
          [0.55, 0.3, 0.06].forEach((h) => {
            const band = lifeMesh(T, new T.CylinderGeometry(0.2, 0.2, 0.05, 20), strips, [0, h, 0]);
            band.scale.x = band.scale.z = h > 0.5 ? 0.86 : h > 0.2 ? 0.98 : 1.1;
            who.add(band);
          });
        who.position.x = (k - 1) * 0.75;
        scene.add(who);
        const pointer = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff }));
        pointer.frustumCulled = false;
        scene.add(pointer);
        return { who, pointer, tag: S.label(name, [0, 0, 0], 0.5) };
      }),
      roadName = S.label("Road", [0, 0, 0], 0.5);
    let far = 20,
      lit = true;
    const show = () => {
      const d = far * DARK_M,
        shine = lit ? Math.min(1, (LAMP / d ** 2) * 3) : 0.02; // the strips send the lamp's light straight back to the driver
      beam.intensity = lit ? LAMP : 0;
      strips.color.setScalar(shine);
      walkers.forEach(({ who, pointer, tag }, k) => {
        const up = 1.1 + d * (0.04 + (k === 1 ? 0.035 : 0));
        who.position.z = -d;
        tag.scale.set(d * 0.3, d * 0.0375, 1);
        tag.position.set((k - 1) * 0.14 * d, up, -d);
        tag.userData.tw = d * 0.3 * 0.47;
        pointer.geometry.setFromPoints([
          new T.Vector3((k - 1) * 0.14 * d, up - d * 0.02, -d),
          new T.Vector3((k - 1) * 0.75, 0.9, -d),
        ]);
      });
      roadName.scale.set(d * 0.12, d * 0.015, 1);
      roadName.userData.tw = d * 0.12 * 0.2;
      roadName.position.set(0.9, 0.05 + d * 0.004, -d * 0.4);
      S.orbit.target.set(0, 0.45 - d * 0.075, -d);
      S.say(
        !lit
          ? "The headlight is off. Even the shiny strips are dark: they make no light of their own, they only send a lamp's light back."
          : `You are the driver, ${far} m from three walkers. ${far < 25 ? "This close, the headlight shows all three." : "Dark clothes fade into the night, white cloth bounces back more light, and shiny strips send light straight back to the lamp: seen from furthest."}`,
      );
    };
    S.sun.intensity = 0;
    S.ambient.intensity = 0.05;
    beam.position.set(0, 0.5, 1.2);
    beam.target.position.set(0, 0.4, -40);
    scene.add(
      beam,
      beam.target,
      socBox(T, [4, 0.1, 60], 0x3a3d47, [0, -0.05, -26]),
      socBox(T, [30, 0.08, 60], 0x2f4a2c, [0, -0.1, -26]),
    );
    for (let z = 0; z > -52; z -= 3) scene.add(socBox(T, [0.1, 0.02, 1.2], 0xe8e8e8, [-1.3, 0.01, z]));
    S.camera.fov = 22;
    S.camera.position.set(0, 0.75, 1.2);
    S.orbit.enableRotate = S.orbit.enableZoom = false;
    S.slider("How far away", [10, 60, 20, 5], " m", (v) => ((far = v), show()));
    S.toggle("Headlight on", true, (on) => ((lit = on), show()));
  },
};

// ---- A memory walk (thinking-and-memory) -------------------------------------------------------------------------
const MEMORY_PLACES = [
  { place: "door", at: [-3.2, 1.5], thing: "mango", picture: "A giant mango is blocking the door." },
  { place: "shoe rack", at: [-3, -1.2], thing: "soap", picture: "A bar of soap is slipping about in the shoes." },
  { place: "sofa", at: [-1, -1.2], thing: "kite", picture: "A kite is stuck to the sofa." },
  { place: "table", at: [1, -1.2], thing: "drum", picture: "A drum is booming on the table." },
  { place: "stove", at: [3, -1.2], thing: "umbrella", picture: "An umbrella is open over the stove." },
  { place: "bed", at: [2.7, 1.5], thing: "ball", picture: "A ball is bouncing on the bed." },
];
SIMS["memory-walk"] = {
  title: "A memory walk",
  run(S) {
    const { T, scene } = S,
      walker = socPerson(T, 0xff8a3d, 1.1),
      // the six things of the list, each a simple shape
      shapes = [
        lifeMesh(T, new T.SphereGeometry(0.4, 20, 14), lifeMat(T, 0xf2b01e), [0, 0, 0], [1.2, 0.95, 0.85]),
        socBox(T, [0.6, 0.25, 0.4], 0xff9ec4, [0, 0, 0]),
        socBox(T, [0.62, 0.62, 0.04], 0xe2574c, [0, 0, 0]),
        socRod(T, [0.3, 0.3, 0.5], 0x9a5a2c, [0, 0, 0]),
        lifeMesh(T, new T.ConeGeometry(0.55, 0.35, 16), lifeMat(T, 0x3f7fe0), [0, 0, 0]),
        socBall(T, 0.3, 0x4fc46a, [0, 0, 0]),
      ],
      furniture = [
        socBox(T, [0.15, 1.9, 0.9], 0x7a4a2a, [-3.95, 0.95, 1.5]),
        socBox(T, [1, 0.6, 0.5], 0xa9773f, [-3, 0.3, -2.1]),
        socBox(T, [1.5, 0.55, 0.7], 0x5b8fd0, [-1, 0.28, -2]),
        socBox(T, [1.2, 0.7, 0.7], 0xc9a26b, [1, 0.35, -2]),
        socBox(T, [1, 0.85, 0.6], 0x8a8f9c, [3, 0.43, -2.05]),
        socBox(T, [0.9, 0.4, 1.7], 0xd96a6a, [3.55, 0.2, 1.5]),
      ],
      tags = MEMORY_PLACES.map(({ thing }, k) => {
        const [x, , z] = furniture[k].position.toArray(),
          top = furniture[k].geometry.parameters.height;
        shapes[k].position.set(x, top + 0.45, z);
        S.label(`${k + 1} ${MEMORY_PLACES[k].place}`, [x, top + (k % 2 ? 2.25 : 1.65), z], 0.7);
        return S.label(thing, [x, top + 1.05, z], 0.7);
      }),
      youName = S.label("You", [0, 0, 0], 0.7);
    let here = 0,
      hidden = false,
      peeked = false;
    const show = () => {
      const { place, at, thing, picture } = MEMORY_PLACES[here];
      walker.position.set(at[0], 0, at[1]);
      youName.position.set(at[0] - 0.7, 1.5, at[1] + 0.5);
      shapes.forEach((s, k) => (s.visible = tags[k].visible = !hidden || (peeked && k === here)));
      S.say(
        !hidden
          ? `Place ${here + 1}, the ${place}. ${picture} ${here === 5 ? "Linking lists to places helps many people, not all alike. Try it at home." : "Make it big and silly in your head, then walk on."}`
          : peeked
            ? `It was the ${thing}. ${picture}`
            : `Place ${here + 1}, the ${place}. What did you leave here? Say it aloud, then tap Peek.`,
      );
    };
    shapes[2].rotation.z = Math.PI / 4;
    scene.add(
      walker,
      ...shapes,
      ...furniture,
      socBox(T, [8.4, 0.1, 5], 0xd9c7a3, [0, -0.05, 0]),
      socBox(T, [8.4, 2.2, 0.1], 0xefe6d2, [0, 1.1, -2.5]),
    );
    MEMORY_PLACES.slice(1).forEach(({ at }, k) =>
      scene.add(
        socPipe(T, [MEMORY_PLACES[k].at[0], 0.03, MEMORY_PLACES[k].at[1]], [at[0], 0.03, at[1]], 0.035, 0xff8a3d),
      ),
    );
    S.label("Your path", [0, 0.1, -0.7], 0.7);
    S.label("Wall", [-1.5, 3.3, -2.5], 0.7);
    socLook(S, [0, 7.4, 10.2], [0, -0.6, 0.3], 22);
    S.slider("Walk to place", [1, 6, 1, 1], "", (v) => ((here = v - 1), (peeked = false), show()));
    S.toggle("Hide the things", false, (on) => ((hidden = on), (peeked = false), show()));
    S.buttons([["Peek", () => ((peeked = true), show())]]);
  },
};

// ---- The passport of a plate (unity-in-diversity) ----------------------------------------------------------------
const PASSPORT_TIMES = ["2,000 years ago", "600 years ago", "500 years ago", "Today"];
const PASSPORT_SAYS = [
  "Pepper, mango and toor dal first grew in or near India. Ships came for Kerala's pepper from Rome, Arabia and China (green). Tamarind came from Africa long before.",
  "No chilli, tomato or potato yet: they grow only in the Americas. Indian food gets its heat from pepper and ginger.",
  "Portuguese ships open a sea road round Africa (orange) and bring chilli, potato, tomato and cashew. Turn the globe to follow it. The line is rough, not one ship's path.",
  "A plate of sambar and rice holds plants from three or four continents, and nobody calls it foreign. India gave too: pepper, sugar and cotton went out to the world.",
];
// places as [latitude, longitude]
const PASSPORT_HOMES = [
  ["Pepper, mango", 14, 78, 0x57c27a],
  ["Tamarind", 8, 22, 0x57c27a],
  ["Chilli, tomato", 19, -99, 0xffa53d],
  ["Potato", -13, -72, 0xffa53d],
  ["Cashew", -6, -40, 0xffa53d],
];
const PASSPORT_SEA_ROAD = [
  [19, -96],
  [27, -60],
  [38.7, -9.1],
  [14, -27],
  [-13, -34],
  [-36, 18],
  [-22, 42],
  [15.4, 73.8],
];
SIMS["plate-passport"] = {
  title: "The passport of a plate",
  run(S) {
    const { T, scene } = S,
      R = 2.4,
      // a line over the globe through the places given, lifted a little off the ground in the middle of each hop
      line = (places, color, lift) => {
        const pts = [];
        places.slice(1).forEach((to, k) => {
          const [p, q] = [onEarth(T, ...places[k], 1), onEarth(T, ...to, 1)];
          for (let i = k ? 1 : 0; i <= 14; i++)
            pts.push(
              p
                .clone()
                .lerp(q, i / 14)
                .normalize()
                .multiplyScalar(R * (1.015 + lift * Math.sin((Math.PI * i) / 14))),
            );
        });
        const m = new T.Mesh(
          new T.TubeGeometry(new T.CatmullRomCurve3(pts), pts.length * 3, 0.03, 6),
          lifeMat(T, color, 1, { emissive: color, emissiveIntensity: 0.5 }),
        );
        scene.add(m);
        return m;
      },
      tags = [],
      // a name on the globe; it shows only while its side of the globe faces the child
      tag = (name, lat, lon) => {
        const sp = S.label(name, onEarth(T, lat, lon, R * 1.12).toArray(), 0.5);
        sp.userData.on = true;
        tags.push(sp);
        return sp;
      },
      seaRoad = line(PASSPORT_SEA_ROAD, 0xff8a3d, 0),
      ship = socBall(T, 0.09, 0xffffff, onEarth(T, 15.4, 73.8, R * 1.03).toArray(), { emissive: 0xffffff }),
      arrived = tag("From Americas", 30, 84),
      roadName = tag("New sea road", -24, 36),
      shipName = tag("Ship", 2, 62);
    tag("Old trade", 32, 40);
    PASSPORT_HOMES.forEach(([name, lat, lon, color], k) => {
      scene.add(socBall(T, 0.07, color, onEarth(T, lat, lon, R * 1.01).toArray(), { emissive: color }));
      tag(name, lat - (k < 2 ? 9 : 0), lon + (k === 0 ? 14 : 0));
    });
    [
      [41.9, 12.5],
      [12.8, 45],
      [23.1, 113.3],
      [8, 22],
    ].forEach((far) => line([[10, 76.3], far], 0x57c27a, 0.12));
    scene.add(
      ship,
      new T.Mesh(new T.SphereGeometry(R, 56, 36), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 })),
    );
    S.camera.position.copy(onEarth(T, 16, 52, 10.4));
    S.orbit.target.set(0, -1.1, 0);
    S.orbit.minDistance = 4.5;
    S.orbit.maxDistance = 16;
    S.sun.position.copy(S.camera.position);
    sunSlider(
      S,
      "Time",
      [0, 3, 0, 1],
      (v) => PASSPORT_TIMES[v],
      (v) => {
        seaRoad.visible = ship.visible = roadName.userData.on = shipName.userData.on = v >= 2;
        arrived.userData.on = v === 3;
        S.say(`${PASSPORT_TIMES[v]}. ${PASSPORT_SAYS[v]}`);
      },
    );
    S.frame(() => {
      S.sun.position.copy(S.camera.position); // the lamp rides with the child, so the side being looked at is lit
      tags.forEach((sp) => (sp.visible = sp.userData.on && sp.position.angleTo(S.camera.position) < 1.25));
    });
  },
};

// ---- A gate, not a wall (sense-of-self) --------------------------------------------------------------------------
const GATE_KINDS = [
  { name: "sugar (food)", color: 0xffd23f, inside: [0, 0.4, 0.5] },
  { name: "potassium", color: 0xb07cff, inside: [0.9, 0.9, 0.5] },
  { name: "waste", color: 0x9a9a9a, inside: [1, 0.2, 0.5] },
]; // inside: the share of each kind found inside the cell with a sealed wall, with gates, and with no edge at all
const GATE_EDGES = ["A sealed wall", "Gates that choose", "No edge at all"];
const GATE_SAYS = [
  "A sealed wall: no sugar comes in and no waste leaves. The cell would soon die. A living cell cannot shut herself off.",
  "Gates let sugar in and waste out, and pumps keep potassium in. Inside stays different from outside, and that keeps the cell alive.",
  "No edge: everything mixes until inside and outside are the same. Then there is no cell.",
];
SIMS["gate-not-wall"] = {
  title: "A gate, not a wall",
  run(S) {
    const { T, scene } = S,
      N = 14, // how many of each kind
      wall = lifeMesh(T, new T.BoxGeometry(0.3, 3, 2.4), lifeMat(T, 0xe9a23b, 0.8), [0, 1.6, 0]),
      gates = [0.8, 1.6, 2.4].map((y, k) => {
        const g = socRod(T, [0.26, 0.26, 0.42], 0x57c27a, [0, y, (k - 1) * 0.7]);
        g.rotation.z = Math.PI / 2;
        return g;
      }),
      rand = (n) => (((Math.sin(n * 127.1 + 311.7) * 43758.5453) % 1) + 1) % 1,
      // where a particle rests: on the inside (right) or outside (left) of the edge
      home = (k, i, inside) => {
        const n = k * 100 + i * 7 + (inside ? 3 : 0);
        return new T.Vector3(
          (inside ? 1 : -1) * (0.55 + rand(n) * 2.6),
          0.35 + rand(n + 1) * 2.5,
          (rand(n + 2) - 0.5) * 2,
        );
      },
      dots = GATE_KINDS.flatMap(({ color }, k) =>
        Array.from({ length: N }, (_, i) => {
          const dot = socBall(T, 0.11, color, [0, 0, 0], { emissive: color, emissiveIntensity: 0.35 });
          scene.add(dot);
          return { dot, k, i, to: new T.Vector3() };
        }),
      );
    const wallName = S.label("Cell edge", [0, 3.35, 0], 0.6),
      gateName = S.label("Gate", [0.9, 0.8, 1.1], 0.6);
    let edge = 1,
      placed = false;
    const show = () => {
      dots.forEach((d) => d.to.copy(home(d.k, d.i, (d.i + 0.5) / N < GATE_KINDS[d.k].inside[edge])));
      if (S.calm || !placed) dots.forEach((d) => d.dot.position.copy(d.to));
      placed = true;
      wall.visible = wallName.visible = edge < 2;
      gates.forEach((g) => (g.visible = gateName.visible = edge === 1));
      S.say(`${GATE_SAYS[edge]}${edge === 1 ? " Not to scale: real membranes are far thinner." : ""}`);
    };
    scene.add(wall, ...gates, socBox(T, [7, 0.1, 2.6], 0x33405f, [0, 0.05, 0]));
    S.label("Outside", [-2, 0.1, 1.5], 0.6);
    S.label("Inside the cell", [2.4, 0.1, 1.5], 0.6);
    GATE_KINDS.forEach(({ name, color }, k) => {
      scene.add(socBall(T, 0.15, color, [(k - 1) * 3.1 - 0.9, 4.1, 0.5], { emissive: color, emissiveIntensity: 0.35 }));
      S.label(name, [(k - 1) * 3.1 + 0.5, 4.1, 0.5], 0.5);
    });
    S.label("Floor", [-0.3, 0.1, 1.6], 0.6);
    S.camera.position.set(0, 2.6, 11);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.maxDistance = 20;
    sunSlider(
      S,
      "The cell's edge",
      [0, 2, 1, 1],
      (v) => GATE_EDGES[v],
      (v) => ((edge = v), show()),
    );
    S.frame((dt, t) => {
      if (S.calm) return;
      dots.forEach((d, n) => {
        d.dot.position.lerp(d.to, Math.min(1, dt * 2.5));
        d.dot.position.y += Math.sin(t * 3 + n) * 0.002;
      });
    });
  },
};
