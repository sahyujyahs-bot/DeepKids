/* 3D scenes about the human body (list: app/content/3d_sims/batch01.md). Engine and the way a scene is written:
   12-sim-engine.js. The turn-and-tap viewer and the small drawing helpers (lifeMat, lifeMesh) are in 12-sims-life.js.
   Every body here is drawn facing the child, so the body's left side is on the right of the picture. */

// small dots that a scene places itself every frame (blood, air, digested food): put(i, point), then show(how many)
function bodyDots(S, n, color, size) {
  const { T } = S,
    pos = new Float32Array(n * 3),
    geo = new T.BufferGeometry(),
    dot = document.createElement("canvas"),
    g = dot.getContext("2d");
  dot.width = dot.height = 32;
  g.fillStyle = "#fff";
  g.beginPath();
  g.arc(16, 16, 14, 0, 7);
  g.fill();
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  const mat = new T.PointsMaterial({
      color,
      size,
      map: new T.CanvasTexture(dot),
      transparent: true,
      alphaTest: 0.3,
      depthTest: false,
    }),
    pts = new T.Points(geo, mat);
  pts.renderOrder = 5;
  pts.frustumCulled = false;
  S.scene.add(pts);
  return {
    mat,
    pts,
    put(i, p) {
      pos[i * 3] = p.x;
      pos[i * 3 + 1] = p.y;
      pos[i * 3 + 2] = p.z;
    },
    show(k) {
      geo.setDrawRange(0, k);
      geo.attributes.position.needsUpdate = true;
    },
  };
}
// a smooth tube through points [[x, y, z], …]; its curve is kept in userData.curve
function bodyTube(T, pts, r, mat) {
  const curve = new T.CatmullRomCurve3(pts.map((p) => new T.Vector3(...p))),
    m = new T.Mesh(new T.TubeGeometry(curve, Math.max(24, pts.length * 10), r, 10), mat);
  m.userData.curve = curve;
  return m;
}
// a point on a line of points, u from 0 to 1, with the corners at the fractions in `stops` (or evenly spaced)
function bodyAlong(out, pts, u, stops) {
  const n = pts.length - 1;
  let k = 0,
    f = 0;
  if (stops) {
    while (k < n - 1 && u > stops[k + 1]) k++;
    f = (u - stops[k]) / (stops[k + 1] - stops[k]);
  } else {
    k = Math.min(Math.floor(u * n), n - 1);
    f = u * n - k;
  }
  return out.lerpVectors(pts[k], pts[k + 1], Math.max(0, Math.min(1, f)));
}
// the same "random" numbers every time, so "Start again" gives the same picture
const bodyRandom = (seed) => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
// holding a thing with a finger: grab(e) says whether the finger is on it, move(dx, dy) gets how far the finger has gone
// (in pixels) since it went down. The view stays still meanwhile.
function bodyHold(S, grab, move) {
  const cv = S.gl.domElement;
  let from = null;
  const drop = () => {
    from = null;
    S.orbit.enabled = true;
  };
  // heard before the engine's own listener (capture), so that the view does not turn while the thing is held
  cv.addEventListener(
    "pointerdown",
    (e) => {
      if (!grab(e)) return;
      from = [e.clientX, e.clientY];
      S.orbit.enabled = false;
      cv.setPointerCapture(e.pointerId);
    },
    true,
  );
  cv.addEventListener("pointermove", (e) => from && move(e.clientX - from[0], e.clientY - from[1]));
  cv.addEventListener("pointerup", drop);
  cv.addEventListener("pointercancel", drop);
}

