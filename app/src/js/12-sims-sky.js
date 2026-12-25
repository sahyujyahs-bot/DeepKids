/* 3D scenes about the sky (list: app/content/3d_sims/MASTER.md, batches 8 and 9). Engine and the way a scene is written: 12-sim-engine.js */
const MOON_MONTH = 29.53; // days from one New Moon to the next
const TILT = 20; // the Moon's path is tilted 5° in life; drawn bigger here because the Moon is drawn much closer to Earth than it is
// where the Moon is on a day of its month: it starts between the Sun (on the left) and the Earth, and goes round the Earth
// anticlockwise seen from above the north pole. The orbit can be tilted by `tilt` degrees about the line `node` degrees
// round the Earth (Rodrigues' turn of a point about an axis).
const moonSpot = (day, R, tilt, node) => {
  const a = (day / MOON_MONTH) * 2 * Math.PI,
    [px, pz] = [-Math.cos(a) * R, Math.sin(a) * R],
    t = (tilt * Math.PI) / 180,
    n = (node * Math.PI) / 180,
    [kx, kz] = [Math.cos(n), Math.sin(n)],
    dot = kx * px + kz * pz;
  // axis k lies flat (y = 0), so k x p = (0, kz*px - kx*pz, 0)
  return [
    px * Math.cos(t) + kx * dot * (1 - Math.cos(t)),
    (kz * px - kx * pz) * Math.sin(t),
    pz * Math.cos(t) + kz * dot * (1 - Math.cos(t)),
  ];
};
SIMS["moon-phases"] = {
  title: "Why the Moon changes shape",
  run(S) {
    const { T, scene, camera } = S,
      R = 4,
      moonR = 0.3;
    S.gl.shadowMap.enabled = true;
    S.sun.position.set(-12, 0, 0);
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(2048, 2048);
    Object.assign(S.sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 30 });
    S.sun.shadow.bias = -0.0005;
    S.ambient.intensity = 0.12;
    // the Sun is only drawn as a glowing ball and arrows, far to the left, so the Earth and Moon can be big
    const sunBall = new T.Mesh(new T.SphereGeometry(0.7, 32, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      earth = new T.Mesh(
        new T.SphereGeometry(1, 48, 32),
        new T.MeshStandardMaterial({ color: 0x2f6fd0, roughness: 0.9 }),
      ),
      moon = new T.Mesh(
        new T.SphereGeometry(moonR, 32, 16),
        new T.MeshStandardMaterial({ color: 0xcfcfcf, roughness: 1 }),
      ),
      ring = new T.Mesh(
        new T.RingGeometry(R - 0.015, R + 0.015, 128),
        new T.MeshBasicMaterial({ color: 0x8aa0d0, side: T.DoubleSide, transparent: true, opacity: 0.5 }),
      );
    sunBall.position.set(-8.5, 0, 0);
    for (const m of [earth, moon]) {
      m.castShadow = true;
      m.receiveShadow = true;
    }
    ring.rotation.x = -Math.PI / 2;
    // a few arrows of sunlight, all parallel, to show that the Sun lights half of everything
    for (const z of [-2, 0, 2]) {
      const arrow = new T.ArrowHelper(
        new T.Vector3(1, 0, 0),
        new T.Vector3(-6.6, 0, z * 1.6),
        2.6,
        0xffc83d,
        0.45,
        0.25,
      );
      scene.add(arrow);
    }
    scene.add(sunBall, earth, moon, ring);
    S.orbit.target.set(-2.2, 0, 0);
    camera.position.set(-2.2, 13.7, 5.9);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;
    life4Name(S, "Sun", [-8.5, 1.4, 0], 0.7);
    life4Name(S, "Earth", [0, 1.5, -0.2], 0.7);
    life4Name(S, "Sunlight", [-5.3, 0.3, 1.6], 0.5);
    life4Name(S, "Moon's path", [2.9, 0, 3.6], 0.5);
    life4Name(S, "Not to scale (tilt too big)", [-4, 0, -4.1], 0.45);
    const moonName = life4Name(S, "Moon", [0, 0.9, 0], 0.6);
    // the sky as seen from Earth: a camera on the Earth's surface looking at the Moon, in a small box in the corner
    const sky = new T.PerspectiveCamera(20, 1, 0.1, 100);
    S.inset(sky, "From Earth", [0.76, 0.62, 0.22]);
    let day = 0,
      tilt = TILT,
      node = 90,
      play = false;
    const put = () => {
      const [x, y, z] = moonSpot(day, R, tilt, node);
      moon.position.set(x, y, z);
      moonName.position.set(x, y + 0.9, z);
      const away = new T.Vector3(x, y, z).normalize();
      sky.position.copy(away).multiplyScalar(1.05);
      sky.lookAt(moon.position);
      const d = Math.round(day),
        name =
          d === 0 || d === 30
            ? "New Moon"
            : d < 7
              ? "a thin crescent, growing"
              : d < 9
                ? "First Quarter (half lit)"
                : d < 14
                  ? "a bulging Moon, growing"
                  : d < 16
                    ? "Full Moon"
                    : d < 22
                      ? "shrinking"
                      : d < 24
                        ? "Last Quarter (half lit)"
                        : "a thin crescent, shrinking";
      S.say(
        `Day ${d} of the Moon's month: ${name}. Half the Moon is always lit by the Sun; what changes is how much of the lit half faces Earth.`,
      );
    };
    const slider = S.slider("Day of the Moon's month", [0, MOON_MONTH, 0, 0.1], "", (v) => {
      day = v;
      put();
    });
    S.buttons([
      ["New", () => slider.set(0)],
      ["First half", () => slider.set(MOON_MONTH / 4)],
      ["Full", () => slider.set(MOON_MONTH / 2)],
      ["Last half", () => slider.set((MOON_MONTH * 3) / 4)],
      [
        "▶ Play",
        (bt) => {
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Play";
        },
      ],
    ]);
    const tiltRing = () => {
      const n = (node * Math.PI) / 180;
      ring.quaternion
        .setFromAxisAngle(new T.Vector3(Math.cos(n), 0, Math.sin(n)), (tilt * Math.PI) / 180)
        .multiply(new T.Quaternion().setFromEuler(new T.Euler(-Math.PI / 2, 0, 0)));
      put();
    };
    S.toggle("Moon's path tilted", true, (on) => {
      tilt = on ? TILT : 0;
      tiltRing();
    });
    S.slider("Where the tilt points (try 0°)", [0, 180, 90, 1], "°", (v) => {
      node = v;
      tiltRing();
    });
    S.frame((dt) => {
      earth.rotation.y += dt * 0.2;
      if (play && !S.calm) slider.set((day + dt * 2) % MOON_MONTH);
    });
    life4Lift(S);
  },
};
