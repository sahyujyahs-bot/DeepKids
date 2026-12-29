/* 3D scenes (list: app/content/3d_sims/MASTER.md). A scene is one entry in SIMS, written in a 12-sims-<group>.js file:
     SIMS["moon-phases"] = { title: "...", run(S) { ... } };
   run gets a stage S with the 3D library (S.T), a scene and camera, and ways to add controls: S.slider, S.buttons,
   S.toggle, S.say (the line under the picture), S.frame (code that runs every frame), S.inset (a second small view in a
   corner, with a label), S.label (a name floating in the scene), S.sun and S.ambient (the two lights), and S.calm (a child who asked for less motion). Small pieces to build with
   are in 12-sims-00-shared.js. The 3D library (web/public/vendor/three-*.js, built by app/build/three/build_three.sh) and the
   scenes are fetched the first time a scene opens, so the app stays small. A unit lists its scenes in u.sims (app/content/sims/map.json). */
const SIMS = {};
const THREE_SRC = "/vendor/three-0.170.0.js";
const scripts = {};
// a script fetched once, the first time it is needed
const scriptOnce = (src) =>
  (scripts[src] ||= new Promise((ok, no) => {
    const s = document.createElement("script");
    s.src = src;
    s.onload = ok;
    s.onerror = () => {
      delete scripts[src];
      no(new Error(src));
    };
    document.head.append(s);
  }));
// the 3D library and all the scenes. The website keeps the scenes in a file of their own (DK_SCENES); the single-file app has
// them in the page
const scenesLoad = () =>
  Promise.all([window.THREE || scriptOnce(THREE_SRC), window.DK_SCENES && scriptOnce(window.DK_SCENES)]);