SIMS["heart-pump"] = {
  title: "The heart: a pump with four rooms",
  run(S) {
    const { T, scene, camera } = S,
      V = (p) => new T.Vector3(...p),
      rnd = bodyRandom(11),
      REAL = [0x8e1b2e, 0xff4a36], // low in oxygen (darker red), full of oxygen (bright red)
      BOOK = [0x3f6fe0, 0xe8362e], // the blue and red of book pictures
      DOTS_REAL = [0xc02a45, 0xff8a70],
      DOTS_BOOK = [0x7fa6ff, 0xff8a70],
      bloodMats = [[], []],
      blood = (k, opacity = 1) => {
        const m = lifeMat(T, REAL[k], opacity, { side: T.DoubleSide });
        bloodMats[k].push(m);
        return m;
      },
      add = (...l) => (scene.add(...l), l);
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.6;

    // FOUR ROOMS (chambers): a muscle bowl with blood up to the brim, and a front half that the "cut" takes away
    const room = (c, r, wall, k) => {
      const g = new T.Group(),
        muscle = lifeMat(T, 0xd9687c, 1, { side: T.DoubleSide }),
        half = (from) => lifeMesh(T, new T.SphereGeometry(1, 32, 20, from, Math.PI), muscle, [0, 0, 0], r),
        front = half(0);
      g.add(
        half(Math.PI),
        front,
        lifeMesh(T, new T.RingGeometry(1 - wall, 1, 40), muscle, [0, 0, 0], [r[0], r[1], 1]),
        lifeMesh(T, new T.CircleGeometry(1 - wall, 40), blood(k), [0, 0, -0.01], [r[0], r[1], 1]),
      );
      g.position.set(...c);
      scene.add(g);
      return { g, front };
    };
    const ra = room([-0.95, 0.75, 0], [0.62, 0.6, 0.55], 0.14, 0),
      rv = room([-0.62, -0.75, 0], [0.68, 0.95, 0.6], 0.16, 0),
      la = room([0.9, 0.78, -0.1], [0.58, 0.5, 0.5], 0.14, 1),
      lv = room([0.75, -0.85, 0], [0.68, 1.1, 0.62], 0.36, 1),
      rooms = [ra, rv, la, lv];

    // VALVES: two flaps each, hinged at the sides; a patch of blood behind shows the doorway
    const TRI = [-0.85, 0.15],
      PUL = [-0.2, 0.0],
      MIT = [0.85, 0.265],
      AOR = [0.35, 0.04],
      valveMat = lifeMat(T, 0xfff0c8),
      valve = ([x, y], up, k) => {
        const flaps = [-1, 1].map((side) => {
          const hinge = new T.Group();
          hinge.position.set(x + side * 0.22, y, 0.1);
          hinge.add(lifeMesh(T, new T.BoxGeometry(0.22, 0.07, 0.3), valveMat, [-side * 0.11, 0, 0]));
          hinge.userData.open = side * (up ? -1 : 1) * 1.15;
          return hinge;
        });
        return { flaps, door: lifeMesh(T, new T.BoxGeometry(0.44, 0.4, 0.02), blood(k), [x, y, 0.02]) };
      },
      inValves = [valve(TRI, false, 0), valve(MIT, false, 1)], // between a top room and a bottom room
      outValves = [valve(PUL, true, 0), valve(AOR, true, 1)], // at the way out of a bottom room
      valveObjs = add(...[...inValves, ...outValves].flatMap((v) => [...v.flaps, v.door])),
      septum = add(lifeMesh(T, new T.BoxGeometry(0.15, 2.0, 0.4), lifeMat(T, 0xb04a66), [0.065, -0.95, -0.12]));

    // TUBES (blood vessels) and the ends of the journey
    const BODY = [0.2, -2.7, -0.45],
      HEAD_IN = [0.15, 2.8, -0.15],
      ivc = [BODY, [-0.9, -2.6, -0.45], [-1.5, -1.8, -0.55], [-1.5, -0.6, -0.45], [-1.15, 0.3, -0.2]],
      svc = [
        [-1.15, 2.75, -0.1],
        [-1.1, 2.0, -0.1],
        [-1.0, 1.3, -0.05],
      ],
      trunk = [
        [...PUL, 0.1],
        [0.0, 0.8, 0.45],
        [0.25, 1.45, 0.4],
      ],
      toLung = {
        L: [
          [1.1, 1.75, 0.3],
          [1.9, 1.55, 0.1],
          [2.3, 1.3, 0],
        ],
        R: [
          [0.0, 1.5, -0.45],
          [-1.3, 1.75, -0.45],
          [-1.95, 1.55, -0.1],
          [-2.3, 1.3, 0],
        ],
      },
      fromLung = {
        L: [
          [2.3, 1.0, -0.1],
          [1.8, 0.9, -0.35],
          [1.4, 0.82, -0.3],
        ],
        R: [
          [-2.3, 1.0, -0.1],
          [-1.5, 1.0, -0.8],
          [0, 0.95, -0.8],
          [0.5, 0.85, -0.45],
        ],
      },
      rise = [
        [...AOR, 0.05],
        [0.05, 0.9, -0.05],
        [-0.2, 1.7, 0.1],
        [0.1, 2.4, -0.15],
      ],
      down = [[0.75, 2.3, -0.5], [1.0, 1.0, -0.9], [0.8, -1.5, -0.9], [0.55, -2.35, -0.6], BODY],
      vein = () => blood(0, 0.5),
      artery = () => blood(1, 0.5),
      veinMat = vein(),
      lungArteryMat = vein(),
      lungVeinMat = artery(),
      aortaMat = artery(),
      bigVeins = add(bodyTube(T, ivc, 0.18, veinMat), bodyTube(T, svc, 0.18, veinMat)),
      lungArteries = add(
        bodyTube(T, trunk, 0.2, lungArteryMat),
        bodyTube(T, [trunk[2], ...toLung.L], 0.16, lungArteryMat),
        bodyTube(T, [trunk[2], ...toLung.R], 0.16, lungArteryMat),
      ),
      lungVeins = add(bodyTube(T, fromLung.L, 0.15, lungVeinMat), bodyTube(T, fromLung.R, 0.15, lungVeinMat)),
      aorta = add(bodyTube(T, [...rise, ...down], 0.21, aortaMat), bodyTube(T, [rise[3], HEAD_IN], 0.14, aortaMat)),
      soft = (pos, size, color) => {
        const m = lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, color, 0.55), pos, size);
        scene.add(m);
      };
    soft([-2.45, 1.15, 0], [0.55, 0.95, 0.5], 0xf4a6b5);
    soft([2.45, 1.15, 0], [0.55, 0.95, 0.5], 0xf4a6b5);
    soft(BODY, [1.5, 0.35, 0.5], 0xe3b48f);
    S.label("Right lung", [-2.45, 2.35, 0], 0.55);
    S.label("Left lung", [2.45, 2.35, 0], 0.55);
    S.label("Body", [0.2, -3.25, 0], 0.55);
    S.label("Head, arms", [-0.5, 3.1, 0], 0.55);
    const sound = S.label("", [2.2, -2.0, 0.5], 0.9);

    // THE BLOOD'S JOURNEY: each dot follows one route and waits at a valve that is shut
    const route = (list, inAt, outAt) => {
        const c = new T.CatmullRomCurve3(list.map(V)),
          pts = c.getSpacedPoints(240),
          near = (q) => {
            const v = V(q);
            let best = 0;
            pts.forEach((p, i) => {
              if (p.distanceTo(v) < pts[best].distanceTo(v)) best = i;
            });
            return best / 240;
          };
        return { pts, len: c.getLength(), gIn: near(inAt), gOut: near(outAt) };
      },
      rightSide = [
        [-0.95, 0.7, 0],
        [...TRI, 0.03],
        [-0.72, -1.0, 0.05],
        [-0.38, -0.6, 0.08],
      ],
      leftSide = [
        [0.9, 0.75, -0.1],
        [...MIT, 0.03],
        [0.85, -1.2, 0.03],
        [0.52, -0.6, 0.05],
      ],
      lowRoutes = [ivc, svc].flatMap((v) =>
        ["L", "R"].map((s) => route([...v, ...rightSide, ...trunk, ...toLung[s]], [...TRI, 0.03], [...PUL, 0.1])),
      ),
      highRoutes = ["L", "R"].flatMap((s) =>
        [[HEAD_IN], down].map((end) =>
          route([...fromLung[s], ...leftSide, ...rise, ...end], [...MIT, 0.03], [...AOR, 0.05]),
        ),
      ),
      N = 64,
      flock = (routes, color, pick) => ({
        dots: bodyDots(S, N, color, 0.26),
        list: Array.from({ length: N }, (_, i) => ({
          r: routes[pick(i % 8)],
          s: rnd(),
          q: rnd() * 0.035,
          j: V([rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]).multiplyScalar(0.16),
        })),
      }),
      // one dot in four goes by the head and arms; the rest by the tummy and legs. Half use each lung.
      flocks = [
        flock(lowRoutes, DOTS_REAL[0], (k) => (k < 2 ? 2 + k : k % 2)),
        flock(highRoutes, DOTS_REAL[1], (k) => (k < 2 ? k * 2 : 1 + (k % 2) * 2)),
      ],
      spot = new T.Vector3();

    let bpm = 90,
      phase = 0.7,
      auto = !S.calm,
      pending = 0,
      cut = false,
      book = false,
      viewer;
    const bump = (p, a, b, c) => {
        const k = p < a || p > c ? 0 : p < b ? (p - a) / (b - a) : (c - p) / (c - b);
        return k * k * (3 - 2 * k);
      },
      pose = (dt) => {
        const inOpen = phase < 0.14 || phase > 0.5,
          outOpen = phase > 0.17 && phase < 0.45,
          top = 1 - 0.13 * bump(phase, 0, 0.09, 0.2),
          bottom = 1 - 0.15 * bump(phase, 0.14, 0.34, 0.62),
          ease = Math.min(1, dt * 25);
        ra.g.scale.setScalar(top);
        la.g.scale.setScalar(top);
        rv.g.scale.setScalar(bottom);
        lv.g.scale.setScalar(bottom);
        for (const [l, open] of [
          [inValves, inOpen],
          [outValves, outOpen],
        ])
          for (const v of l)
            for (const h of v.flaps) h.rotation.z += ((open ? h.userData.open : 0) - h.rotation.z) * ease;
        return [inOpen, outOpen];
      },
      flow = (dPhase, inOpen, outOpen) => {
        const push = phase > 0.16 && phase < 0.45; // the bottom rooms are squeezing
        for (const { dots, list } of flocks) {
          list.forEach((d, i) => {
            const { gIn, gOut, len, pts } = d.r,
              rate = d.s < gIn ? 1 : d.s < gOut ? (push ? 5 : 2.2) : push ? 2.6 : 0.4;
            let s = d.s + (rate * dPhase * 0.55) / len;
            if (!inOpen && d.s < gIn && s > gIn - d.q) s = Math.max(d.s, gIn - d.q);
            if (!outOpen && d.s < gOut && s > gOut - d.q) s = Math.max(d.s, gOut - d.q);
            d.s = s % 1;
            const at = d.s * 240,
              k = Math.min(Math.floor(at), 239);
            dots.put(i, spot.lerpVectors(pts[k], pts[k + 1], at - k).add(d.j));
          });
          dots.show(N);
        }
      },
      like = () =>
        bpm <= 110
          ? "like when you sit quietly"
          : bpm <= 145
            ? "like when you walk fast or play gently"
            : "like when you run hard",
      idle = () =>
        `${auto ? `Beating ${bpm} times a minute, ${like()}.` : "Tap One beat: the two top rooms squeeze first, then the two bottom rooms."} ` +
        "Darker red blood, low in oxygen, comes from the body to the heart's right side and is pumped to the lungs. " +
        "It comes back bright red, full of oxygen, to the left side, which pumps it to the whole body. " +
        (cut ? "Cut open, you can see the valves: flap doors that open one way and snap shut, lub-dub. " : "") +
        "You are facing this heart, so its right side is on your left. " +
        (book
          ? "Books often paint blood that is low in oxygen blue, to tell the two apart. Real blood is never blue. "
          : "Blood is always red, never blue. ") +
        "The lungs and the body are drawn tiny and close; a real trip round takes about a minute.",
      paint = () => {
        [0, 1].forEach((k) => {
          for (const m of bloodMats[k]) m.color.set((book ? BOOK : REAL)[k]);
          flocks[k].dots.mat.color.set((book ? DOTS_BOOK : DOTS_REAL)[k]);
        });
        viewer?.refresh();
      },
      INSIDE = ["valves", "wall"],
      parts = [
        {
          id: "ra",
          name: "Right atrium",
          job: "The top room on the heart's right side. Blood that is low in oxygen comes back here from the body through two big veins.",
          objs: [ra.g],
          at: [-2.0, 0.45, 0.5],
        },
        {
          id: "rv",
          name: "Right ventricle",
          job: "The bottom room on the right. It pumps blood only the short way to the lungs, so its wall is thinner than the wall on the left.",
          objs: [rv.g],
          at: [-1.8, -1.0, 0.6],
        },
        {
          id: "la",
          name: "Left atrium",
          job: "The top room on the left. Bright red blood, full of oxygen, comes back here from the lungs.",
          objs: [la.g],
          at: [1.95, 0.3, 0.5],
        },
        {
          id: "lv",
          name: "Left ventricle",
          job: "The bottom room on the left. Its wall is the thickest of all, because it pushes blood all round the body, as far as your toes.",
          objs: [lv.g],
          at: [1.9, -1.0, 0.6],
        },
        {
          id: "valves",
          name: "Valves",
          job: "Four flap doors. Each opens one way only and snaps shut, so blood cannot flow back. The snaps make the lub-dub sound. Real valves are thinner, with two or three flaps each.",
          objs: valveObjs,
          at: [0.07, -0.4, 0.6],
        },
        {
          id: "wall",
          name: "Middle wall",
          job: "A wall of muscle between the right side and the left. A healthy heart has no holes in it, so the two kinds of blood do not mix. Ibn al-Nafis, a doctor in Cairo, wrote this nearly 800 years ago.",
          objs: septum,
          at: [0.07, -2.15, 0.5],
        },
        {
          id: "veins",
          name: "Big veins",
          job: "Two big veins bring blood that is low in oxygen back to the heart: one from the head and arms, one from the tummy and legs.",
          objs: bigVeins,
          at: [-2.1, -1.9, -0.4],
        },
        {
          id: "lungart",
          name: "Lung arteries",
          job: "Carry blood from the right ventricle to both lungs. A tube that carries blood away from the heart is called an artery, even when the blood is low in oxygen, as it is here.",
          objs: lungArteries,
          at: [-0.85, 1.95, 0],
        },
        {
          id: "lungvein",
          name: "Lung veins",
          job: "Bring bright red blood back from the lungs to the left atrium. You have four of them; two are drawn.",
          objs: lungVeins,
          at: [-1.85, 1.0, -0.5],
        },
        {
          id: "aorta",
          name: "Aorta",
          job: "The biggest artery. It rises from the left ventricle, arches over the heart and carries bright red blood out to every part of the body.",
          objs: aorta,
          at: [1.1, 2.65, -0.4],
        },
      ];

    camera.position.set(0.9, 0.4, 8.6);
    S.orbit.target.set(0, -0.15, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 18;

    const rate = S.slider("Heartbeats in a minute", [60, 190, 90, 5], "", (v) => {
      bpm = v;
      viewer?.refresh();
    });
    S.buttons([
      ["Rest", () => rate.set(90)],
      ["Walk", () => rate.set(125)],
      ["Run", () => rate.set(180)],
      ["One beat", () => !auto && pending <= 0 && (pending = 1)],
    ]);
    S.toggle("Beat by itself", auto, (on) => {
      auto = on;
      viewer?.refresh();
    });
    S.toggle("Cut the heart open", cut, (on) => {
      cut = on;
      for (const r of rooms) r.front.visible = !cut;
      viewer?.only(parts.map((p) => p.id).filter((id) => cut || !INSIDE.includes(id)));
    });
    S.toggle("Book colours: blue and red", book, (on) => {
      book = on;
      paint();
    });
    viewer = labelledViewer(S, parts, idle);
    viewer.only(parts.map((p) => p.id).filter((id) => !INSIDE.includes(id)));
    flow(0, ...pose(1));

    S.frame((dt) => {
      const beat = (dt * bpm) / 60, // a beat tapped by hand also takes as long as the slider says
        dPhase = auto ? beat : Math.min(pending, beat),
        was = phase,
        crossed = (x) => (was < x && was + dPhase >= x) || was + dPhase >= x + 1;
      if (!auto) pending -= dPhase;
      phase = (phase + dPhase) % 1;
      if (crossed(0.14)) sound.userData.set("lub");
      if (crossed(0.46)) sound.userData.set("dub");
      if (crossed(0.8)) sound.userData.set("");
      flow(dPhase, ...pose(dt));
    });
  },
};

