/* The small pieces every 3D scene is built from. Look here before writing a helper in a scene file. (Also shared: lifeMat and
   lifeMesh in 12-sims-life.js, mechText in 12-sims-mechanics.js.) All the 12-sims-*.js files are one bundle, scenes.js on the
   website, fetched the first time a scene is opened (scenesLoad in 12-sim-engine.js). T is the 3D library, S the stage. */

/* Numbers */
const simClamp = (v, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, v));
// how far v has come from a to b: 0 before a, 1 after b
const simSpan = (v, a, b) => simClamp((v - a) / (b - a));
// the same, with a soft start and stop
const simEase = (v, a, b) => {
  const k = simSpan(v, a, b);
  return k * k * (3 - 2 * k);
};
const simMix = (a, b, k) => a + (b - a) * k;
// the same "random" numbers every time, so "Start again" gives the same picture
const simRandom = (seed) => () => (seed = (seed * 16807) % 2147483647) / 2147483647;

/* Things */
const simMat = (T, color, roughness = 0.7, extra = {}) => new T.MeshStandardMaterial({ color, roughness, ...extra });
// put a thing at a place in the scene
const simAt = (obj, x = 0, y = 0, z = 0) => (obj.position.set(x, y, z), obj);
// a plain shape with a colour, put in place
const simShape = (T, geo, color, [x, y, z], extra) => simAt(new T.Mesh(geo, simMat(T, color, 0.65, extra)), x, y, z);
// swap the shape of a mesh for another and free the old one
const simReshape = (mesh, geo) => {
  mesh.geometry.dispose();
  mesh.geometry = geo;
};
// lay a rod that can move (a cylinder one unit long, standing up) between two points
const simLay = (T, rod, a, b) => {
  const d = new T.Vector3().subVectors(b, a),
    len = d.length();
  rod.position.copy(a).addScaledVector(d, 0.5);
  rod.scale.set(1, len || 0.001, 1);
  rod.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.divideScalar(len || 1));
};
// a round rod between two points that stay where they are ([x, y, z] or vectors)
const simRod = (T, a, b, r, mat) => {
  const from = new T.Vector3(...a),
    d = new T.Vector3(...b).sub(from),
    rod = new T.Mesh(new T.CylinderGeometry(r, r, d.length(), 12), mat);
  rod.position.copy(from).addScaledVector(d, 0.5);
  rod.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize());
  return rod;
};
// a thin curved pipe, wire or thread through points [[x, y, z], …]
const simTube = (T, pts, r, mat, seg = pts.length * 6) => new T.Mesh(simPipe(T, pts, r, seg), mat);
const simPipe = (T, pts, r, seg) =>
  new T.TubeGeometry(new T.CatmullRomCurve3(pts.map((p) => new T.Vector3(...p))), seg, r, 8);
// a fat arrow that can be seen on a phone: gives { g, set(x, y, z, dx, dy, dz) }, where d is the arrow itself (its length is
// the length of d); a very short arrow is hidden
const simArrow = (S, color, thick = 0.07) => {
  const T = S.T,
    g = new T.Group(),
    mat = new T.MeshBasicMaterial({ color }),
    shaft = new T.Mesh(new T.CylinderGeometry(thick, thick, 1, 10), mat),
    head = new T.Mesh(new T.ConeGeometry(thick * 2.6, thick * 5, 14), mat),
    up = new T.Vector3(0, 1, 0),
    d = new T.Vector3();
  g.add(shaft, head);
  S.scene.add(g);
  return {
    g,
    set(x, y, z, dx, dy, dz) {
      const len = Math.hypot(dx, dy, dz);
      g.visible = len > 0.06;
      if (!g.visible) return;
      const tip = Math.min(thick * 5, len * 0.6);
      g.position.set(x, y, z);
      g.quaternion.setFromUnitVectors(up, d.set(dx, dy, dz).normalize());
      shaft.scale.y = len - tip;
      shaft.position.y = (len - tip) / 2;
      head.scale.y = tip / (thick * 5);
      head.position.y = len - tip / 2;
    },
  };
};