const simSays = (host, t) => {
  const p = host.querySelector(".simsay");
  if (p) p.textContent = t || "";
};
// the card for a scene: a picture-less poster and a button, opened only when tapped (like the Sketchfab models)
function simCards(u) {
  return u.sims
    .map(
      (m) =>
        `<div class="fxslide"><p><b>${esc(m.title)}</b>${m.why ? "<br>" + esc(m.why) : ""}</p><p class="fxsm">Drag the picture to turn it. Move the sliders to change it.</p><div class="fxvid fxsim" data-sim="${esc(m.id)}"><button class="fxb" data-fx="sim">🔬 Try it in 3D</button></div></div>`,
    )
    .join("");
}
async function simOpen(b) {
  const host = b.parentNode;
  b.disabled = true;
  b.textContent = "Loading…";
  try {
    await scenesLoad();
  } catch (e) {
    b.disabled = false;
    b.textContent = "🔬 Try it in 3D";
    return toast("The 3D picture needs the internet the first time. Try again when you are online.");
  }
  if (SIMS[host.dataset.sim]) simMount(host);
}
// draw the scene named on the host (with a row of buttons to pick another, when the unit has several)
function simMount(host) {
  const sim = SIMS[host.dataset.sim],
    all = (host.dataset.all || "").split(",").filter((id) => SIMS[id]);
  host.classList.remove("fxvid");
  host.innerHTML = `<div class="sim3d"><canvas class="simcv" role="img" aria-label="${esc(sim.title)}"></canvas><details class="simcue"><summary>ⓘ What is happening</summary><p class="simsay" aria-live="polite"></p></details></div>${
    all.length > 1
      ? `<div class="row">${all.map((id) => `<button class="chip" data-fx="simpick" data-sim="${esc(id)}" aria-pressed="${id === host.dataset.sim}">${esc(SIMS[id].title)}</button>`).join("")}</div>`
      : ""
  }<div class="simctl"></div><div class="row"><button class="btn soft sm" data-fx="simreset">Start again</button></div>`;
  const cue = host.querySelector(".simcue");
  cue.open = !ui.simCueShut;
  cue.ontoggle = () => (ui.simCueShut = !cue.open);
  simStart(host, sim);
}
function simPick(b) {
  const host = b.closest(".fxsim");
  host.simStop?.();
  host.dataset.sim = b.dataset.sim;
  simMount(host);
}
// IAm's board: the unit's 3D scenes card becomes the live scene itself, which starts at once (the child asked to see it)
const simBoardHtml = (cardHtml) => {
  const ids = [...cardHtml.matchAll(/data-sim="([^"]+)"/g)].map((m) => m[1]);
  return `<div class="fxsim" data-sim="${esc(ids[0])}" data-all="${esc(ids.join(","))}"><p class="fxsm">Loading the 3D picture…</p></div>`;
};
async function simBoard(host) {
  try {
    await scenesLoad();
  } catch (e) {
    host.innerHTML = '<p class="fxsm">The 3D picture needs the internet the first time.</p>';
    return;
  }
  if (host.isConnected && SIMS[host.dataset.sim]) simMount(host);
}
function simReset(b) {
  const host = b.closest(".fxsim");
  host.simStop?.();
  const pic = host.querySelector(".sim3d");
  for (const el of pic.querySelectorAll(":scope > :not(.simcue)")) el.remove();
  pic.prepend(
    Object.assign(document.createElement("canvas"), {
      className: "simcv",
      role: "img",
      ariaLabel: SIMS[host.dataset.sim].title,
    }),
  );
  host.querySelector(".simctl").innerHTML = "";
  simSays(host, "");
  simStart(host, SIMS[host.dataset.sim]);
}
function simStart(host, sim) {
  const T = window.THREE,
    cv = host.querySelector(".simcv"),
    ctl = host.querySelector(".simctl");
  let gl;
  try {
    gl = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, preserveDrawingBuffer: true });
  } catch (e) {
    cv.replaceWith(
      Object.assign(document.createElement("p"), {
        className: "sm",
        textContent: "This phone cannot draw 3D pictures.",
      }),
    );
    return;
  }
  gl.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  const scene = new T.Scene(),
    camera = new T.PerspectiveCamera(45, 1, 0.1, 2000),
    orbit = new T.OrbitControls(camera, cv),
    frames = [],
    insets = [],
    labels = [],
    sun = new T.DirectionalLight(0xffffff, 2),
    ambient = new T.AmbientLight(0xffffff, 1.1),
    clock = new T.Clock(),
    S = {
      T,
      scene,
      camera,
      orbit,
      gl,
      sun,
      ambient,
      calm: motionCalm(),
      // a name floating in the scene, always facing the child: S.label("Earth", [x, y, z]) gives the sprite to move;
      // sprite.userData.set("new words") changes the words (long words shrink to fit)
      label(text, [x, y, z], size = 1.2) {
        const c = document.createElement("canvas"),
          g = c.getContext("2d"),
          map = new T.CanvasTexture(c),
          sp = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true }));
        c.width = 512;
        c.height = 64;
        sp.userData.set = (t) => {
          if (sp.userData.text === t) return;
          sp.userData.text = t;
          g.clearRect(0, 0, 512, 64);
          g.font = "600 40px sans-serif";
          const fs = Math.min(40, (40 * 240) / g.measureText(t).width);
          g.font = `600 ${fs}px sans-serif`;
          sp.userData.tw = (g.measureText(t).width / 512) * sp.scale.x; // how wide the words are in the scene, to keep them in view
          g.textAlign = "center";
          g.textBaseline = "middle";
          g.lineWidth = 8;
          g.strokeStyle = "rgba(5,8,20,.85)";
          g.fillStyle = "#fff";
          g.strokeText(t, 256, 34);
          g.fillText(t, 256, 34);
          map.needsUpdate = true;
        };
        sp.scale.set(size * 8, size, 1);
        sp.userData.set(text);
        labels.push(sp);
        sp.position.set(x, y, z);
        sp.renderOrder = 10;
        sp.layers.set(1); // names show in the main view only, not in a small second view
        scene.add(sp);
        return sp;
      },
      // a text sprite of your own that must stay inside the picture: S.keepIn(sprite), with sprite.userData.tw and .th as
      // the width and height the words fill in the scene (the sprite's own size if they are not set)
      keepIn: (sp) => (labels.push(sp), sp),
      // a second small view: S.inset(camera, "From Earth", [x, y, size]) with x and y from the bottom left, as fractions
      inset(cam, label, [x, y, size]) {
        const tag = document.createElement("span");
        tag.className = "simtag";
        tag.textContent = label;
        // a view in the right half has its name lined up with its right edge, so a long name is not cut off
        const right = x + size / 2 > 0.5;
        Object.assign(tag.style, {
          [right ? "right" : "left"]: `${(right ? 1 - x - size : x) * 100}%`,
          bottom: `${(y + (size * 4) / 3) * 100}%`,
        });
        host.querySelector(".sim3d").append(tag);
        insets.push({ cam, x, y, size });
      },
      say: (t) => simSays(host, t),
      frame: (fn) => frames.push(fn),
      // a slider: S.slider("Tilt", [0, 45, 23.5], "°", (v) => …); step is a fortieth of the range unless given
      slider(label, [lo, hi, v0, step], unit, fn) {
        const row = document.createElement("label"),
          inp = document.createElement("input"),
          out = document.createElement("b");
        row.className = "morow";
        row.innerHTML = `<span>${esc(label)}</span>`;
        Object.assign(inp, { type: "range", min: lo, max: hi, step: step || (hi - lo) / 40, value: v0 });
        const show = () => (out.textContent = `${+(+inp.value).toFixed(2)}${unit || ""}`);
        inp.addEventListener("input", () => {
          show();
          fn(+inp.value);
        });
        row.append(inp, out);
        ctl.append(row);
        show();
        fn(v0);
        return { set: (v) => ((inp.value = v), show(), fn(+v)) };
      },
      // buttons in a row: S.buttons([["Reverse", () => …], …])
      buttons(list) {
        const row = document.createElement("div");
        row.className = "row";
        const bts = list.map(([label, fn]) => {
          const bt = document.createElement("button");
          bt.className = "btn soft sm";
          bt.textContent = label;
          bt.addEventListener("click", () => fn(bt));
          row.append(bt);
          return bt;
        });
        ctl.append(row);
        return bts;
      },
      // an on/off switch (returns its button): S.toggle("Show the Sun's light", true, (on) => …)
      toggle(label, on, fn) {
        const bt = document.createElement("button");
        bt.className = "chip";
        bt.setAttribute("aria-pressed", on);
        bt.textContent = label;
        bt.addEventListener("click", () => {
          on = !on;
          bt.setAttribute("aria-pressed", on);
          fn(on);
        });
        ctl.append(bt);
        fn(on);
        return bt;
      },
    };
  sun.position.set(4, 8, 6);
  camera.layers.enable(1);
  orbit.enableDamping = true;
  orbit.enablePan = false;
  camera.position.set(0, 3, 9);
  scene.add(ambient, sun);
  const fit = () => {
    const w = cv.clientWidth,
      h = cv.clientHeight;
    if (w && (cv.width !== Math.round(w * gl.getPixelRatio()) || cv.height !== Math.round(h * gl.getPixelRatio()))) {
      gl.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
  };
  // a name near the edge of the picture is moved in just enough to be read whole (put back after drawing)
  const keepLabelsInView = () => {
    camera.updateMatrixWorld();
    const tan = Math.tan((camera.fov * Math.PI) / 360),
      v = new T.Vector3();
    return labels.map((sp) => {
      const home = sp.position.clone(),
        size = sp.scale.clone(),
        depth = -home.clone().applyMatrix4(camera.matrixWorldInverse).z;
      if (depth > 0 && sp.visible) {
        // the box the words fill, in screen units (the screen is 2 wide); one too big for the picture shrinks to fit
        const W = (sp.userData.tw ?? sp.scale.x) * 1.15, // a little room for the outline round the words
          H = (sp.userData.th ?? sp.scale.y * 0.8) * 1.15,
          shrink = Math.min(
            sp.userData.hud ? 0.75 : 1,
            1.9 / (W / (depth * tan * camera.aspect)),
            1.9 / (H / (depth * tan)),
          ),
          w = (W * shrink) / (depth * tan * camera.aspect),
          h = (H * shrink) / (depth * tan),
          { x: cx, y: cy } = sp.center;
        sp.scale.multiplyScalar(shrink);
        v.copy(home).project(camera);
        v.x = Math.max(-0.95 + cx * w, Math.min(0.95 - (1 - cx) * w, v.x));
        v.y = Math.max(-0.95 + cy * h, Math.min(0.95 - (1 - cy) * h, v.y));
        if (sp.userData.hud) (v.x = -0.95 + cx * w), (v.y = 0.95 - (1 - cy) * h); // a readout panel sits in the top-left corner
        sp.position.copy(v.unproject(camera));
      }
      return { home, size };
    });
  };
  sim.run(S);
  let raf = 0,
    live = true;
  const tick = () => {
    if (!live || !cv.isConnected) return host.simStop?.();
    raf = requestAnimationFrame(tick);
    if (document.hidden || !cv.clientWidth) return clock.getDelta();
    fit();
    const dt = Math.min(clock.getDelta(), 0.1);
    for (const fn of frames) fn(dt, clock.elapsedTime);
    orbit.update();
    gl.setScissorTest(false);
    gl.setViewport(0, 0, cv.clientWidth, cv.clientHeight);
    gl.setClearColor(0x000000, 0);
    const kept = keepLabelsInView();
    gl.render(scene, camera);
    labels.forEach((sp, i) => (sp.position.copy(kept[i].home), sp.scale.copy(kept[i].size)));
    gl.setScissorTest(true);
    for (const { cam, x, y, size } of insets) {
      const w = size * cv.clientWidth,
        r = [x * cv.clientWidth, y * cv.clientHeight, w, w];
      gl.setViewport(...r);
      gl.setScissor(...r);
      gl.setClearColor(0x05070f, 1);
      gl.clear();
      cam.aspect = 1;
      cam.updateProjectionMatrix();
      gl.render(scene, cam);
    }
  };
  host.simStop = () => {
    live = false;
    cancelAnimationFrame(raf);
    orbit.dispose();
    scene.traverse((o) => {
      o.geometry?.dispose();
      [].concat(o.material || []).forEach((m) => (m.map?.dispose(), m.dispose()));
    });
    gl.dispose();
    host.simStop = null;
  };
  tick();
}