SIMS["chest-bellows"] = {
  title: "How the chest fills the lungs",
  run(S) {
    const { T, scene, camera } = S,
      rnd = bodyRandom(5),
      bone = lifeMat(T, 0xf3ecd8),
      add = (...l) => (scene.add(...l), l),
      clamp = (v, a, b) => Math.max(a, Math.min(b, v));
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.6;

    // RIBS: 12 pairs, hinged to the backbone at the back. Each pair is one curved bar here. The top seven reach the
    // breastbone; the next three stop short of the front; the last two are short ("floating").
    const RIB_W = [0.85, 1.15, 1.35, 1.47, 1.55, 1.6, 1.64, 1.66, 1.66, 1.63, 1.55, 1.45],
      RIB_REACH = [0.93, 0.93, 0.93, 0.93, 0.93, 0.93, 0.93, 0.82, 0.72, 0.62, 0.36, 0.26],
      ribDepth = (a) => 0.45 + 0.35 * a,
      ribs = RIB_W.map((a, i) => {
        const b = ribDepth(a),
          pts = [],
          g = new T.Group();
        for (let k = -12; k <= 12; k++) {
          const f = (k / 12) * RIB_REACH[i] * Math.PI;
          pts.push([a * Math.sin(f), 0, b * (1 - Math.cos(f))]);
        }
        g.add(bodyTube(T, pts, 0.05, bone));
        g.position.set(0, 1.95 - i * 0.28, -1);
        return g;
      }),
      breastbone = lifeMesh(T, new T.BoxGeometry(0.36, 1, 0.1), lifeMat(T, 0xf3ecd8), [0, 0, 0]),
      spineMat = lifeMat(T, 0xe2d8bd),
      backbone = Array.from({ length: 17 }, (_, i) =>
        lifeMesh(T, new T.CylinderGeometry(0.14, 0.14, 0.19, 12), spineMat, [0, 2.4 - i * 0.25, -1.1]),
      );
    add(...ribs, breastbone, ...backbone);

    // LUNGS (narrower at the top), the heart between them, the windpipe, and the diaphragm under them all
    const lungGeo = new T.SphereGeometry(1, 28, 20),
      lp = lungGeo.attributes.position;
    for (let i = 0; i < lp.count; i++) {
      const y = lp.getY(i),
        k = y > 0 ? 1 - 0.6 * y * y : 1;
      lp.setXYZ(i, lp.getX(i) * k, y, lp.getZ(i) * k);
    }
    lungGeo.computeVertexNormals();
    const lungMat = lifeMat(T, 0xf59ab0, 0.9),
      LUNG_TOP = 1.75,
      lungs = [
        [-0.74, 0.62],
        [0.72, 0.54],
      ].map(([x, w]) => {
        const m = new T.Mesh(lungGeo, lungMat);
        m.userData.w = w;
        m.position.set(x, 0, -0.1);
        return m;
      }),
      heart = lifeMesh(T, new T.SphereGeometry(0.4, 20, 14), lifeMat(T, 0xc83a4c), [0.26, 0, 0.3], [1, 1.1, 0.9]),
      pipeMat = lifeMat(T, 0xbfd9ee),
      windpipe = [
        lifeMesh(T, new T.CylinderGeometry(0.14, 0.14, 1.3, 16), pipeMat, [0, 2.4, -0.25]),
        ...[0, 1, 2, 3, 4].map((k) => {
          const ring = lifeMesh(T, new T.TorusGeometry(0.15, 0.03, 8, 20), pipeMat, [0, 1.95 + k * 0.24, -0.25]);
          ring.rotation.x = Math.PI / 2;
          return ring;
        }),
        ...[-1, 1].map((s) =>
          bodyTube(
            T,
            [
              [0, 1.8, -0.25],
              [s * 0.3, 1.52, -0.2],
              [s * 0.62, 1.3, -0.15],
            ],
            0.1,
            pipeMat,
          ),
        ),
      ],
      bowl = new T.LatheGeometry(
        Array.from({ length: 13 }, (_, i) => new T.Vector2(i / 12, 1 - (i / 12) ** 2)),
        40,
      ),
      RIM = -1.15,
      diaphragm = lifeMesh(T, bowl, lifeMat(T, 0xb9484f, 0.92, { side: T.DoubleSide }), [0, RIM, -0.05]);
    add(...lungs, heart, ...windpipe, diaphragm);

    // THE BOTTLE CHEST: a bottle (the chest), a balloon (a lung) and a stretched sheet (the diaphragm)
    const BX = 4.3,
      glass = lifeMat(T, 0xbfe3ff, 0.22, { side: T.DoubleSide }),
      open = (top, bottom, h, y) => lifeMesh(T, new T.CylinderGeometry(top, bottom, h, 32, 1, true), glass, [BX, y, 0]),
      balloonMat = lifeMat(T, 0xff8a3d),
      balloon = lifeMesh(T, new T.SphereGeometry(1, 24, 16), balloonMat, [BX, 0, 0]),
      sheet = lifeMesh(T, bowl, lifeMat(T, 0x58c777, 0.92, { side: T.DoubleSide }), [BX, -1, 0]),
      knob = lifeMesh(T, new T.SphereGeometry(0.1, 12, 8), lifeMat(T, 0x2f8f4d), [BX, -1, 0]),
      holeDot = lifeMesh(T, new T.CircleGeometry(0.11, 20), new T.MeshBasicMaterial({ color: 0x05070f }), [
        BX,
        -0.2,
        1.01,
      ]),
      bottle = new T.Group();
    bottle.add(
      open(1, 1, 2.4, 0.2),
      open(0.3, 1, 0.6, 1.7),
      open(0.3, 0.3, 0.5, 2.25),
      lifeMesh(T, new T.CylinderGeometry(0.1, 0.1, 0.5, 12), balloonMat, [BX, 2.25, 0]),
      balloon,
      sheet,
      knob,
      holeDot,
    );
    scene.add(bottle);
    const bottleTags = [
        S.label("Bottle: chest", [BX, 3.0, 0], 0.6),
        S.label("Balloon: lung", [BX + 1.2, 2.3, 0], 0.6),
        S.label("Sheet: diaphragm", [BX, -2.3, 0], 0.6),
      ],
      holeTag = S.label("Hole", [BX, 0.2, 1.05], 0.6),
      airTag = S.label("Air", [0, 3.55, -0.25], 0.65);

    // AIR: dots that go down the windpipe when the chest grows, and back up when it shrinks
    const N = 28,
      NB = 12,
      air = bodyDots(S, N + NB, 0xbfe9ff, 0.22),
      STOPS = [0, 0.45, 0.6, 1],
      airPaths = Array.from({ length: N }, (_, i) => {
        const s = i % 2 ? 1 : -1;
        return {
          ph: rnd(),
          pts: [
            [0, 3.6, -0.25],
            [0, 1.8, -0.25],
            [s * 0.62, 1.3, -0.15],
            [s * (0.55 + rnd() * 0.4), 1.15, -0.3 + rnd() * 0.4],
          ].map((p) => new T.Vector3(...p)),
          deep: rnd(),
        };
      }),
      bottleAir = Array.from({ length: NB }, () => ({ ph: rnd(), j: [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5] })),
      spot = new T.Vector3(),
      tmp = [new T.Vector3(), new T.Vector3(), new T.Vector3()];

    let pull = 0, // how far down the diaphragm is: 0 relaxed (a dome), 1 as flat as it goes
      goal = 0,
      depth = 0.5,
      auto = !S.calm,
      clock = 0,
      dir = -1,
      airFlow = 0,
      showBottle = false,
      hole = false,
      said = "",
      viewer,
      autoBtn;
    const pose = () => {
        const H = 1.6 - 0.7 * pull,
          wide = 1 + 0.06 * pull,
          tilt = 0.42 - 0.13 * pull,
          front = (i) => {
            const b = ribDepth(RIB_W[i]) * 2;
            return new T.Vector3(0, 1.95 - i * 0.28 - b * Math.sin(tilt), -1 + b * Math.cos(tilt));
          },
          a = front(0),
          z = front(6);
        ribs.forEach((g) => {
          g.rotation.x = tilt;
          g.scale.x = wide;
        });
        breastbone.position.copy(a).add(z).multiplyScalar(0.5);
        breastbone.scale.y = a.distanceTo(z) + 0.3;
        breastbone.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), a.sub(z).normalize());
        diaphragm.scale.set(1.6 * wide, H, 0.95 * wide);
        for (const m of lungs) {
          const base = RIM + H * (1 - (m.position.x / 1.6) ** 2) + 0.05,
            h = LUNG_TOP - base;
          m.position.y = LUNG_TOP - h / 2;
          m.scale.set(m.userData.w * wide, h / 2, 0.66 * wide);
        }
        heart.position.y = RIM + H * 0.97 + 0.38;
        // in the bottle only the sheet moves; with a hole open, air comes in by the hole and the balloon stays flat
        const r = 0.28 + (hole ? 0 : 0.5 * pull),
          sag = 0.04 + 0.8 * pull;
        balloon.scale.set(r, r * 1.2, r);
        balloon.position.y = 2.05 - r * 1.2;
        sheet.scale.set(1, -sag, 1);
        knob.position.y = -1 - sag;
        // the air
        airPaths.forEach((p, i) => {
          p.pts[3].y = 1.15 - p.deep * (0.95 + 0.5 * pull);
          air.put(i, bodyAlong(spot, p.pts, (((p.ph + airFlow) % 1) + 1) % 1, STOPS));
        });
        bottleAir.forEach((p, i) => {
          const u = (((p.ph + airFlow) % 1) + 1) % 1;
          if (hole) {
            tmp[0].set(BX + p.j[0] * 0.3, -0.2 + p.j[1] * 0.3, 2.4);
            tmp[1].set(BX, -0.2, 1.0);
            tmp[2].set(BX + p.j[0] * 1.2, -0.2 + p.j[1], p.j[2]);
          } else {
            tmp[0].set(BX, 3.4, 0);
            tmp[1].set(BX, 2.1, 0);
            tmp[2].set(BX + p.j[0] * r, balloon.position.y + p.j[1] * r, p.j[2] * r);
          }
          air.put(N + i, bodyAlong(spot, tmp, u));
        });
        air.show(showBottle ? N + NB : N);
        airTag.userData.set(dir > 0 ? "Air in ↓" : "Air out ↑");
      },
      idle = () =>
        (dir > 0
          ? "Breathing in. The diaphragm tightens, flattens and moves down, and small muscles lift the ribs up and out. The chest is bigger now, so the air inside has more room and presses less. The air outside presses harder, and it is pushed in. Lungs have no muscle to open themselves: you do not suck air in, you make room. "
          : "Breathing out. The muscles relax. The diaphragm rises back into a dome and the ribs drop. The chest is smaller, so the air inside is squeezed and pushed out. ") +
        (!showBottle
          ? ""
          : hole
            ? "With a hole in the bottle, air comes in through the hole instead, so the balloon stays flat however hard you pull. "
            : "In the bottle, pull the sheet down and the balloon fills, though nobody blows into it. The bottle has no ribs that move. ") +
        "Drag the diaphragm to try. Drawn simply: real lungs fill the chest right up to the ribs.",
      tell = () => {
        const key = `${dir}${showBottle}${hole}`;
        if (key === said) return;
        said = key;
        viewer?.refresh();
      },
      byHand = () => auto && autoBtn.click(),
      view = () => {
        bottle.visible = showBottle;
        holeDot.visible = hole;
        for (const t of bottleTags) t.visible = showBottle;
        holeTag.visible = showBottle && hole;
        camera.position.set(showBottle ? 2.9 : 1.3, 1.3, showBottle ? 10.2 : 7.6);
        S.orbit.target.set(showBottle ? 2.1 : 0, 0.85, 0);
        pose();
        tell();
      },
      parts = [
        {
          id: "ribs",
          name: "Ribs",
          job: "Curved bones that make a cage round the lungs and the heart. You have 12 pairs. Small muscles between them lift them up and out when you breathe in, the way the handle of a bucket lifts.",
          objs: ribs,
          at: [-2.1, 0.9, 0.4],
        },
        {
          id: "diaphragm",
          name: "Diaphragm",
          job: "A sheet of muscle under the lungs, shaped like an upturned bowl. When it tightens, it flattens and moves down, and your tummy is pushed out a little.",
          objs: [diaphragm],
          at: [-1.9, -1.45, 0.6],
        },
        {
          id: "lungs",
          name: "Lungs",
          job: "Two soft, stretchy bags, like sponges. They have no muscle that can make them bigger: they are filled when the chest grows. The left lung is a little smaller, because the heart sits on that side.",
          objs: lungs,
          at: [2.0, 1.5, 0.4],
        },
        {
          id: "windpipe",
          name: "Windpipe",
          job: "The tube that carries air down from the nose and mouth. Rings of firm, bendy cartilage hold it open. It splits into two tubes, one for each lung.",
          objs: windpipe,
          at: [1.25, 2.9, -0.25],
        },
        {
          id: "breastbone",
          name: "Breastbone",
          job: "The flat bone at the front of the chest. Most ribs are joined to it by bendy cartilage (not drawn), so the cage can move.",
          objs: [breastbone],
          at: [0, 0.15, 1.3],
        },
        {
          id: "backbone",
          name: "Backbone",
          job: "Every rib is hinged to the backbone at the back, so the ribs can swing up and down.",
          objs: backbone,
          at: [-1.3, 2.45, -1.1],
        },
        {
          id: "heart",
          name: "Heart",
          job: "Sits between the lungs, tipped a little to the left. You are facing this chest, so its left is on your right.",
          objs: [heart],
          at: [1.9, 0.35, 0.6],
        },
      ];

    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 20;
    S.slider("How deep a breath", [10, 100, 50, 5], "%", (v) => {
      depth = v / 100;
      if (!auto) goal = depth;
    });
    S.buttons([
      [
        "Breathe in",
        () => {
          byHand();
          goal = depth;
        },
      ],
      [
        "Breathe out",
        () => {
          byHand();
          goal = 0;
        },
      ],
    ]);
    autoBtn = S.toggle("Breathe by itself", auto, (on) => {
      auto = on;
      clock = 0;
    });
    const bottleBtn = S.toggle("Bottle and balloon", showBottle, (on) => {
      showBottle = on;
      view();
    });
    S.toggle("Hole in the bottle", hole, (on) => {
      hole = on;
      if (on && !showBottle) bottleBtn.click();
      else view();
    });
    viewer = labelledViewer(S, parts, idle);
    if (!auto) goal = depth;

    // pull the diaphragm (or the bottle's sheet) down and up with a finger
    const ray = new T.Raycaster(),
      ndc = new T.Vector2();
    let pullFrom = 0;
    bodyHold(
      S,
      (e) => {
        const r = S.gl.domElement.getBoundingClientRect();
        ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2);
        ray.setFromCamera(ndc, camera);
        if (!ray.intersectObjects(showBottle ? [diaphragm, sheet, knob] : [diaphragm], false).length) return false;
        byHand();
        pullFrom = pull;
        return true;
      },
      (dx, dy) => {
        goal = clamp(pullFrom + dy / 90, 0, 1);
      },
    );

    S.frame((dt) => {
      if (auto) {
        clock += dt;
        goal = clock % 3.2 < 1.4 ? depth : 0;
      }
      const was = pull;
      pull = S.calm && !auto ? goal : pull + clamp(goal - pull, -dt * 0.8, dt * 0.8);
      if (pull === was) return;
      dir = pull > was ? 1 : -1;
      airFlow += (pull - was) * 0.5;
      pose();
      tell();
    });
  },
};

