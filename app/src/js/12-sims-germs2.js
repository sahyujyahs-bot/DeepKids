/* 3D scene about how a few germs become many (list: app/content/3d_sims/MASTER.md, batch 7). Engine: 12-sim-engine.js
   Germs are living beings: "they" and "who" on screen, and nobody is blamed for being ill. */
const GERM_DOUBLE_HOURS = { warm: 1, cool: 4, fridge: 16 };
SIMS["germ-doubling"] = {
  title: "One germ becomes many",
  run(S) {
    const { T, scene, camera, orbit } = S,
      MAXDOTS = 128,
      plate = lifeMesh(T, new T.CylinderGeometry(3, 2.6, 0.25, 40), lifeMat(T, 0xf2efe6), [0, -0.15, 0]),
      dots = Array.from({ length: MAXDOTS }, (_, i) => {
        const a = i * 2.39996,
          r = 2.5 * Math.sqrt((i + 0.5) / MAXDOTS),
          d = lifeMesh(T, new T.SphereGeometry(0.17, 12, 10), lifeMat(T, 0x7cbf4f), [
            Math.cos(a) * r,
            0.1,
            Math.sin(a) * r,
          ]);
        d.visible = false;
        return d;
      }),
      count = S.label("1 germ", [0, 2.4, 0], 0.7),
      note = S.label("An example: real germs differ", [0, 1.6, 0], 0.45);
    scene.add(plate, ...dots);
    camera.position.set(0, 5.2, 5.2);
    orbit.target.set(0, 0, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 10;
    let hours = 0,
      place = "warm";
    const draw = () => {
      const n = Math.pow(2, hours / GERM_DOUBLE_HOURS[place]),
        shown = Math.min(MAXDOTS, Math.floor(n));
      dots.forEach((d, i) => (d.visible = i < shown));
      const big = n >= MAXDOTS;
      count.userData.set(
        big ? `${Math.floor(n).toLocaleString("en-IN")} germs` : `${shown} germ${shown > 1 ? "s" : ""}`,
      );
      S.say(
        `After ${hours} hour${hours === 1 ? "" : "s"} ${place === "warm" ? "in a warm kitchen" : place === "cool" ? "in a cool room" : "in a fridge"}: ${Math.floor(n).toLocaleString("en-IN")} germ${n >= 2 ? "s" : ""}. ` +
          (big
            ? `The plate shows only ${MAXDOTS} dots, but there are many more. Each germ splits into two, then each of those splits again.`
            : "Each germ splits into two, and then each of those splits into two again."),
      );
    };
    S.slider("Hours", [0, 12, 0, 1], " h", (v) => ((hours = v), draw()));
    S.buttons([
      ["Warm", () => ((place = "warm"), draw())],
      ["Cool", () => ((place = "cool"), draw())],
      ["Fridge", () => ((place = "fridge"), draw())],
    ]);
  },
};