/* Pictures drawn in code */
// the skin of a thing: draw(g) paints it on a canvas w × h dots
const simSkin = (T, w, h, draw) => {
  const cv = document.createElement("canvas");
  cv.width = w;
  cv.height = h;
  draw(cv.getContext("2d"));
  const map = new T.CanvasTexture(cv);
  map.colorSpace = T.SRGBColorSpace;
  return map;
};
// a round glow that fades outwards: stops are [how far out, colour]
const simFade = (T, stops, size = 64) => {
  const c = document.createElement("canvas"),
    g = c.getContext("2d"),
    r = size / 2;
  c.width = c.height = size;
  const fade = g.createRadialGradient(r, r, 0, r, r, r);
  for (const [at, colour] of stops) fade.addColorStop(at, colour);
  g.fillStyle = fade;
  g.fillRect(0, 0, size, size);
  return new T.CanvasTexture(c);
};
// a drawing as the skin of a shape; `vivid` keeps its colours as strong as they were drawn (without it they come out paler)
const simMap = (T, cv, vivid) => {
  const map = new T.CanvasTexture(cv);
  if (vivid) map.colorSpace = T.SRGBColorSpace;
  return map;
};
// a flat board standing in the scene to draw on (a graph, a screen, letters): w and h in the scene, px dots across; gives
// { mesh, g (the drawing context), W, H (its size in dots), done() to call after drawing }
const simSheet = (T, w, h, px, vivid) => {
  const cv = document.createElement("canvas"),
    g = cv.getContext("2d");
  cv.width = px;
  cv.height = Math.round((px * h) / w);
  const map = simMap(T, cv, vivid),
    mesh = new T.Mesh(
      new T.PlaneGeometry(w, h),
      new T.MeshBasicMaterial({ map, transparent: true, side: T.DoubleSide }),
    );
  return { mesh, g, W: cv.width, H: cv.height, done: () => (map.needsUpdate = true) };
};
// a drawing that always faces the child: w × h dots, each `unit` wide in the scene, centred on [x, y, z], or with its top left
// corner there when `corner`
const simPicture = (S, [x, y, z], [w, h], unit, corner, vivid) => {
  const T = S.T,
    cv = document.createElement("canvas"),
    map = simMap(T, cv, vivid),
    sp = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true }));
  cv.width = w;
  cv.height = h;
  sp.scale.set(w * unit, h * unit, 1);
  if (corner) sp.center.set(0, 1);
  sp.position.set(x, y, z);
  sp.renderOrder = 10;
  sp.layers.set(1);
  S.scene.add(sp);
  return { sp, g: cv.getContext("2d"), done: () => (map.needsUpdate = true) };
};

/* The child's finger */
// the child drags a thing in a flat plane: the upright one (z = 0), or a table top (y = 0) when `table`. A touch within `reach`
// of where() ([across, up] or [across, back], read afresh at each touch) takes hold, move(across, up or back) is called as
// the finger goes, and the view does not turn meanwhile. Gives held(), true while the finger holds the thing
function simDrag(S, { where, reach, move, table }) {
  const cv = S.gl.domElement,
    ray = new S.T.Raycaster(),
    plane = new S.T.Plane(new S.T.Vector3(0, table ? 1 : 0, table ? 0 : 1), 0),
    hit = new S.T.Vector3();
  let held = false;
  const touch = (e) => {
    const r = cv.getBoundingClientRect();
    ray.setFromCamera(
      new S.T.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2),
      S.camera,
    );
    return ray.ray.intersectPlane(plane, hit) && [hit.x, table ? hit.z : hit.y];
  };
  const drop = () => {
    held = false;
    S.orbit.enabled = true;
  };
  // heard before the engine's own listener (capture), so that the view stays still while the thing is held
  cv.addEventListener(
    "pointerdown",
    (e) => {
      const spot = where(),
        at = spot && touch(e);
      if (!at || Math.hypot(at[0] - spot[0], at[1] - spot[1]) > reach) return;
      held = true;
      S.orbit.enabled = false;
      cv.setPointerCapture(e.pointerId);
    },
    true,
  );
  cv.addEventListener("pointermove", (e) => {
    const at = held && touch(e);
    if (at) move(...at);
  });
  cv.addEventListener("pointerup", drop);
  cv.addEventListener("pointercancel", drop);
  return () => held;
}