SIMS["food-journey"] = {
  title: "The journey of one mouthful",
  run(S) {
    const { T, scene, camera } = S,
      rnd = bodyRandom(3),
      V = (p) => new T.Vector3(...p),
      add = (...l) => (scene.add(...l), l),
      ball = (pos, size, mat) => lifeMesh(T, new T.SphereGeometry(1, 24, 16), mat, pos, size);
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.6;

    // IN THE BODY. The food tube, in its real order, and the helper organs that send juices in.
    const mouthMat = lifeMat(T, 0xb8405a),
      toothMat = lifeMat(T, 0xffffff),
      mouthAt = [0, 2.85, 0.2],
      mouth = [
        ball(mouthAt, [0.36, 0.2, 0.25], mouthMat),
        ...[-2, -1, 0, 1, 2].flatMap((k) =>
          [-1, 1].map((s) =>
            lifeMesh(T, new T.BoxGeometry(0.1, 0.09, 0.06), toothMat, [k * 0.12, 2.85 + s * 0.12, 0.42]),
          ),
        ),
      ],
      pipePts = [
        [0, 2.7, 0.1],
        [0, 2.2, -0.25],
        [0.05, 1.95, -0.25],
        [0.3, 1.7, -0.1],
      ],
      stomachPts = [
        [0.3, 1.7, -0.1],
        [0.85, 1.78, 0],
        [1.08, 1.35, 0.05],
        [0.85, 0.95, 0.05],
        [0.25, 0.85, 0],
      ],
      smallPts = [
        [0.25, 0.85, 0],
        [-0.35, 0.82, -0.25],
        [-0.62, 0.5, -0.35],
        [-0.4, 0.18, -0.35],
        [0.15, 0.15, -0.35],
        [0.75, -0.35, -0.3],
        ...[0, 1, 2, 3, 4].flatMap((row) => {
          const y = -0.75 - row * 0.3,
            s = row % 2 ? -1 : 1;
          return [
            [s * 0.85, y, 0.1],
            [0, y - 0.05, 0.2],
            [-s * 0.85, y, 0.1],
            ...(row < 4 ? [[-s * 1.0, y - 0.15, 0.1]] : []),
          ];
        }),
        [-1.3, -1.87, 0.1],
      ],
      largePts = [
        [-1.3, -1.87, 0.1],
        [-1.5, -1.75, 0.1],
        [-1.52, -1.0, 0.15],
        [-1.45, -0.4, 0.2],
        [-0.8, -0.28, 0.3],
        [0, -0.38, 0.35],
        [0.8, -0.25, 0.3],
        [1.45, -0.1, 0.2],
        [1.58, -0.6, 0.15],
        [1.55, -1.9, 0.1],
        [1.1, -2.45, 0.1],
        [0.5, -2.45, 0.1],
        [0.12, -2.7, 0.05],
        [0, -3.0, 0],
      ],
      pipe = bodyTube(T, pipePts, 0.1, lifeMat(T, 0xe58a8a)),
      stomachMat = lifeMat(T, 0xf0a06a),
      stomachPath = new T.CatmullRomCurve3(stomachPts.map(V)),
      stomach = Array.from({ length: 25 }, (_, i) => {
        const p = stomachPath.getPointAt(i / 24),
          r = 0.14 + 0.3 * Math.sin((Math.PI * i) / 24) ** 0.7;
        return ball([p.x, p.y, p.z], [r, r, r * 0.85], stomachMat);
      }),
      small = bodyTube(T, smallPts, 0.11, lifeMat(T, 0xf7b7a3)),
      largeMat = lifeMat(T, 0xc98a6b),
      large = [bodyTube(T, largePts, 0.2, largeMat), ball([-1.5, -2.08, 0.1], [0.24, 0.26, 0.24], largeMat)],
      liverMat = lifeMat(T, 0x9c4a3a),
      liver = [
        ball([-0.95, 1.45, 0.1], [0.85, 0.42, 0.45], liverMat),
        ball([-0.7, 0.98, 0.4], [0.1, 0.17, 0.1], lifeMat(T, 0x6fae4a)),
      ],
      pancreas = ball([0.25, 0.5, -0.4], [0.6, 0.13, 0.12], lifeMat(T, 0xf2d06b)),
      portalPts = [
        [0, -1.2, -0.45],
        [-0.1, -0.2, -0.5],
        [-0.5, 0.6, -0.45],
        [-0.85, 1.15, -0.2],
      ],
      portal = bodyTube(T, portalPts, 0.06, lifeMat(T, 0xd23b3b)),
      ghost = lifeMat(T, 0xbcd0ff, 0.12, { depthWrite: false }),
      outline = [
        lifeMesh(T, new T.CapsuleGeometry(1, 3.6, 8, 24), ghost, [0, -0.55, -1.0], [1.95, 1, 0.3]),
        ball([0, 2.95, -0.6], [0.72, 0.72, 0.4], ghost),
      ];
    pancreas.rotation.z = 0.12;
    outline.forEach((m) => (m.userData.nopick = true));
    const inBody = add(...mouth, pipe, ...stomach, small, ...large, ...liver, pancreas, portal, ...outline);

    // UNROLLED: the same tube laid straight on the floor at its true length (1 here is 1 metre), beside a grown-up
    const FLOOR = -1.5,
      X0 = -4,
      straight = new T.Group(),
      laid = (m0, m1, r, mat) => {
        const m = lifeMesh(T, new T.CapsuleGeometry(r, m1 - m0 - 2 * r, 6, 12), mat, [
          X0 + (m0 + m1) / 2,
          FLOOR + r,
          0.3,
        ]);
        m.rotation.z = Math.PI / 2;
        return m;
      },
      skin = lifeMat(T, 0xbcd0ff, 0.75),
      PX = -1.9;
    straight.add(
      laid(0, 0.25, 0.07, pipe.material),
      laid(0.25, 0.5, 0.12, stomachMat),
      laid(0.5, 6.5, 0.09, small.material),
      laid(6.5, 8, 0.15, largeMat),
      // a grown-up 1.6 metres tall: legs, body, head
      ...[-1, 1].map((s) =>
        lifeMesh(T, new T.CylinderGeometry(0.07, 0.07, 0.75, 10), skin, [PX + s * 0.09, FLOOR + 0.375, -0.8]),
      ),
      lifeMesh(T, new T.CapsuleGeometry(0.17, 0.26, 6, 12), skin, [PX, FLOOR + 1.05, -0.8]),
      ball([PX, FLOOR + 1.475, -0.8], [0.125, 0.125, 0.125], skin),
      ...Array.from({ length: 9 }, (_, m) =>
        lifeMesh(T, new T.BoxGeometry(0.025, 0.16, 0.025), toothMat, [X0 + m, FLOOR - 0.14, 0.3]),
      ),
    );
    scene.add(straight);
    const straightTags = [
        ...[0, 2, 4, 6, 8].map((m) => S.label(m ? `${m} m` : "0", [X0 + m, FLOOR - 0.5, 0.3], 0.55)),
        S.label("Pipe, stomach", [X0 + 0.3, FLOOR + 0.6, 0.3], 0.5),
        S.label("Small intestine", [X0 + 4.8, FLOOR + 0.6, 0.3], 0.6),
        S.label("Large", [X0 + 7.25, FLOOR + 0.6, 0.3], 0.6),
        S.label("Grown-up 1.6 m", [PX, FLOOR + 1.9, -0.8], 0.55),
      ],
      clockTag = S.label("", [0, 0, 0], 0.7);

    // THE STATIONS: where the food is for each part of the slider (0 to 100), the path there, the real length in
    // metres from the top of the food pipe, and the hours on the clock at the start of the station
    const line = (pts) => new T.CatmullRomCurve3(pts.map(V)),
      stations = [
        {
          id: "mouth",
          to: 8,
          path: line([
            [0, 2.85, 0.42],
            [0, 2.8, 0.2],
          ]),
          m: [-0.12, -0.12],
          hrs: 0,
          say: "Mouth. Teeth cut and grind the bite. Saliva wets it and starts to turn starch into sugar. The tongue rolls it into a soft ball, ready to swallow.",
        },
        {
          id: "pipe",
          to: 14,
          path: pipe.userData.curve,
          m: [0, 0.25],
          hrs: 0.02,
          say: "Food pipe, about 25 centimetres long. Rings of muscle squeeze behind the ball of food and push it down in less than 10 seconds. It is pushed, not dropped: you could swallow with your head down.",
        },
        {
          id: "stomach",
          to: 34,
          path: stomachPath,
          m: [0.25, 0.5],
          hrs: 0.03,
          say: "Stomach. A stretchy bag of muscle that stores the meal and churns it with acid for 2 to 4 hours. The acid kills many microbes. The stomach lets the food out a little at a time. Only a small part of digestion happens here.",
        },
        {
          id: "small",
          to: 70,
          path: small.userData.curve,
          m: [0.5, 6.5],
          hrs: 3,
          say: "Small intestine, for 3 to 5 hours. Most digestion happens here, with bile from the liver and juices from the pancreas. The yellow dots are digested food and the blue dots are water. They pass through the wall into the blood, which carries them first to the liver.",
        },
        {
          id: "large",
          to: 96,
          path: large[0].userData.curve,
          m: [6.5, 8],
          hrs: 7,
          say: "Large intestine, wider and shorter. It takes back water (the blue dots) and is home to trillions of bacteria, who feed on the fibre we cannot digest. The leftovers stay here for 1 to 2 days.",
        },
        {
          id: "out",
          to: 100,
          path: line([
            [0, -3.0, 0],
            [0, -3.5, 0],
          ]),
          m: [8, 8.25],
          hrs: 40,
          say: "The leftovers, called faeces or poo, leave the body 1 to 3 days after the bite. About three quarters is water. Much of the rest is bacteria and fibre.",
        },
      ],
      END_HRS = 48,
      FOOD = [0xf2c36b, 0xe8b96a, 0xcfa35e, 0xb98a4a, 0x8b5a2b, 0x6f451f].map((c) => new T.Color(c)),
      bolus = ball([0, 0, 0], [1, 1, 1], new T.MeshBasicMaterial({ color: 0xf2c36b, depthTest: false })),
      rim = ball([0, 0, 0], [1.3, 1.3, 1.3], new T.MeshBasicMaterial({ color: 0xffffff, depthTest: false })),
      NF = 14,
      NW = 10,
      foodDots = bodyDots(S, NF, 0xffe14d, 0.2),
      waterDots = bodyDots(S, NW, 0x6fc3ff, 0.2),
      specks = Array.from({ length: NF + NW }, () => ({
        ph: rnd(),
        j: V([rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]).multiplyScalar(0.3),
      })),
      vessel = portalPts.map(V),
      at = new T.Vector3(),
      spot = new T.Vector3(),
      start = new T.Vector3(),
      up = new T.Vector3();
    // a white rim, so the food shows up against a tube of nearly its own colour
    rim.renderOrder = 5;
    bolus.renderOrder = 6;
    bolus.add(rim);
    scene.add(bolus);

    let f = 4,
      unrolled = false,
      auto = !S.calm,
      driving = false,
      time = 0,
      said = "",
      viewer,
      autoBtn,
      mover;
    const where = () => {
        const i = stations.findIndex((s) => f <= s.to),
          st = stations[i],
          from = i ? stations[i - 1].to : 0;
        return { i, st, k: (f - from) / (st.to - from) };
      },
      clockText = (h) =>
        h < 0.05
          ? "The first minute"
          : h < 1
            ? "Some minutes on"
            : h < 20
              ? `About ${Math.round(h)} hour${Math.round(h) === 1 ? "" : "s"} on`
              : h < 30
                ? "About 1 day on"
                : h < 44
                  ? "1 to 2 days on"
                  : "1 to 3 days on",
      idle = () =>
        where().st.say +
        (unrolled
          ? " Here the tube is unrolled to its true length beside a grown-up: about 8 metres, and three quarters of that is small intestine. It is drawn thicker than true. Muscles keep it pulled shorter in a living person, lengths differ from person to person, and a child's tube is shorter."
          : " The coils are drawn far shorter and tidier than they are: tap Unroll to see the true length."),
      place = () => {
        const { i, st, k } = where(),
          size = (unrolled ? 0.16 : 0.18) * [1.05, 0.9, 1, 1 - 0.4 * k, 0.6, 0.6][i],
          next = stations[i + 1];
        if (unrolled) at.set(X0 + st.m[0] + (st.m[1] - st.m[0]) * k, FLOOR + 0.1, 0.3);
        else st.path.getPointAt(k, at);
        bolus.position.copy(at);
        bolus.scale.setScalar(size);
        bolus.material.color.lerpColors(FOOD[i], FOOD[Math.min(i + 1, 5)], k);
        clockTag.position.set(...(unrolled ? [0, 1.5, 0] : [1.9, 2.9, 0]));
        clockTag.userData.set(clockText(st.hrs + ((next ? next.hrs : END_HRS) - st.hrs) * k));
        // what goes into the blood: digested food and water from the small intestine, water from the large intestine
        const nFood = st.id === "small" ? NF : 0,
          nWater = st.id === "small" ? NW : st.id === "large" ? 5 : 0,
          line = unrolled
            ? [start, up]
            : at.y > -0.4
              ? [start, ...vessel.slice(1)]
              : [start, vessel[0], ...vessel.slice(1)];
        specks.forEach((d, n) => {
          const isFood = n < NF,
            u = (d.ph + time * 0.22 + f * 0.05) % 1;
          start.copy(at).addScaledVector(d.j, unrolled ? 0.5 : 0.6);
          up.copy(start).setY(start.y + 0.9);
          (isFood ? foodDots : waterDots).put(isFood ? n : n - NF, bodyAlong(spot, line, u));
        });
        foodDots.show(nFood);
        waterDots.show(nWater);
        if (st.id + unrolled !== said) {
          said = st.id + unrolled;
          viewer?.refresh();
        }
      },
      parts = [
        {
          id: "mouth",
          name: "Mouth",
          job: "Teeth break the food into small pieces and saliva wets it. Your mouth makes about a litre of saliva every day.",
          objs: mouth,
          at: [-0.95, 2.85, 0.4],
        },
        {
          id: "pipe",
          name: "Food pipe",
          job: "A tube of muscle from the throat to the stomach. A wave of squeezing pushes each swallow down.",
          objs: [pipe],
          at: [0.95, 2.35, 0],
        },
        {
          id: "stomach",
          name: "Stomach",
          job: "A stretchy bag of muscle, below the ribs on the left. It stores food, churns it and mixes it with acid. A coat of slippery mucus keeps the acid off its own wall.",
          objs: stomach,
          at: [1.9, 1.25, 0.3],
        },
        {
          id: "small",
          name: "Small intestine",
          job: "Long, narrow and coiled: about 6 metres in a grown-up and only about 2.5 centimetres wide. Most digestion happens here, and nearly all the digested food passes into the blood here.",
          objs: [small],
          at: [0, -1.35, 0.6],
        },
        {
          id: "large",
          name: "Large intestine",
          job: "Wider and shorter, about 1.5 metres. It runs up the right side, across, and down the left. It takes back water and salts, and trillions of bacteria live in it.",
          objs: large,
          at: [1.85, -2.75, 0.3],
        },
        {
          id: "liver",
          name: "Liver",
          job: "Makes bile, a yellow-green liquid that breaks fat into tiny droplets, as dish soap does on a greasy plate. The small green bag under it, the gall bladder, stores the bile. Food never passes through the liver; blood carrying digested food does.",
          objs: liver,
          at: [-1.75, 2.05, 0.3],
        },
        {
          id: "pancreas",
          name: "Pancreas",
          job: "Sends juices into the small intestine that cut starch, protein and fat, and cancel the stomach's acid. Food never passes through the pancreas. It really lies behind the stomach; it is drawn a little lower so you can see it.",
          objs: [pancreas],
          at: [1.6, 0.45, 0],
        },
        {
          id: "portal",
          name: "Blood to the liver",
          job: "Blood from the intestines, carrying digested food and water, goes first to the liver. The liver stores some sugar and breaks down many harmful things. Then the blood carries the food to every cell.",
          objs: [portal],
          at: [-1.75, 0.55, 0],
        },
      ],
      view = () => {
        for (const o of inBody) o.visible = !unrolled;
        straight.visible = unrolled;
        for (const t of straightTags) t.visible = unrolled;
        viewer?.only(unrolled ? [] : parts.map((p) => p.id));
        camera.position.set(...(unrolled ? [0, 0.3, 8.1] : [0.6, 0.2, 9.0]));
        S.orbit.target.set(0, unrolled ? -0.75 : -0.2, 0);
        place();
      };

    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 20;
    mover = S.slider("Move the food along", [0, 100, f, 1], "", (v) => {
      f = v;
      if (auto && !driving) autoBtn?.click();
      place();
    });
    autoBtn = S.toggle("Travel by itself", auto, (on) => {
      auto = on;
    });
    S.toggle("Unroll to true length", unrolled, (on) => {
      unrolled = on;
      view();
    });
    viewer = labelledViewer(S, parts, idle);
    view();

    S.frame((dt) => {
      if (S.calm && !auto) return;
      time += dt;
      if (auto) {
        driving = true;
        mover.set(Math.min(100, f + dt * 2.5));
        driving = false;
        if (f >= 100) autoBtn.click();
      } else place();
    });
  },
};
