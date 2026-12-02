/* DeepKids video 3: "What nobody knows yet" (DNA and RNA unit).
   Three.js r160 scene. window.renderAt(T) draws the exact frame at T seconds.
   Everything is code-drawn: wobbly ink lines, glow, paper grain. No outside images. */
const W = 1080, H = 1920;
const INK = '#1F2440', PAPER = '#FCFCF8', RED = '#D7372B', SUN = '#E8A317', PEACOCK = '#0F6E6B', CHALK = '#F4ECD6';

/* ---------- timeline (seconds). Voice: founder clips A, B, C, D + Alba questions ---------- */
const TL = {
  A: 0.6, B: 4.3, C: 45.3, D: 49.1, END: 54.5,
  q: [
    { id: 'q1', s: 7.9, d: 6.2, v: 2.74 },
    { id: 'q2', s: 14.1, d: 7.2, v: 3.99 },
    { id: 'q3', s: 21.3, d: 5.4, v: 1.85 },
    { id: 'q4', s: 26.7, d: 8.0, v: 4.33 },
    { id: 'q5', s: 34.7, d: 10.4, v: 6.9 },
  ],
};
const VOICE_LEAD = 0.6; // picture starts this long before the question voice
const CP = [[-350, 790], [-170, 835], [10, 772], [185, 838], [350, 782]]; // constellation of 5 question stars

/* ---------- small maths ---------- */
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const eo3 = (t) => 1 - Math.pow(1 - clamp(t), 3);
const eio = (t) => { t = clamp(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const eob = (t) => { t = clamp(t); const c = 1.7; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const hash = (i, k) => { let h = Math.imul(i * 374761393 + k * 668265263, 1274126177); h = (h ^ (h >>> 13)) >>> 0; return (h % 10000) / 10000; };

/* ---------- three.js setup ---------- */
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.setClearColor(0x120a26, 1);
const scene = new THREE.Scene();
const camera = new THREE.OrthographicCamera(-W / 2, W / 2, H / 2, -H / 2, -1000, 1000);
let ORDER = 0, BOIL = 0, NOW = 0;

function mat(color, op = 1, add = false) {
  const m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: op, depthTest: false, depthWrite: false });
  m.userData.o = op; if (add) m.blending = THREE.AdditiveBlending; return m;
}
const setO = (obj, v) => { obj.material.userData.o = v; };

/* soft textures */
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h); const t = new THREE.CanvasTexture(c); t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; return t; }
const glowTex = canvasTex(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.25, 'rgba(255,255,255,0.55)'); g.addColorStop(0.6, 'rgba(255,255,255,0.12)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
const starTex = canvasTex(256, 256, (x) => {
  const g = x.createRadialGradient(128, 128, 0, 128, 128, 90); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.18, 'rgba(255,255,255,0.7)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  x.fillStyle = 'rgba(255,255,255,0.95)'; x.beginPath();
  for (let i = 0; i < 8; i++) { const a = (i * Math.PI) / 4, r = i % 2 ? 22 : 124; x.lineTo(128 + Math.cos(a) * r, 128 + Math.sin(a) * r); }
  x.closePath(); x.fill();
});
function glow(parent, x, y, size, color = '#fff', op = 1, tex = glowTex) {
  const m = new THREE.SpriteMaterial({ map: tex, color, transparent: true, opacity: op, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending });
  m.userData.o = op; const s = new THREE.Sprite(m); s.position.set(x, y, 0); s.scale.set(size, size, 1); s.renderOrder = ORDER++; parent.add(s); return s;
}

/* ---------- hand-drawn ribbon (ink line with a wobble and tapered ends) ---------- */
class Ribbon {
  constructor(parent, o = {}) {
    Object.assign(this, { color: '#fff', width: 8, max: 320, closed: false, add: false, op: 1, seed: Math.random() * 100, wob: 1.4, taper: true }, o);
    this.pos = new Float32Array(this.max * 2 * 3);
    this.geo = new THREE.BufferGeometry();
    this.geo.setAttribute('position', new THREE.BufferAttribute(this.pos, 3).setUsage(THREE.DynamicDrawUsage));
    const idx = []; for (let i = 0; i < this.max - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    this.geo.setIndex(idx);
    this.mesh = new THREE.Mesh(this.geo, mat(this.color, this.op, this.add));
    this.mesh.frustumCulled = false; this.mesh.renderOrder = ORDER++; parent.add(this.mesh);
  }
  get material() { return this.mesh.material; }
  set(pts, reveal = 1, ws = 1) {
    let n = pts.length;
    if (this.closed && n > 1) { pts = pts.concat([pts[0]]); n++; }
    const m = Math.min(this.max, Math.ceil(n * clamp(reveal)));
    if (m < 2) { this.geo.setDrawRange(0, 0); return; }
    const P = this.pos;
    for (let i = 0; i < m; i++) {
      const p = pts[i], a = pts[Math.max(0, i - 1)], b = pts[Math.min(n - 1, i + 1)];
      let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l;
      const wx = this.wob * Math.sin(p[0] * 0.047 + p[1] * 0.021 + this.seed + BOIL * 1.7);
      const wy = this.wob * Math.sin(p[1] * 0.053 - p[0] * 0.017 + this.seed * 1.3 + BOIL * 2.1);
      const u = m > 1 ? i / (m - 1) : 0;
      const tp = this.taper && !this.closed ? 0.22 + 0.78 * Math.pow(Math.sin(Math.PI * u), 0.45) : 1;
      const w = (this.width * ws * tp) / 2;
      const x = p[0] + wx, y = p[1] + wy;
      P[i * 6] = x - ty * w; P[i * 6 + 1] = y + tx * w; P[i * 6 + 2] = 0;
      P[i * 6 + 3] = x + ty * w; P[i * 6 + 4] = y - tx * w; P[i * 6 + 5] = 0;
    }
    this.geo.attributes.position.needsUpdate = true; this.geo.setDrawRange(0, (m - 1) * 6);
  }
}
/* many thin quads in one buffer (rungs of a ladder, light rays) */
class Quads {
  constructor(parent, color, max = 100, op = 1, add = false) {
    this.max = max; this.pos = new Float32Array(max * 4 * 3); this.geo = new THREE.BufferGeometry();
    this.geo.setAttribute('position', new THREE.BufferAttribute(this.pos, 3).setUsage(THREE.DynamicDrawUsage));
    const idx = []; for (let i = 0; i < max; i++) { const a = i * 4; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } this.geo.setIndex(idx);
    this.mesh = new THREE.Mesh(this.geo, mat(color, op, add)); this.mesh.frustumCulled = false; this.mesh.renderOrder = ORDER++; parent.add(this.mesh);
  }
  set(segs, w) { // segs: [x0,y0,x1,y1]
    const n = Math.min(this.max, segs.length), P = this.pos;
    for (let i = 0; i < n; i++) {
      const [x0, y0, x1, y1] = segs[i]; let tx = x1 - x0, ty = y1 - y0; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l; const h = w / 2;
      const o = i * 12; P[o] = x0 - ty * h; P[o + 1] = y0 + tx * h; P[o + 2] = 0; P[o + 3] = x0 + ty * h; P[o + 4] = y0 - tx * h; P[o + 5] = 0;
      P[o + 6] = x1 - ty * h; P[o + 7] = y1 + tx * h; P[o + 8] = 0; P[o + 9] = x1 + ty * h; P[o + 10] = y1 - tx * h; P[o + 11] = 0;
    }
    this.geo.attributes.position.needsUpdate = true; this.geo.setDrawRange(0, n * 6);
  }
}
function poly(parent, pts, color, op = 1, add = false) {
  const sh = new THREE.Shape(pts.map((p) => new THREE.Vector2(p[0], p[1])));
  const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), mat(color, op, add)); m.renderOrder = ORDER++; parent.add(m); return m;
}
function spline(pts, per = 8, closed = false) {
  const c = new THREE.SplineCurve(pts.map((p) => new THREE.Vector2(p[0], p[1])));
  if (closed) { const ex = pts.concat([pts[0], pts[1], pts[2]]); const cc = new THREE.CatmullRomCurve3(ex.map((p) => new THREE.Vector3(p[0], p[1], 0)), false, 'catmullrom', 0.5); return cc.getPoints((pts.length) * per).slice(per, per * (pts.length + 1)).map((v) => [v.x, v.y]); }
  return c.getPoints((pts.length - 1) * per).map((v) => [v.x, v.y]);
}
const ell = (cx, cy, rx, ry, n = 56, a0 = 0, a1 = Math.PI * 2, rot = 0) => { const o = []; for (let i = 0; i <= n; i++) { const a = a0 + ((a1 - a0) * i) / n; const x = Math.cos(a) * rx, y = Math.sin(a) * ry; o.push([cx + x * Math.cos(rot) - y * Math.sin(rot), cy + x * Math.sin(rot) + y * Math.cos(rot)]); } return o; };
function circle(parent, x, y, r, color, op = 1) { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 28), mat(color, op)); m.position.set(x, y, 0); m.renderOrder = ORDER++; parent.add(m); return m; }

/* ---------- text on canvas (our fonts) ---------- */
function textPlane(parent, w, h, draw) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: canvasTex(w, h, draw), transparent: true, depthTest: false, depthWrite: false }));
  m.material.userData.o = 1; m.renderOrder = ORDER++; parent.add(m); return m;
}
function wrap(x, text, maxW) { const words = text.split(' '), lines = []; let cur = ''; for (const w of words) { const t = cur ? cur + ' ' + w : w; if (x.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t; } lines.push(cur); return lines; }
/* a scrap of notebook paper with a rule, a red margin line and a strip of tape */
function paperTag(parent, text, w = 900, rot = -0.025) {
  const c = document.createElement('canvas').getContext('2d'); c.font = "700 52px Mukta"; const lines = wrap(c, text, w - 170);
  const h = 70 + lines.length * 70, g = new THREE.Group(); g.rotation.z = rot;
  const sh = textPlane(g, w + 80, h + 80, (x, cw, ch) => { x.filter = 'blur(18px)'; x.fillStyle = 'rgba(8,4,24,0.65)'; x.fillRect(50, 56, cw - 100, ch - 100); });
  sh.position.set(6, -14, 0);
  const pp = textPlane(g, w, h, (x, cw, ch) => {
    x.fillStyle = PAPER; x.fillRect(0, 0, cw, ch);
    for (let i = 0; i < 9000; i++) { x.fillStyle = `rgba(${150 + (i % 60)},${140 + (i % 50)},${120},0.05)`; x.fillRect(Math.random() * cw, Math.random() * ch, 2, 1); }
    x.strokeStyle = 'rgba(111,142,214,0.45)'; x.lineWidth = 2; for (let y = 76; y < ch; y += 70) { x.beginPath(); x.moveTo(0, y); x.lineTo(cw, y); x.stroke(); }
    x.strokeStyle = RED; x.lineWidth = 3; x.beginPath(); x.moveTo(70, 0); x.lineTo(70, ch); x.stroke();
    x.fillStyle = INK; x.font = '700 52px Mukta'; x.textBaseline = 'alphabetic';
    lines.forEach((l, i) => x.fillText(l, 100, 62 + i * 70));
    x.strokeStyle = 'rgba(31,36,64,0.25)'; x.lineWidth = 3; x.strokeRect(1.5, 1.5, cw - 3, ch - 3);
  });
  const tape = textPlane(g, 190, 52, (x, cw, ch) => { x.fillStyle = 'rgba(232,163,23,0.82)'; x.fillRect(0, 0, cw, ch); x.fillStyle = 'rgba(255,255,255,0.18)'; for (let i = 0; i < cw; i += 16) x.fillRect(i, 0, 6, ch); });
  tape.position.set(w / 2 - 170, h / 2 - 2, 0); tape.rotation.z = 0.1;
  g.userData = { h }; parent.add(g); return g;
}

/* ---------- background: night sky of questions ---------- */
const bgMat = new THREE.ShaderMaterial({
  uniforms: { uT: { value: 0 } }, depthTest: false, depthWrite: false,
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: `varying vec2 vUv; uniform float uT;
  float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
  float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
  float fbm(vec2 p){ float a=.5, s=0.; for(int i=0;i<4;i++){ s+=a*n(p); p=p*2.03+7.1; a*=.5; } return s; }
  void main(){
    vec2 uv=vUv; vec3 top=vec3(.055,.035,.15), mid=vec3(.118,.078,.212), bot=vec3(.24,.12,.33);
    vec3 c=mix(bot,mid,smoothstep(0.,.45,uv.y)); c=mix(c,top,smoothstep(.45,1.,uv.y));
    float f=fbm(uv*vec2(2.2,3.6)+vec2(uT*.012,-uT*.008)); float f2=fbm(uv*vec2(3.1,2.4)+13.+vec2(-uT*.01,uT*.012));
    c+=vec3(.22,.06,.32)*smoothstep(.45,.85,f)*.55; c+=vec3(.02,.22,.26)*smoothstep(.5,.9,f2)*.45;
    c+=vec3(.5,.18,.2)*pow(1.-uv.y,5.)*.22;
    gl_FragColor=vec4(c,1.);
  }`,
});
const bg = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), bgMat); bg.renderOrder = ORDER++; bg.frustumCulled = false; scene.add(bg);

const starMat = new THREE.ShaderMaterial({
  uniforms: { uT: { value: 0 }, uA: { value: 1 } }, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: `attribute float size; attribute float phase; attribute vec3 col; uniform float uT; varying vec3 vC; varying float vA; varying float vS;
  void main(){ float tw=.62+.38*sin(uT*(1.1+phase*.9)+phase*40.); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_PointSize=size*(.8+.2*tw); vC=col; vA=tw; vS=size; }`,
  fragmentShader: `varying vec3 vC; varying float vA; varying float vS; uniform float uA;
  void main(){ vec2 p=gl_PointCoord-.5; float d=length(p); float a=pow(smoothstep(.5,0.,d),2.2);
    float cr=(exp(-abs(p.x)*40.)*exp(-abs(p.y)*5.)+exp(-abs(p.y)*40.)*exp(-abs(p.x)*5.))*step(14.,vS)*.9;
    gl_FragColor=vec4(vC*(a+cr),1.)*vA*uA; }`,
});
function stars(parent, n, seed, region, sizeR, cols) {
  const r = rng(seed), pos = new Float32Array(n * 3), size = new Float32Array(n), ph = new Float32Array(n), col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    pos[i * 3] = lerp(region[0], region[2], r()); pos[i * 3 + 1] = lerp(region[1], region[3], r());
    size[i] = lerp(sizeR[0], sizeR[1], Math.pow(r(), 2.4)); ph[i] = r();
    const c = new THREE.Color(cols[Math.floor(r() * cols.length)]); col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b;
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('size', new THREE.BufferAttribute(size, 1));
  g.setAttribute('phase', new THREE.BufferAttribute(ph, 1)); g.setAttribute('col', new THREE.BufferAttribute(col, 3));
  const p = new THREE.Points(g, starMat); p.frustumCulled = false; p.renderOrder = ORDER++; parent.add(p); return p;
}
stars(scene, 260, 7, [-540, -960, 540, 960], [3, 12], ['#ffffff', '#cfd8ff', '#ffe9b0', '#ffc9d6']);
stars(scene, 26, 11, [-520, -700, 520, 940], [18, 34], ['#ffffff', '#ffe9b0', '#bfe9ff']);

/* ---------- soft particle points (cells, sparks) ---------- */
function particles(parent, n, size, op = 1) {
  const g = new THREE.BufferGeometry(); const pos = new Float32Array(n * 3), col = new Float32Array(n * 3), sz = new Float32Array(n);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('col', new THREE.BufferAttribute(col, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('size', new THREE.BufferAttribute(sz, 1));
  sz.fill(size);
  const m = new THREE.ShaderMaterial({
    uniforms: { uA: { value: op } }, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'attribute vec3 col; attribute float size; varying vec3 vC; void main(){ gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_PointSize=size; vC=col; }',
    fragmentShader: 'varying vec3 vC; uniform float uA; void main(){ vec2 p=gl_PointCoord-.5; float d=length(p); float a=smoothstep(.5,.0,d); gl_FragColor=vec4(vC*(a*a*1.3+smoothstep(.2,.0,d)*.5),1.)*uA; }',
  });
  m.userData.o = op; const pt = new THREE.Points(g, m); pt.frustumCulled = false; pt.renderOrder = ORDER++; parent.add(pt); return { pt, pos, col, g, m };
}

/* ---------- a "?" drawn by hand (the mark of every unknown) ---------- */
function qPts(s = 1) { // centred question mark, height ~ 2.2*s
  const arc = ell(0, 0.55 * s, 0.62 * s, 0.62 * s, 18, Math.PI * 0.95, -Math.PI * 0.62);
  const tail = spline([[0.43 * s, 0.1 * s], [0.12 * s, -0.4 * s], [0, -0.7 * s], [0, -0.95 * s]], 6);
  return arc.concat(tail.slice(1));
}
function qMark(parent, color = '#ffe9b0', width = 14) {
  const g = new THREE.Group(); const r = new Ribbon(g, { color, width, max: 40, wob: 1.2 }); const r2 = new Ribbon(g, { color, width: width * 2.6, max: 40, add: true, op: 0.22, wob: 1.2 });
  const dot = circle(g, 0, -1.55, 1, color, 1); g.userData = { r, r2, dot };
  g.setS = (s, reveal = 1) => { const p = qPts(s); r.set(p, reveal); r2.set(p, reveal); dot.position.set(0, -1.55 * s * 0.92, 0); dot.scale.setScalar(s * 0.12); dot.visible = reveal > 0.98; };
  parent.add(g); return g;
}

/* ---------- people (code-drawn, women lead) ---------- */
function inked(parent, pts, fill, op = 1, chalk = CHALK, lw = 5) {
  const f = poly(parent, pts, fill, op); const r = new Ribbon(parent, { color: chalk, width: lw, max: pts.length + 4, closed: true, op: 0.92, wob: 1.1 }); r.set(pts); return { f, r };
}
function girlFront(parent) { // a girl in a kurta with two plaits, facing us; about 330 tall, origin at her feet
  const g = new THREE.Group();
  inked(g, spline([[-34, 0], [-36, 90], [-52, 150], [-46, 205], [46, 205], [52, 150], [36, 90], [34, 0]], 6), '#2a9d8f'); // dupatta/trousers
  inked(g, spline([[-64, 120], [-56, 215], [-36, 250], [36, 250], [56, 215], [64, 120], [40, 80], [-40, 80]], 6, true), '#E8A317'); // kurta
  inked(g, ell(-70, 140, 15, 62, 20, 0, Math.PI * 2, 0.06), '#B9744A'); inked(g, ell(70, 140, 15, 62, 20, 0, Math.PI * 2, -0.06), '#B9744A'); // arms
  inked(g, ell(-25, 190, 18, 78, 20, 0, Math.PI * 2, 0.12), '#1a1428'); inked(g, ell(25, 190, 18, 78, 20, 0, Math.PI * 2, -0.12), '#1a1428'); // plaits
  inked(g, ell(0, 292, 46, 50, 36), '#B9744A'); // face
  inked(g, spline([[-48, 292], [-44, 330], [0, 350], [44, 330], [48, 292], [28, 318], [0, 322], [-28, 318]], 6, true), '#1a1428'); // hair
  circle(g, -17, 290, 4.5, INK); circle(g, 17, 290, 4.5, INK); circle(g, 0, 312, 4, RED);
  for (const sx of [-1, 1]) { const b = new Ribbon(g, { color: INK, width: 3, max: 8, wob: 0.5 }); b.set(ell(sx * 17, 301, 11, 6, 8, Math.PI * 0.15, Math.PI * 0.85)); circle(g, sx * 30, 278, 8, '#d9826a', 0.5); }
  for (let i = 0; i < 6; i++) circle(g, -40 + i * 16, 262 + (i % 2) * 6, 3.5, '#fff7dd', 1); // jasmine at the parting
  inked(g, [[-22, 0], [-22, -14], [-4, -14], [-4, 0]], '#B9744A'); inked(g, [[4, 0], [4, -14], [22, -14], [22, 0]], '#B9744A'); // feet
  const nk = new Ribbon(g, { color: '#c4711a', width: 4, max: 20, wob: 0.6 }); nk.set(ell(0, 246, 30, 14, 14, Math.PI * 1.1, Math.PI * 1.9)); // neckline
  for (let i = 0; i < 5; i++) circle(g, -30 + i * 15, 150 + (i % 2) * 22, 4, '#fff1c2', 0.9); // block-print dots
  const sm = new Ribbon(g, { color: INK, width: 4, max: 12, wob: 0.6 }); sm.set(ell(0, 276, 14, 9, 10, Math.PI * 1.15, Math.PI * 1.85));
  parent.add(g); return g;
}
function girlBack(parent) { // a girl seen from behind, sitting cross-legged on the terrace; origin at the seat, about 330 tall
  const g = new THREE.Group(), SKIN = '#B9744A', HAIR = '#171126', TEAL = '#2a9d8f', DEEP = '#1c6f68';
  inked(g, ell(0, 18, 170, 40, 40), DEEP); // crossed legs
  inked(g, spline([[-92, 30], [-84, 100], [-64, 170], [-40, 205], [40, 205], [64, 170], [84, 100], [92, 30]], 6), TEAL); // kurta back
  const mid = new Ribbon(g, { color: '#17756e', width: 4, max: 12, op: 0.8, wob: 0.8 }); mid.set([[0, 190], [0, 40]]);
  for (let i = 0; i < 5; i++) circle(g, -40 + i * 20, 70 + (i % 2) * 36, 5, '#ffd166', 0.9); // little block-print dots
  inked(g, spline([[-70, 188], [-30, 150], [30, 120], [96, 90], [100, 120], [60, 175], [30, 205], [-30, 205]], 6, true), '#E8A317'); // dupatta over the shoulder
  inked(g, [[-14, 200], [-14, 232], [14, 232], [14, 200]], SKIN, 1, CHALK, 4); // neck
  inked(g, ell(-50, 262, 9, 14, 12), SKIN, 1, CHALK, 3); inked(g, ell(50, 262, 9, 14, 12), SKIN, 1, CHALK, 3); // ears
  inked(g, ell(0, 268, 52, 58, 40), HAIR); // head
  const part = new Ribbon(g, { color: '#5a4aa0', width: 4, max: 20, wob: 0.8 }); part.set(ell(0, 268, 38, 48, 14, Math.PI * 0.62, Math.PI * 0.18)); // shine on the hair
  for (let i = 0; i < 7; i++) { const a = Math.PI * (0.15 + i * 0.11); circle(g, Math.cos(a) * 46, 262 + Math.sin(a) * 50, 5.5, '#fff7dd', 1); } // jasmine flowers in her hair
  inked(g, spline([[-8, 216], [-18, 150], [-10, 80], [-2, 30], [6, 80], [14, 150], [10, 216]], 6, true), HAIR); // long plait
  for (let i = 0; i < 5; i++) { const r = new Ribbon(g, { color: '#5a4aa0', width: 2.5, max: 6, op: 0.7, wob: 0.6 }); r.set([[-9 + i * 0.5, 200 - i * 34], [8 - i * 0.5, 184 - i * 34]]); }
  circle(g, 2, 34, 8, RED, 1);
  glow(g, 0, 300, 220, '#ffe9b0', 0.22); glow(g, 50, 200, 160, '#ffe9b0', 0.14); // starlight on her hair and shoulder
  parent.add(g); return g;
}
function onion(parent) { // purple onion with a green shoot, origin at its middle
  const g = new THREE.Group();
  const body = spline([[0, 175], [38, 120], [96, 50], [112, -20], [86, -90], [34, -126], [0, -130], [-34, -126], [-86, -90], [-112, -20], [-96, 50], [-38, 120]], 8, true);
  inked(g, body, '#8e2f6b');
  for (const k of [0.74, 0.5, 0.26]) { const r = new Ribbon(g, { color: '#e79bc4', width: 4, max: 24, op: 0.8, wob: 1.0 }); r.set(ell(0, -22, 100 * k + 6, 128 * k + 20, 22, Math.PI * 0.55, Math.PI * 1.45)); const r2 = new Ribbon(g, { color: '#e79bc4', width: 4, max: 24, op: 0.8, wob: 1.0 }); r2.set(ell(0, -22, 100 * k + 6, 128 * k + 20, 22, -Math.PI * 0.45, Math.PI * 0.45)); }
  const sh = spline([[0, 170], [10, 230], [-8, 280], [4, 330]], 8); const s1 = new Ribbon(g, { color: '#7bd36a', width: 16, max: 40, wob: 1.2 }); s1.set(sh);
  const s2 = new Ribbon(g, { color: '#7bd36a', width: 12, max: 40, wob: 1.2 }); s2.set(spline([[8, 180], [50, 240], [60, 285]], 8));
  const root = new Ribbon(g, { color: CHALK, width: 4, max: 60, wob: 1.2 }); for (const dx of [-28, -8, 14, 32]) { const r = new Ribbon(g, { color: CHALK, width: 3.5, max: 12, wob: 1.2 }); r.set(spline([[dx, -128], [dx + (dx > 0 ? 8 : -8), -156], [dx + (dx > 0 ? 3 : -3), -180]], 4)); }
  parent.add(g); return g;
}

/* ---------- a scientist in a lab coat who scratches their head (puzzled). origin at the feet, about 340 tall ---------- */
function scientist(parent, o) {
  const g = new THREE.Group(), SK = o.skin, COAT = '#f1eee4';
  if (o.hair === 'plait') inked(g, spline([[-12, 270], [-26, 190], [-18, 120], [-6, 90], [6, 120], [14, 190], [18, 270]], 6, true), o.hc, 1, CHALK, 4); // plait behind her
  inked(g, [[-46, 0], [-46, 120], [-8, 120], [-6, 0]], '#2b2f55'); inked(g, [[6, 0], [8, 120], [46, 120], [46, 0]], '#2b2f55'); // trousers
  inked(g, [[-52, -8], [-52, 4], [-4, 4], [-4, -8]], '#171126'); inked(g, [[4, -8], [4, 4], [52, 4], [52, -8]], '#171126'); // shoes
  inked(g, spline([[-66, 240], [-74, 160], [-82, 85], [-40, 80], [0, 84], [40, 80], [82, 85], [74, 160], [66, 240], [30, 258], [-30, 258]], 6, true), COAT); // lab coat
  const vee = new Ribbon(g, { color: '#8c8aa8', width: 3, max: 8, wob: 0.6 }); vee.set([[-16, 256], [0, 150], [16, 256]]);
  inked(g, [[-16, 256], [0, 200], [16, 256]], o.under, 1, CHALK, 2); // her shirt at the neck
  circle(g, 30, 168, 6, '#c9c4b0', 1); circle(g, 30, 125, 6, '#c9c4b0', 1); // coat buttons
  inked(g, [[-15, 248], [-15, 276], [15, 276], [15, 248]], SK, 1, CHALK, 3); // neck
  if (o.hair === 'bun') { inked(g, ell(0, 352, 24, 20, 20), o.hc, 1, CHALK, 3); }
  inked(g, ell(0, 306, 48, 52, 40), SK); // face
  inked(g, spline([[-50, 306], [-46, 346], [0, 362], [46, 346], [50, 306], [30, 332], [0, 340], [-30, 332]], 6, true), o.hc, 1, CHALK, 3); // hair
  for (const sx of [-1, 1]) { circle(g, sx * 18, 306, 4.5, INK); const b = new Ribbon(g, { color: o.hc === '#e9e6ef' ? '#bbb' : '#1a1428', width: 4, max: 8, wob: 0.5 }); b.set([[sx * 30, 320 + (sx > 0 ? 9 : 0)], [sx * 8, 326 + (sx > 0 ? 9 : 0)]]); } // eyebrows, one raised
  const mo = new Ribbon(g, { color: INK, width: 4, max: 12, wob: 0.6 }); mo.set(ell(0, 284, 12, 6, 10, Math.PI * 0.1, Math.PI * 0.9)); // a puzzled mouth
  if (o.glasses) for (const sx of [-1, 1]) { const gl = new Ribbon(g, { color: '#e8d9a0', width: 4, max: 30, closed: true, wob: 0.5 }); gl.set(ell(sx * 18, 306, 15, 14, 18)); }
  if (o.beard) inked(g, spline([[-38, 290], [-30, 262], [0, 252], [30, 262], [38, 290], [20, 276], [0, 272], [-20, 276]], 6, true), o.hc, 1, CHALK, 3);
  if (o.bindi) circle(g, 0, 330, 4, RED);
  // left arm hangs and holds a notebook
  const arm1 = new Ribbon(g, { color: COAT, width: 34, max: 8, wob: 0.8, taper: false }); arm1.set([[-64, 232], [-84, 170], [-92, 120]]);
  const arm1c = new Ribbon(g, { color: CHALK, width: 3, max: 8, wob: 0.8 }); arm1c.set([[-82, 124], [-102, 124]]);
  circle(g, -94, 108, 14, SK, 1);
  inked(g, [[-120, 96], [-98, 90], [-86, 135], [-108, 142]], '#E8A317', 1, CHALK, 3); // her notebook
  // right arm goes up to the head and scratches
  const sl = new Ribbon(g, { color: COAT, width: 34, max: 10, wob: 0.8, taper: false }), fa = new Ribbon(g, { color: SK, width: 18, max: 6, wob: 0.6, taper: false });
  const hd = circle(g, 0, 0, 14, SK, 1), fg = new Ribbon(g, { color: SK, width: 7, max: 6, wob: 0.5 });
  const api = { g, update(t, ph) {
    const sc = Math.sin(t * 8 + ph), up = 1; const hx = 38 + sc * 7, hy = 338 + Math.cos(t * 8 + ph) * 5; // the scratching hand
    const ex = 100 + Math.sin(t * 8 + ph) * 3, ey = 258 + 0;
    sl.set([[64, 232], [88, 246], [ex, ey]]); fa.set([[ex, ey], [lerp(ex, hx, 0.55) + 4, lerp(ey, hy, 0.55) + 4], [hx + 10, hy - 6]]);
    hd.position.set(hx, hy, 0); fg.set([[hx - 6, hy + 8], [hx - 20 + sc * 4, hy + 24]]);
  } };
  parent.add(g); return api;
}

/* outline of a limb (finger, thumb): a stroke along an axis with a width at each point and a round tip */
function limb(ax, ws) {
  const L = [], R = [], n = ax.length;
  for (let i = 0; i < n; i++) { const a = ax[Math.max(0, i - 1)], b = ax[Math.min(n - 1, i + 1)]; let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l; L.push([ax[i][0] - ty * ws[i] / 2, ax[i][1] + tx * ws[i] / 2]); R.push([ax[i][0] + ty * ws[i] / 2, ax[i][1] - tx * ws[i] / 2]); }
  const e = ax[n - 1], p = ax[n - 2], ang = Math.atan2(e[1] - p[1], e[0] - p[0]), rr = ws[n - 1] / 2, tip = [];
  for (let k = 1; k < 10; k++) { const a = ang + Math.PI / 2 - (k / 10) * Math.PI; tip.push([e[0] + Math.cos(a) * rr, e[1] + Math.sin(a) * rr]); }
  return { side: L.concat(tip, R.reverse()), ax, ws };
}
const inPoly = (x, y, P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { if ((P[i][1] > y) !== (P[j][1] > y) && x < ((P[j][0] - P[i][0]) * (y - P[i][1])) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; } return c; };
/* an open right hand, palm towards us, fingers up (local coordinates, y up, about 520 tall) */
const HAND = (() => {
  const palm = spline([[-66, -300], [-98, -120], [-104, 30], [-60, 50], [0, 54], [60, 50], [102, 30], [96, -120], [66, -300]], 6, false);
  const F = { // fingers fanned like a real open hand, thumb far out
    index: limb([[-66, 40], [-92, 142], [-120, 232]], [46, 43, 38]),
    middle: limb([[-22, 48], [-30, 162], [-40, 266]], [48, 45, 40]),
    ring: limb([[24, 44], [42, 150], [64, 244]], [46, 43, 38]),
    little: limb([[64, 28], [96, 102], [128, 166]], [41, 37, 32]),
    thumb: limb([[-72, -134], [-140, -94], [-200, -36], [-236, 22]], [72, 58, 48, 42]),
  };
  const all = [palm, ...Object.values(F).map((f) => f.side)];
  return { palm, F, inside: (x, y) => all.some((P) => inPoly(x, y, P)) };
})();
function drawHand(parent) {
  const g = new THREE.Group(), SKIN = '#c98a5e', LINE = CHALK, DK = '#8a4f2f';
  poly(g, HAND.palm, SKIN); for (const f of Object.values(HAND.F)) poly(g, f.side, SKIN);
  // soft shading and a warm glow so it reads as lit by the stars
  glow(g, 0, -40, 520, '#ffb066', 0.22);
  const edge = (pts, w = 5, c = LINE, op = 0.95) => { const r = new Ribbon(g, { color: c, width: w, max: pts.length + 2, wob: 1.0, op }); r.set(pts); return r; };
  edge(spline([[-104, 30], [-98, -120], [-66, -300]], 6)); edge(spline([[102, 30], [96, -120], [66, -300]], 6));
  for (const k of ['index', 'middle', 'ring', 'little', 'thumb']) { const side = HAND.F[k].side; const n = side.length, h = Math.floor((n - 9) / 2); // left side + tip + right side, no base
    edge(side.slice(0, n)); }
  // nails
  for (const [k, w] of [['index', 30], ['middle', 32], ['ring', 30], ['little', 26], ['thumb', 34]]) { const s2 = HAND.F[k].side, n = s2.length, tipc = s2[Math.floor(n / 2)]; const a = s2[Math.floor(n / 2) - 5], b = s2[Math.floor(n / 2) + 5]; const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; const ang = Math.atan2(tipc[1] - my, tipc[0] - mx);
    inked(g, ell(mx + Math.cos(ang) * 4 - Math.cos(ang) * 6, my + Math.sin(ang) * 4 - Math.sin(ang) * 6, w * 0.3, w * 0.4, 14, 0, 6.28, ang + Math.PI / 2), '#f5dcc6', 0.95, '#f5dcc6', 2); }
  // knuckle creases on the fingers and the lines of the palm
  for (const k of ['index', 'middle', 'ring', 'little', 'thumb']) { const { ax, ws } = HAND.F[k]; for (const u of k === 'thumb' ? [0.62] : [0.42, 0.74]) { const i = Math.min(ax.length - 2, Math.floor(u * (ax.length - 1))), f = u * (ax.length - 1) - i; const cx = lerp(ax[i][0], ax[i + 1][0], f), cy = lerp(ax[i][1], ax[i + 1][1], f); const dx = ax[i + 1][0] - ax[i][0], dy = ax[i + 1][1] - ax[i][1], l = Math.hypot(dx, dy), nx = -dy / l, ny = dx / l, hw = ws[i] * 0.3;
    edge([[cx - nx * hw, cy - ny * hw], [cx + dx / l * 2, cy + dy / l * 2 - 2], [cx + nx * hw, cy + ny * hw]], 3, DK, 0.7); } }
  edge(spline([[-96, -10], [-40, -50], [30, -34], [92, -60]], 6), 4, DK, 0.75); edge(spline([[-92, -70], [-30, -100], [40, -94], [90, -120]], 6), 4, DK, 0.65); edge(spline([[-84, -100], [-70, -170], [-38, -230]], 6), 4, DK, 0.6);
  // sleeve of her kurta with a cuff, and a bangle
  const sl = poly(g, [[-70, -270], [70, -270], [112, -560], [-112, -560]], '#2a9d8f'); sl.position.z = 0; edge([[-70, -296], [-112, -560]], 5); edge([[70, -296], [112, -560]], 5); poly(g, [[-76, -270], [76, -270], [80, -318], [-80, -318]], '#f1eee4'); edge([[-76, -318], [76, -318]], 4, '#9a96ad', 0.8); edge([[-76, -270], [-80, -318], [80, -318], [76, -270]], 4); circle(g, 56, -294, 6, '#c9c4b0', 1);
  const bg = new Ribbon(g, { color: RED, width: 14, max: 30, wob: 0.8 }); bg.set(ell(0, -262, 72, 12, 24, Math.PI * 1.02, Math.PI * 1.98));
  const bg2 = new Ribbon(g, { color: '#ffd166', width: 8, max: 30, wob: 0.8 }); bg2.set(ell(0, -240, 68, 12, 24, Math.PI * 1.02, Math.PI * 1.98));
  parent.add(g); return g;
}

/* ---------- a DNA/RNA ladder drawn left to right (2D helix) ---------- */
function ladder(parent, color1, color2, add = true) {
  const a = new Ribbon(parent, { color: color1, width: 11, max: 220, wob: 0.8, taper: false }), b = new Ribbon(parent, { color: color2, width: 11, max: 220, wob: 0.8, taper: false });
  const ga = new Ribbon(parent, { color: color1, width: 30, max: 220, add: true, op: 0.18, taper: false }), gb = new Ribbon(parent, { color: color2, width: 30, max: 220, add: true, op: 0.18, taper: false });
  const rungs = new Quads(parent, CHALK, 60, 0.75);
  return {
    draw(x0, x1, y, amp, wl, ph, grow) { // grow 0..1 of the length
      const L = x1 - x0, n = Math.min(210, Math.max(2, Math.floor(L / 6))), A = [], B = [], segs = [];
      const m = Math.floor(n * clamp(grow));
      for (let i = 0; i <= m; i++) { const x = x0 + (L * i) / n, p = ((x - x0) / wl) * Math.PI * 2 + ph; A.push([x, y + Math.sin(p) * amp]); B.push([x, y - Math.sin(p) * amp]); }
      a.set(A, 1); b.set(B, 1); ga.set(A, 1); gb.set(B, 1);
      for (let i = 2; i < A.length - 1 && segs.length < 60; i += 4) segs.push([A[i][0], A[i][1], B[i][0], B[i][1]]);
      rungs.set(segs, 4);
    },
  };
}

/* ---------- scenes ---------- */
const scenes = []; // {id, s, e, g, update(t)}
function newScene(id, s, e) { const g = new THREE.Group(); scene.add(g); const o = { id, s, e, g, flights: [] }; scenes.push(o); return o; }
const bases = { A: '#ff7b6b', U: '#ffd166', C: '#5be3c8', G: '#a99bff' };
const flights = []; // orbs that rise to a constellation star: {i, t0, t1, from:[x,y]}

/* ===== scene 0: the known is a small lit patch; the unknown is a whole sky of questions ===== */
const S0 = newScene('sky', 0, TL.B + 3.4 + 0.3);
{
  const g = S0.g, r = rng(5);
  // the known: a small warm patch of ground with a few lit lamps
  glow(g, 0, -470, 760, '#E8A317', 0.28); glow(g, 0, -430, 420, '#ffb347', 0.35);
  const hill = spline([[-520, -960], [-520, -560], [-330, -470], [-120, -430], [120, -430], [330, -470], [520, -560], [520, -960]], 8);
  inked(g, hill, '#3a2158', 1, '#F4ECD6', 5);
  S0.sci = [
    { x: -285, sc: 0.95, ph: 0.0, opt: { skin: '#B9744A', hair: 'plait', hc: '#171126', under: '#2a9d8f', glasses: true, bindi: true } },
    { x: 20, sc: 1.08, ph: 1.7, opt: { skin: '#8d5a3b', hair: 'bun', hc: '#e9e6ef', under: '#9b2f5a', glasses: true } },
    { x: 300, sc: 0.92, ph: 3.1, opt: { skin: '#d9a273', hair: 'short', hc: '#171126', under: '#E8A317', glasses: true, beard: true } },
  ];
  S0.sci.forEach((c, i) => { c.f = scientist(g, c.opt); c.f.g.position.set(c.x, -500 + (i === 1 ? 24 : 0), 0); c.f.g.scale.setScalar(c.sc); c.q = qMark(g, '#ffe9b0', 8); c.q.userData.i = i; });
  // the unknown: a lot of question stars, lit one by one
  S0.qs = [];
  for (let i = 0; i < 46; i++) {
    const x = lerp(-470, 470, r()), y = lerp(-250, 760, Math.pow(r(), 0.8)); const sc = lerp(10, 26, r());
    const q = qMark(g, '#cfd8ff', 3 + sc * 0.12); q.position.set(x, y, 0); q.userData.t0 = 0.4 + r() * 2.9; q.userData.sc = sc; q.userData.gl = glow(g, x, y, sc * 5, '#8aa0ff', 0.5); q.userData.ph = r() * 9;
    S0.qs.push(q);
  }
  // the unit card: "What nobody knows yet" for DNA and RNA
  const card = new THREE.Group(); card.rotation.z = -0.035; g.add(card);
  const sh = textPlane(card, 860, 560, (x, w, h) => { x.filter = 'blur(20px)'; x.fillStyle = 'rgba(6,2,20,0.7)'; x.fillRect(50, 60, w - 100, h - 100); }); sh.position.set(8, -16, 0);
  textPlane(card, 780, 480, (x, w, h) => {
    x.fillStyle = PAPER; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(111,142,214,0.4)'; x.lineWidth = 2; for (let y = 60; y < h; y += 48) { x.beginPath(); x.moveTo(0, y); x.lineTo(w, y); x.stroke(); }
    x.strokeStyle = RED; x.lineWidth = 3; x.beginPath(); x.moveTo(64, 0); x.lineTo(64, h); x.stroke();
    x.strokeStyle = RED; x.lineWidth = 14; x.strokeRect(7, 7, w - 14, h - 14);
    x.fillStyle = INK; x.font = '400 78px "Rozha One"'; x.fillText('DNA and RNA', 104, 170);
    x.fillStyle = RED; x.font = '700 50px Mukta'; x.fillText('What nobody knows yet', 104, 262);
    x.fillStyle = SUN; for (let i = 0; i < 5; i++) { const cx = 126 + i * 74, cy = 360; x.beginPath(); for (let k = 0; k < 8; k++) { const a = (k * Math.PI) / 4 - Math.PI / 2, rr = k % 2 ? 7 : 26; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } x.closePath(); x.fill(); }
  });
  const tape = textPlane(card, 200, 54, (x, w, h) => { x.fillStyle = 'rgba(232,163,23,0.85)'; x.fillRect(0, 0, w, h); }); tape.position.set(0, 246, 0); tape.rotation.z = -0.05;
  S0.card = card; card.position.set(0, 230, 0);
  S0.update = (t) => {
    const T = NOW;
    S0.sci.forEach((c, i) => {
      const a = eob((t - 0.15 - i * 0.18) / 0.6); c.f.g.scale.setScalar(c.sc * clamp(a, 0, 1.05)); c.f.update(T, c.ph);
      const qa = sstep(0.9 + i * 0.5, 1.4 + i * 0.5, t) * (0.65 + 0.35 * Math.sin(T * 3 + c.ph)); const by = -500 + (i === 1 ? 24 : 0) + 440 * c.sc;
      c.q.position.set(c.x + 40, by + 28 + Math.sin(T * 2 + c.ph) * 8, 0); c.q.setS(30 * clamp(qa * 1.2, 0, 1) + 0.001, 1);
    });
    S0.qs.forEach((q) => {
      const u = eob((t - q.userData.t0) / 0.7); const a = t > q.userData.t0 ? 1 : 0;
      q.setS(q.userData.sc * 0.5 * clamp(u, 0, 1.1) + 0.001, 1); q.visible = a > 0; q.userData.gl.visible = a > 0;
      q.userData.gl.scale.setScalar(q.userData.sc * 5 * (0.8 + 0.2 * Math.sin(T * 2 + q.userData.ph)) * clamp(u, 0, 1));
      // when the unit card arrives the stars leave quietly behind it
      const dim = 1 - 0.78 * sstep(TL.B - 0.2, TL.B + 0.8, T); q.userData.r.material.userData.o = dim; q.userData.r2.material.userData.o = 0.22 * dim; q.userData.dot.material.userData.o = dim; q.userData.gl.material.userData.o = 0.5 * dim;
    });
    const ci = clamp((T - (TL.B + 0.1)) / 0.7); const ce = eob(ci);
    S0.card.visible = ci > 0; S0.card.scale.setScalar(0.4 + 0.6 * ce); S0.card.position.y = 230 + (1 - ce) * -80; S0.card.userData.o = 1;
    S0.card.traverse((o) => { if (o.material) o.material.userData.o = clamp(ci * 3); });
    // the card lights its five stars in the sky one by one as the voice says "unanswered questions"
  };
}

/* ===== scene q1: how did the first instructions for life begin? (RNA that copies itself: not made yet) ===== */
const Q = {}; TL.q.forEach((q) => { Q[q.id] = newScene(q.id, q.s, q.s + q.d); });
{
  const S = Q.q1, g = S.g, r = rng(21);
  // deep sea: water tint, light shafts from far above, a seabed with hot vents (one idea of where life began)
  textPlane(g, W, H, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(10,70,96,0.62)'); gr.addColorStop(0.55, 'rgba(6,34,62,0.78)'); gr.addColorStop(1, 'rgba(3,12,28,0.92)'); x.fillStyle = gr; x.fillRect(0, 0, w, h); });
  S.shafts = new Quads(g, '#9fe8ff', 6, 0.05, true);
  glow(g, -250, -330, 620, '#ff6a2a', 0.34); glow(g, 240, -360, 460, '#ff8a3d', 0.26);
  const chimney = (cx, topY, baseW, topW, hgt) => {
    inked(g, spline([[cx - baseW, -520], [cx - baseW * 0.8, topY - hgt * 0.4], [cx - topW, topY], [cx - topW * 0.5, topY + 16], [cx + topW * 0.5, topY + 10], [cx + topW, topY - 4], [cx + baseW * 0.85, topY - hgt * 0.45], [cx + baseW, -520]], 6, true), '#2a1a30', 1, '#8a6fa8', 4);
    const rg = new Ribbon(g, { color: '#5a3d58', width: 5, max: 12, wob: 1.2, op: 0.9 }); rg.set(spline([[cx - topW * 0.6, topY - 30], [cx - baseW * 0.4, topY - hgt * 0.5], [cx - baseW * 0.55, -480]], 5));
    glow(g, cx, topY + 10, 150, '#ffb347', 0.9); glow(g, cx, topY + 10, 60, '#fff2c4', 0.9);
  };
  inked(g, spline([[-540, -980], [-540, -430], [-420, -400], [-300, -440], [-120, -470], [60, -440], [220, -430], [380, -450], [540, -420], [540, -980]], 8), '#1d1230', 1, '#6a5a95', 3); // seabed
  chimney(-250, -230, 95, 42, 260); chimney(235, -300, 75, 34, 170);
  for (let i = 0; i < 7; i++) { const x = 40 + i * 22 + (i % 2) * 6, h2 = 50 + (i % 3) * 22; const tw = new Ribbon(g, { color: '#f4efe6', width: 11, max: 8, wob: 1.0 }); tw.set(spline([[x, -440], [x + 6 * (i % 2 ? 1 : -1), -440 + h2 * 0.5], [x + 3, -440 + h2]], 4)); circle(g, x + 3, -440 + h2, 7, RED, 1); } // tube worms
  S.plume = particles(g, 90, 18); S.snow = particles(g, 70, 7, 0.5); S.pr = rng(5);
  S.pseed = Array.from({ length: 90 }, () => ({ v: S.pr(), x: S.pr(), sp: lerp(0.12, 0.3, S.pr()), w: S.pr() * 6 }));
  S.sseed = Array.from({ length: 70 }, () => ({ x: lerp(-500, 500, S.pr()), y: lerp(-400, 800, S.pr()), sp: lerp(8, 24, S.pr()), w: S.pr() * 6 }));
  S.back = new Ribbon(g, { color: '#ffd166', width: 12, max: 120, wob: 1.2, taper: false }); S.backG = new Ribbon(g, { color: '#ffd166', width: 36, max: 120, add: true, op: 0.2, taper: false });
  S.copy = new Ribbon(g, { color: '#5be3c8', width: 12, max: 120, wob: 1.2, taper: false }); S.copyG = new Ribbon(g, { color: '#5be3c8', width: 36, max: 120, add: true, op: 0.2, taper: false });
  const names = ['A', 'U', 'C', 'G']; S.N = 14; S.seq = []; for (let i = 0; i < S.N; i++) S.seq.push(names[Math.floor(r() * 4)]);
  const comp = { A: 'U', U: 'A', C: 'G', G: 'C' };
  S.tb = []; S.fb = [];
  for (let i = 0; i < S.N; i++) {
    S.tb.push([circle(g, 0, 0, 19, bases[S.seq[i]], 1), glow(g, 0, 0, 70, bases[S.seq[i]], 0.5)]);
    const f = circle(g, 0, 0, 19, bases[comp[S.seq[i]]], 1); S.fb.push([f, glow(g, 0, 0, 70, bases[comp[S.seq[i]]], 0.5), r() * 6.28, lerp(-300, 300, r()), lerp(-250, -60, r())]);
  }
  S.stub = glow(g, 0, 0, 1, '#fff', 0);
  S.q = qMark(g); S.q.visible = false; S.qGlow = glow(g, 0, 0, 260, '#ffe9b0', 0.6);
  S.tag = paperTag(g, 'The first instructions for life', 920); S.tag.position.set(0, -560, 0);
  const sx = (i) => -338 + i * 52; S.ty = 270; S.cy = 150;
  S.update = (t) => {
    const T = NOW, tv = t; const sway = (x) => 12 * Math.sin(x * 0.02 + T * 1.1);
    S.shafts.set([[-380 + 30 * Math.sin(T * 0.3), 960, -140, -400], [-60, 960, 150 + 25 * Math.sin(T * 0.4), -420], [260, 960, 420, -380]].slice(0, 3), 70);
    S.pseed.forEach((d, i) => { const vent = i % 3 === 0 ? 1 : 0, cx = vent ? 235 : -250, top = vent ? -290 : -220; const u = (d.v + T * d.sp) % 1; const col = u < 0.5 ? [1, 0.62, 0.3] : [0.55, 0.85, 1];
      S.plume.pos[i * 3] = cx + Math.sin(T * 1.3 + d.w + u * 6) * (14 + u * 50) + (d.x - 0.5) * 24; S.plume.pos[i * 3 + 1] = top + u * 520; S.plume.pos[i * 3 + 2] = 0;
      const f = Math.sin(Math.PI * u) * 0.9; S.plume.col[i * 3] = col[0] * f; S.plume.col[i * 3 + 1] = col[1] * f; S.plume.col[i * 3 + 2] = col[2] * f; });
    S.sseed.forEach((d, i) => { const y = ((d.y - T * d.sp + 400) % 1200 + 1200) % 1200 - 400; S.snow.pos[i * 3] = d.x + Math.sin(T * 0.5 + d.w) * 14; S.snow.pos[i * 3 + 1] = y; S.snow.pos[i * 3 + 2] = 0; S.snow.col[i * 3] = 0.6; S.snow.col[i * 3 + 1] = 0.8; S.snow.col[i * 3 + 2] = 0.9; });
    for (const P of [S.plume, S.snow]) { P.g.attributes.position.needsUpdate = true; P.g.attributes.col.needsUpdate = true; }
    const draw = eo3((tv - 0.5) / 1.1);
    const tp = []; for (let i = 0; i <= 56; i++) { const x = -360 + (720 * i) / 56; tp.push([x, S.ty + sway(x)]); }
    S.back.set(tp, draw); S.backG.set(tp, draw);
    // attachments: the copy grows left to right, then stalls
    const att = (i) => 1.5 + i * 0.24; const maxK = 9; const stall = att(maxK) + 0.3; const fall = clamp((tv - 4.55) / 0.9);
    const cp = []; let have = 0;
    for (let i = 0; i < S.N; i++) {
      const x = sx(i), y0 = S.ty + sway(x), a = clamp((tv - 0.7 - i * 0.05) / 0.5);
      S.tb[i][0].position.set(x, y0 - 38, 0); S.tb[i][1].position.set(x, y0 - 38, 0); S.tb[i][0].scale.setScalar(clamp(a)); S.tb[i][1].scale.setScalar(70 * clamp(a));
      const fb = S.fb[i]; const fx = fb[3] + Math.sin(T * 0.8 + fb[2]) * 26, fy = fb[4] + Math.cos(T * 0.9 + fb[2]) * 20; let px = fx, py = fy, vis = tv > 0.6;
      if (i < maxK) { const k = clamp((tv - att(i)) / 0.7); const e = eio(k); const tx = x, ty = S.cy + sway(x) * 0.6 - 20; px = lerp(fx, tx, e); py = lerp(fy, ty, e); if (k >= 1) { have = i + 1; cp.push([x, ty + 38]); } }
      else { // the later ones hover near their slot, try and fail
        const k = tv - stall; const tx = x, ty = S.cy - 20 + sway(x) * 0.6; const tr = 0.5 + 0.5 * Math.sin(k * 3.2 + i); px = lerp(fx, tx, sstep(0, 1, tr) * 0.55 * sstep(stall - 0.4, stall + 0.4, tv)); py = lerp(fy, ty, tr * 0.5 * sstep(stall - 0.4, stall + 0.4, tv));
      }
      const al = vis ? (1 - fall) * clamp((tv - 0.6) / 0.5) : 0;
      fb[0].position.set(px, py, 0); fb[1].position.set(px, py, 0); fb[0].material.userData.o = al; fb[1].material.userData.o = 0.5 * al; fb[1].scale.setScalar(70);
      if (tv > 4.55) { // the copy lifts away as sparkles
        const up = eio((tv - 4.55) / 1.1); fb[0].position.y += up * 120; fb[1].position.y += up * 120;
      }
    }
    // copy backbone follows the attached bases
    const cpts = []; for (let i = 0; i < have; i++) { cpts.push([sx(i), S.cy + sway(sx(i)) * 0.6 - 20 + 0]); }
    S.copy.set(cpts, 1); S.copyG.set(cpts, 1); S.copy.mesh.material.userData.o = 1 - fall; S.copyG.mesh.material.userData.o = 0.2 * (1 - fall);
    // question mark forms where the copy fades, then flies to the sky
    const qa = sstep(4.6, 5.4, tv), fl = flights.find((f) => f.i === 0);
    S.q.visible = qa > 0 && tv < fl.t1 - S.s; S.qGlow.visible = S.q.visible;
    const fp = clamp((NOW - fl.t0) / (fl.t1 - fl.t0)); const pp = flightPos(fl, fp);
    S.q.position.set(pp[0], pp[1], 0); S.qGlow.position.set(pp[0], pp[1], 0); S.q.setS(lerp(48, 22, fp) * qa, 1); S.qGlow.scale.setScalar(lerp(260, 140, fp)); setO(S.qGlow, 0.6 * qa);
    // tag
    const ta = eo3((tv - 0.9) / 0.6); S.tag.position.y = -560 - (1 - ta) * 40; S.tag.traverse((o) => { if (o.material) o.material.userData.o = ta; });
  };
}

/* ===== scene q2: how does a cell decide, moment by moment, which genes to use? ===== */
{
  const S = Q.q2, g = S.g, r = rng(33);
  glow(g, 0, 170, 1000, '#0f8f86', 0.16);
  const cellPts = (k) => ell(0, 170, 345 + k, 330 + k, 64).map((p, i) => [p[0] + 14 * Math.sin(i * 0.7) * 0.0, p[1]]);
  poly(g, ell(0, 170, 345, 330, 64), '#143c55', 0.62); poly(g, ell(0, 170, 300, 285, 64), '#1a5668', 0.35);
  S.mem = new Ribbon(g, { color: '#5be3c8', width: 18, max: 80, closed: true, wob: 2.4 }); S.memG = new Ribbon(g, { color: '#5be3c8', width: 52, max: 80, closed: true, add: true, op: 0.2, wob: 2.4 });
  const decor = rng(4); for (let i = 0; i < 9; i++) { const a = decor() * 6.28, d = lerp(120, 280, decor()); const rr = new Ribbon(g, { color: '#9fe8de', width: 4, max: 20, op: 0.35, wob: 1.2 }); const cx = Math.cos(a) * d, cy = 170 + Math.sin(a) * d * 0.95; rr.set(ell(cx, cy, lerp(14, 30, decor()), lerp(8, 16, decor()), 14, 0, 6.28, decor() * 3)); }
  // two strings of genes (DNA as a string of lamps)
  S.lamps = []; const rows = [{ n: 8, y: 275, sag: 70, x: 255 }, { n: 7, y: 90, sag: 60, x: 235 }];
  let li = 0; rows.forEach((row) => {
    const cord = []; for (let i = 0; i <= 40; i++) { const u = i / 40, x = lerp(-row.x, row.x, u); cord.push([x, row.y - row.sag * Math.sin(u * Math.PI)]); }
    const cr = new Ribbon(g, { color: CHALK, width: 4, max: 44, op: 0.8, wob: 1.2 }); cr.set(cord);
    for (let i = 0; i < row.n; i++) { const u = (i + 0.5) / row.n, x = lerp(-row.x, row.x, u), y = row.y - row.sag * Math.sin(u * Math.PI) - 38;
      const hang = new Ribbon(g, { color: CHALK, width: 3, max: 6, op: 0.7, wob: 0.6 }); hang.set([[x, y + 38], [x, y + 18]]);
      const gl = glow(g, x, y - 2, 150, SUN, 0.0); const body = circle(g, x, y - 2, 20, '#4b5a86', 1); const ring = new Ribbon(g, { color: CHALK, width: 3.5, max: 30, closed: true, op: 0.9, wob: 0.8 }); ring.set(ell(x, y - 2, 20, 20, 22));
      const dot = glow(g, x, y, 26, '#ff6a5b', 0); S.lamps.push({ i: li++, x, y, gl, body, dot, ph: r(), per: lerp(1.0, 1.7, r()) }); }
  });
  S.q = qMark(g); S.qGlow = glow(g, 0, 0, 260, '#ffe9b0', 0.6);
  S.tag = paperTag(g, 'Which genes to use, moment by moment', 920); S.tag.position.set(0, -560, 0);
  const cOn = new THREE.Color(SUN), cOff = new THREE.Color('#4b5a86');
  S.update = (t) => {
    const breath = 1 + 0.012 * Math.sin(NOW * 1.6); const m = cellPts(0).map((p) => [p[0] * breath, 170 + (p[1] - 170) * breath]);
    const ra = eo3((t - 0.1) / 0.8); S.mem.set(m, ra); S.memG.set(m, ra);
    const t0 = 0.9; // the lamps switch on and off in changing patterns
    S.lamps.forEach((L) => {
      const tt = t - t0 + L.ph * L.per * 2; const k = Math.floor(tt / L.per), f = (tt - k * L.per) / L.per;
      const cur = hash(L.i, k) > 0.5 ? 1 : 0, prev = hash(L.i, k - 1) > 0.5 ? 1 : 0; const on = t < t0 ? 0 : lerp(prev, cur, sstep(0, 0.22, f));
      L.gl.material.userData.o = 0.85 * on; L.gl.scale.setScalar(120 + 70 * on); L.body.material.color.copy(cOff).lerp(cOn, on);
      // a little switch molecule flies in just before a lamp changes
      const nxtIn = (1 - f) * L.per; const nxt = hash(L.i, k + 1) > 0.5 ? 1 : 0; const flying = t > t0 && nxtIn < 0.6 && nxt !== cur;
      const e = flying ? eio(1 - nxtIn / 0.6) : 0; const sx = L.x > 0 ? 330 : -330, sy = 170 + (L.y - 170) * 0.2 + 150;
      L.dot.visible = flying; if (flying) { L.dot.position.set(lerp(sx, L.x, e), lerp(sy, L.y + 20, e), 0); setO(L.dot, 0.95); }
    });
    // "?" at the end, then to the sky
    const fl = flights.find((f) => f.i === 1), fp = clamp((NOW - fl.t0) / (fl.t1 - fl.t0)), pp = flightPos(fl, fp);
    const qa = sstep(5.0, 5.8, t); S.q.visible = qa > 0 && NOW < fl.t1; S.qGlow.visible = S.q.visible;
    S.q.position.set(pp[0], pp[1], 0); S.qGlow.position.set(pp[0], pp[1], 0); S.q.setS(lerp(46, 22, fp) * qa, 1); S.qGlow.scale.setScalar(lerp(260, 140, fp)); setO(S.qGlow, 0.6 * qa);
    const ta = eo3((t - 0.9) / 0.6); S.tag.position.y = -560 - (1 - ta) * 40; S.tag.traverse((o) => { if (o.material) o.material.userData.o = ta; });
  };
}

/* ===== scene q3: what does most of our DNA do? (one small lit stretch, the rest dim) ===== */
{
  const S = Q.q3, g = S.g, r = rng(47);
  const root = new THREE.Group(); g.add(root); root.rotation.z = -0.2; root.position.set(20, 90, 0);
  S.hA = new Ribbon(root, { color: '#6c7be0', width: 12, max: 260, wob: 1.0, taper: false }); S.hB = new Ribbon(root, { color: '#a773d8', width: 12, max: 260, wob: 1.0, taper: false });
  S.gA = new Ribbon(root, { color: '#6c7be0', width: 40, max: 260, add: true, op: 0.16, taper: false }); S.gB = new Ribbon(root, { color: '#a773d8', width: 40, max: 260, add: true, op: 0.16, taper: false });
  S.lit = new Ribbon(root, { color: '#ffd166', width: 15, max: 100, wob: 1.0, taper: false }); S.litB = new Ribbon(root, { color: '#ffd166', width: 15, max: 100, wob: 1.0, taper: false }); S.litG = new Ribbon(root, { color: '#ffb347', width: 56, max: 100, add: true, op: 0.4, taper: false }); S.litGB = new Ribbon(root, { color: '#ffb347', width: 56, max: 100, add: true, op: 0.4, taper: false });
  S.rungs = new Quads(root, '#cfd8ff', 90, 0.5); S.rungsL = new Quads(root, '#fff2c4', 40, 0.95);
  S.litGlow = glow(root, 0, 0, 420, '#ffcf70', 0.5);
  S.qs = []; for (let i = 0; i < 9; i++) { const q = qMark(root, '#cfd8ff', 6); q.userData = Object.assign(q.userData, { s: 90 + i * 190 + r() * 60, side: i % 2 ? 1 : -1, sz: 11 + r() * 10, ph: r() * 6 }); S.qs.push(q); }
  S.tag = paperTag(g, 'What most of our DNA does', 920); S.tag.position.set(0, -560, 0);
  S.q = qMark(g); S.qGlow = glow(g, 0, 0, 260, '#ffe9b0', 0.6);
  const PITCH = 230, AMP = 150, LIT = [380, 1900], LITW = 100;
  S.update = (t) => {
    const scroll = t * 62, ph0 = t * 0.9, y0 = -520 - scroll; const A = [], B = [], segs = [], sl = [], LA = [], LB = [];
    const fadeIn = eo3((t - 0.1) / 0.8);
    for (let s = 0; s <= 1480; s += 6) {
      const p = (s / PITCH) * Math.PI * 2 + ph0, y = y0 + s * 0 + s; // vertical strand
      const x = Math.sin(p) * AMP, z = Math.cos(p);
      if (y < -480 || y > 760) continue; A.push([x, y]); B.push([-x, y]);
    }
    S.hA.set(A, fadeIn); S.hB.set(B, fadeIn); S.gA.set(A, fadeIn); S.gB.set(B, fadeIn);
    // rungs, lit ones glow gold
    let lc = null;
    for (const c of LIT) { const sy = c - scroll * 0; }
    const rs = [], rl = []; const litS = (s) => LIT.some((c) => Math.abs(s - c) < LITW);
    for (let s = 0; s <= 2600; s += 26) {
      const y = y0 + s; if (y < -470 || y > 750) continue; const p = (s / PITCH) * Math.PI * 2 + ph0, x = Math.sin(p) * AMP; const seg = [-x * 0.96, y, x * 0.96, y];
      (litS(s) ? rl : rs).push(seg);
    }
    S.rungs.set(rs, 5); S.rungsL.set(rl, 7);
    // lit stretches: redraw their strands in gold
    const LAp = [], LBp = []; let lcenter = null;
    for (const c of LIT) { const pa = [], pb = []; for (let s = c - LITW; s <= c + LITW; s += 5) { const y = y0 + s; const p = (s / PITCH) * Math.PI * 2 + ph0, x = Math.sin(p) * AMP; if (y < -480 || y > 760) continue; pa.push([x, y]); pb.push([-x, y]); } if (pa.length > 2 && !lcenter) { lcenter = [0, y0 + c]; S.lit.set(pa); S.litB.set(pb); S.litG.set(pa); S.litGB.set(pb); } }
    if (!lcenter) { S.lit.set([]); S.litB.set([]); S.litG.set([]); S.litGB.set([]); }
    S.litGlow.visible = !!lcenter; if (lcenter) S.litGlow.position.set(0, lcenter[1], 0);
    S.qs.forEach((q) => { const y = y0 + q.userData.s; const vis = y > -420 && y < 700; q.visible = vis; if (vis) { const a = 0.5 + 0.5 * Math.sin(t * 1.4 + q.userData.ph); q.position.set(q.userData.side * 300, y, 0); q.setS(q.userData.sz, 1); q.traverse((o) => { if (o.material) o.material.userData.o = (o.material.userData.base ?? 0.8) * 0; }); q.userData.r.material.userData.o = 0.4 + 0.5 * a; q.userData.r2.material.userData.o = 0.12 * a; q.userData.dot.material.userData.o = 0.4 + 0.5 * a; } });
    const fl = flights.find((f) => f.i === 2), fp = clamp((NOW - fl.t0) / (fl.t1 - fl.t0)), pp = flightPos(fl, fp);
    const qa = sstep(3.9, 4.6, t); S.q.visible = qa > 0 && NOW < fl.t1; S.qGlow.visible = S.q.visible;
    S.q.position.set(pp[0], pp[1], 0); S.qGlow.position.set(pp[0], pp[1], 0); S.q.setS(lerp(46, 22, fp) * qa, 1); S.qGlow.scale.setScalar(lerp(260, 140, fp)); setO(S.qGlow, 0.6 * qa);
    const ta = eo3((t - 0.9) / 0.6); S.tag.position.y = -560 - (1 - ta) * 40; S.tag.traverse((o) => { if (o.material) o.material.userData.o = ta; });
  };
}

/* ===== scene q4: why do some plants, such as onions, have far more DNA than people? ===== */
{
  const S = Q.q4, g = S.g;
  glow(g, -300, 360, 560, '#5be3c8', 0.1); glow(g, -300, -60, 560, '#d460a0', 0.1);
  S.girl = girlFront(g); S.girl.position.set(-300, 120, 0); S.girl.scale.setScalar(1.2);
  S.onion = onion(g); S.onion.position.set(-300, -300, 0); S.onion.scale.setScalar(1.1);
  S.l1 = ladder(g, '#7bd3ff', '#ffb0d6'); S.l2 = ladder(g, '#ffd166', '#b7f07a');
  S.q = qMark(g); S.qGlow = glow(g, 0, 0, 260, '#ffe9b0', 0.6);
  S.tag = paperTag(g, 'Why onions have more DNA than people', 920); S.tag.position.set(0, -560, 0);
  S.update = (t) => {
    const a = eob((t - 0.5) / 0.7);
    S.girl.scale.setScalar(1.2 * clamp(a, 0, 1.05)); S.onion.scale.setScalar(1.1 * clamp(eob((t - 0.8) / 0.7), 0, 1.05));
    S.girl.position.y = 120 + Math.sin(NOW * 1.3) * 3;
    const g0 = 2.6, speed = 170; // both strands unwind at the same speed: the onion's goes on and on
    const lg = Math.max(0, (t - g0) * speed);
    const L1 = 300, L2 = 760; S.l1.draw(-110, -110 + L1, 370, 44, 80, NOW * 1.5, clamp(lg / L1)); S.l2.draw(-110, -110 + L2, -270, 50, 80, NOW * 1.5, clamp(lg / L2));
    const fl = flights.find((f) => f.i === 3), fp = clamp((NOW - fl.t0) / (fl.t1 - fl.t0)), pp = flightPos(fl, fp);
    const qa = sstep(6.2, 6.9, t); S.q.visible = qa > 0 && NOW < fl.t1; S.qGlow.visible = S.q.visible;
    S.q.position.set(pp[0], pp[1], 0); S.qGlow.position.set(pp[0], pp[1], 0); S.q.setS(lerp(46, 22, fp) * qa, 1); S.qGlow.scale.setScalar(lerp(260, 140, fp)); setO(S.qGlow, 0.6 * qa);
    const ta = eo3((t - 1.0) / 0.6); S.tag.position.y = -560 - (1 - ta) * 40; S.tag.traverse((o) => { if (o.material) o.material.userData.o = ta; });
  };
}

/* ===== scene q5: how does a body follow DNA to grow the right shape? cells find a leaf in threes, then a hand ===== */
{
  const S = Q.q5, g = S.g, r = rng(61), N = 1500; const C = [0, 180];
  const swirl = [], leaf = [], hand = [];
  for (let i = 0; i < N; i++) { const a = r() * 6.28 * 2.2, d = Math.pow(r(), 0.7) * 430; swirl.push([C[0] + Math.cos(a + d * 0.012) * d, C[1] + Math.sin(a + d * 0.012) * d * 0.9]); }
  const inEll = (cx, cy, rx, ry, rot) => { const u = Math.sqrt(r()), a = r() * 6.28; const x = Math.cos(a) * rx * u, y = Math.sin(a) * ry * u; return [cx + x * Math.cos(rot) - y * Math.sin(rot), cy + x * Math.sin(rot) + y * Math.cos(rot)]; };
  const dirs = [Math.PI / 2, Math.PI / 2 + 2.1, Math.PI / 2 - 2.1];
  for (let i = 0; i < N; i++) {
    const k = i % 9; if (k < 8) { const d = dirs[k % 3]; leaf.push(inEll(C[0] + Math.cos(d) * 165, C[1] + 60 + Math.sin(d) * 165, 105, 165, d - Math.PI / 2)); }
    else { const y = lerp(C[1] + 60, C[1] - 250, r()); leaf.push([C[0] + (r() - 0.5) * 14, y]); }
  }
  const HX = 10, HY = 300; // where the hand sits
  for (let i = 0; i < N; i++) { let x, y, tries = 0; do { x = lerp(-250, 250, r()); y = lerp(-270, 290, r()); } while (!HAND.inside(x, y) && ++tries < 400); hand.push([HX + x, HY + y]); }
  S.P = particles(g, N, 15); S.swirl = swirl; S.leaf = leaf; S.hand = hand; S.delay = swirl.map(() => r() * 0.5); S.curl = swirl.map(() => (r() - 0.5) * 2);
  S.cols = { s: new THREE.Color('#9fb4ff'), l: new THREE.Color('#7bd36a'), h: new THREE.Color('#ffb066') };
  S.q = qMark(g); S.qGlow = glow(g, 0, 0, 260, '#ffe9b0', 0.6);
  S.handG = drawHand(g); S.handG.position.set(HX, HY, 0); S.handMats = []; S.handG.traverse((o) => { if (o.material) S.handMats.push([o.material, o.material.userData.o === undefined ? o.material.opacity : o.material.userData.o]); });
  S.tag = paperTag(g, 'A leaf in threes, a hand with five fingers', 920); S.tag.position.set(0, -560, 0);
  S.t = { leaf0: 3.9, leaf1: 5.2, hand0: 6.2, hand1: 7.4 };
  S.update = (t) => {
    const T = S.t, P = S.P, c = new THREE.Color(), tmp = new THREE.Color();
    for (let i = 0; i < N; i++) {
      const d = S.delay[i]; const e1 = eio((t - T.leaf0 - d * 0.8) / (T.leaf1 - T.leaf0)), e2 = eio((t - T.hand0 - d * 0.8) / (T.hand1 - T.hand0));
      const sw = S.swirl[i], rot = NOW * 0.12; const sx = sw[0] * Math.cos(rot) - (sw[1] - C[1]) * Math.sin(rot), sy = C[1] + sw[0] * Math.sin(rot) + (sw[1] - C[1]) * Math.cos(rot);
      let x = lerp(sx, S.leaf[i][0], e1), y = lerp(sy, S.leaf[i][1], e1); const lift1 = Math.sin(Math.PI * clamp(e1)) * 60 * S.curl[i];
      x += lift1; y -= lift1 * 0.5; x = lerp(x, S.hand[i][0], e2); y = lerp(y, S.hand[i][1], e2); const lift2 = Math.sin(Math.PI * clamp(e2)) * 60 * S.curl[i]; x += lift2; y += lift2 * 0.4;
      const bob = 3 * Math.sin(NOW * 2 + i);
      const born = clamp((t - 0.3 - S.delay[i] * 2) / 0.6); const sc = Math.pow(born, 0.5);
      P.pos[i * 3] = lerp(C[0], x, sc) + bob; P.pos[i * 3 + 1] = lerp(C[1], y, sc) + bob * 0.6; P.pos[i * 3 + 2] = 0;
      tmp.copy(S.cols.s).lerp(S.cols.l, sstep(0, 1, e1)).lerp(S.cols.h, sstep(0, 1, e2)); const br = 0.55 + 0.45 * Math.sin(NOW * 1.3 + i * 0.37);
      P.col[i * 3] = tmp.r * br; P.col[i * 3 + 1] = tmp.g * br; P.col[i * 3 + 2] = tmp.b * br;
    }
    P.g.attributes.position.needsUpdate = true; P.g.attributes.col.needsUpdate = true;
    const fl = flights.find((f) => f.i === 4), fp = clamp((NOW - fl.t0) / (fl.t1 - fl.t0)), pp = flightPos(fl, fp);
    const qa = sstep(8.6, 9.3, t); S.q.visible = qa > 0 && NOW < fl.t1; S.qGlow.visible = S.q.visible; const ha = sstep(S.t.hand1 - 0.1, S.t.hand1 + 0.9, t); S.handMats.forEach(([m, o]) => { m.userData.o = o * ha; }); P.m.userData.o = 1 - 0.5 * ha - 0.3 * qa;
    S.q.position.set(pp[0], pp[1], 0); S.qGlow.position.set(pp[0], pp[1], 0); S.q.setS(lerp(50, 22, fp) * qa, 1); S.qGlow.scale.setScalar(lerp(260, 140, fp)); setO(S.qGlow, 0.6 * qa);
    const ta = eo3((t - 1.0) / 0.6); S.tag.position.y = -560 - (1 - ta) * 40; S.tag.traverse((o) => { if (o.material) o.material.userData.o = ta; });
  };
}

/* flights of the five "?" up to the constellation */
const flightPos = (f, p) => { const e = eio(p), x = lerp(f.from[0], CP[f.i][0], e), y = lerp(f.from[1], CP[f.i][1], e); const lift = Math.sin(Math.PI * e) * 120 * (f.i % 2 ? -1 : 1); return [x + lift, y]; };
const fromQ = [[0, 200], [0, 620], [0, 560], [0, 360], [0, 420]];
TL.q.forEach((q, i) => { flights.push({ i, t0: q.s + q.d - 1.35, t1: q.s + q.d - 0.15, from: fromQ[i] }); });
{ // end of q1 uses the copy position for its question
}

/* ===== final scene: she looks up at the questions; the first answer might be hers ===== */
const SE = newScene('end', TL.C - 0.6, TL.END + 0.2);
{
  const g = SE.g;
  glow(g, 0, -560, 1100, '#6b2f5b', 0.35);
  // rooftops of an Indian town: water tanks, a terrace wall
  inked(g, spline([[-540, -960], [-540, -600], [-420, -590], [-300, -600], [-300, -520], [-180, -520], [-180, -600], [-40, -610], [-40, -960]], 4), '#1b1030', 1, '#6a5a95', 3);
  inked(g, [[-260, -520], [-250, -470], [-220, -440], [-210, -520]], '#241540', 1, '#6a5a95', 3);
  inked(g, spline([[-40, -960], [-40, -610], [120, -615], [220, -640], [540, -640], [540, -960]], 4), '#241540', 1, '#6a5a95', 3);
  inked(g, [[360, -640], [360, -560], [470, -560], [470, -640]], '#1b1030', 1, '#6a5a95', 3);
  SE.girl = girlBack(g); SE.girl.position.set(60, -620, 0); SE.girl.scale.setScalar(1.35);
  // her arm reaching to the sky: sleeve, forearm, bangles, an open hand with a finger pointing
  SE.sleeve = new Ribbon(g, { color: '#2a9d8f', width: 40, max: 12, wob: 0.8, taper: false }); SE.fore = new Ribbon(g, { color: '#B9744A', width: 24, max: 12, wob: 0.8, taper: false });
  SE.cuff = new Ribbon(g, { color: CHALK, width: 3, max: 4, wob: 0.5 });
  SE.hand = circle(g, 0, 0, 17, '#B9744A', 1); SE.fing = new Ribbon(g, { color: '#B9744A', width: 11, max: 8, wob: 0.6 }); SE.bang = [circle(g, 0, 0, 7, RED, 1), circle(g, 0, 0, 7, '#ffd166', 1)];
  SE.note = glow(g, -10, -540, 220, '#ffe9b0', 0.4);
  SE.big = glow(g, 0, 0, 1, '#fff', 0, starTex); SE.big2 = glow(g, 0, 0, 1, '#ffd166', 0, glowTex);
  SE.update = (t) => {
    const T = NOW, up = eo3((T - (TL.C + 0.2)) / 1.3); // she lifts her arm while the voice says "Maybe your child..."
    const sx = 146, sy = -372, ex = lerp(215, 262, up), ey = lerp(-380, -300, up), wx = lerp(250, 292, up), wy = lerp(-420, -178, up);
    SE.sleeve.set([[sx, sy], [lerp(sx, ex, 0.5) + 6, lerp(sy, ey, 0.5)], [ex, ey]]); SE.fore.set([[ex, ey], [lerp(ex, wx, 0.5) + 4, lerp(ey, wy, 0.5)], [wx, wy]]);
    const dx = wx - ex, dy = wy - ey, dl = Math.hypot(dx, dy) || 1, ux = dx / dl, uy = dy / dl;
    SE.hand.position.set(wx + ux * 14, wy + uy * 14, 0); SE.fing.set([[wx + ux * 20, wy + uy * 20], [wx + ux * 44 + 3, wy + uy * 44]]);
    SE.bang[0].position.set(wx - ux * 4 - 8, wy - uy * 4, 0); SE.bang[1].position.set(wx - ux * 4 + 8, wy - uy * 4 + 2, 0);
    setO({ material: SE.note.material }, 0.35 + 0.15 * Math.sin(T * 2));
    // the third star in the sky grows bright at "find the answer"
    const k = sstep(TL.C + 1.6, TL.C + 2.6, T); const p = CP[2];
    SE.big.position.set(p[0], p[1], 0); SE.big2.position.set(p[0], p[1], 0); SE.big.scale.setScalar(120 + 360 * k + 24 * Math.sin(T * 3) * k); SE.big2.scale.setScalar(160 + 520 * k);
    setO(SE.big, 0.95 * k); setO(SE.big2, 0.5 * k);
  };
}

/* ---------- the constellation of five question stars (always on top of the pictures) ---------- */
const OV = new THREE.Group(); scene.add(OV);
const consStar = CP.map((p, i) => ({ s: glow(OV, p[0], p[1], 1, '#ffe9b0', 0, starTex), h: glow(OV, p[0], p[1], 1, '#ffcf70', 0), ghost: glow(OV, p[0], p[1], 26, '#8aa0ff', 0.5), line: new Ribbon(OV, { color: '#cfd8ff', width: 3.5, max: 20, op: 0.55, wob: 0.9 }) }));
const litAt = (i) => flights.find((f) => f.i === i).t1;
function updateConstellation() {
  const T = NOW;
  consStar.forEach((c, i) => {
    const k = clamp((T - litAt(i)) / 0.6), pop = eob(k), p = CP[i];
    const sz = lerp(0.001, 150, clamp(pop, 0, 1.15)) * (1 + 0.06 * Math.sin(T * 2.2 + i)); c.s.scale.setScalar(sz); setO(c.s, k > 0 ? 1 : 0); c.h.scale.setScalar(lerp(1, 300, pop)); setO(c.h, 0.5 * k);
    const ga = clamp((T - (TL.B + 0.6 + i * 0.35)) / 0.6); setO(c.ghost, 0.5 * ga * (1 - k) * (0.6 + 0.4 * Math.sin(T * 2 + i)));
    if (i > 0) { const pa = CP[i - 1], rr = clamp((T - litAt(i)) / 0.8); c.line.set([[pa[0] + 20, pa[1] - 4], [(pa[0] + p[0]) / 2, (pa[1] + p[1]) / 2 + 8], [p[0] - 20, p[1] + 4]], rr); }
  });
}

/* ---------- outro text ---------- */
const OUTRO = new THREE.Group(); scene.add(OUTRO);
{
  const t = textPlane(OUTRO, 900, 260, (x, w, h) => {
    x.textAlign = 'center'; x.fillStyle = CHALK; x.font = '400 92px "Rozha One"'; x.fillText('DeepKids Gurukul', w / 2, 100);
    x.fillStyle = '#ffd166'; x.font = '700 58px Mukta'; x.fillText('app.deepkids.in', w / 2, 200);
  }); t.position.set(0, 330, 0); OUTRO.userData.t = t;
}

/* ---------- frame: bold red hand-drawn border (like the SCI cards), grain and vignette ---------- */
const FRAME = new THREE.Group(); scene.add(FRAME);
{
  const ins = 26, rad = 70, pts = []; const hw = W / 2 - ins, hh = H / 2 - ins;
  const corner = (cx, cy, a0) => { for (let i = 0; i <= 10; i++) { const a = a0 + (i / 10) * Math.PI / 2; pts.push([cx + Math.cos(a) * rad, cy + Math.sin(a) * rad]); } };
  corner(hw - rad, hh - rad, 0); corner(-hw + rad, hh - rad, Math.PI / 2); corner(-hw + rad, -hh + rad, Math.PI); corner(hw - rad, -hh + rad, Math.PI * 1.5);
  // densify straight runs so the wobble shows
  const dense = []; for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; const n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / 30)); for (let k = 0; k < n; k++) dense.push([lerp(a[0], b[0], k / n), lerp(a[1], b[1], k / n)]); }
  FRAME.red = new Ribbon(FRAME, { color: RED, width: 20, max: dense.length + 4, closed: true, wob: 2.2 }); FRAME.red.set(dense);
  FRAME.line = new Ribbon(FRAME, { color: '#ffb199', width: 3, max: dense.length + 4, closed: true, wob: 2.2, op: 0.6, seed: 9 }); FRAME.line.set(dense.map((p) => [p[0] * 0.992, p[1] * 0.994]));
  const tex = canvasTex(512, 512, (x, w, h) => { const d = x.createImageData(w, h); for (let i = 0; i < w * h; i++) { const v = Math.random(); const a = v < 0.5 ? 0 : Math.pow(Math.random(), 3) * 70; const c = Math.random() < 0.5 ? 255 : 20; d.data[i * 4] = c; d.data[i * 4 + 1] = c; d.data[i * 4 + 2] = c; d.data[i * 4 + 3] = a; } x.putImageData(d, 0, 0); });
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(W / 512, H / 512);
  FRAME.grain = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.22, depthTest: false, depthWrite: false })); FRAME.grain.material.userData.o = 0.22; FRAME.grain.renderOrder = ORDER++; FRAME.add(FRAME.grain);
  const vg = textPlane(FRAME, W, H, (x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, h * 0.28, w / 2, h / 2, h * 0.68); g.addColorStop(0, 'rgba(8,3,22,0)'); g.addColorStop(1, 'rgba(8,3,22,0.7)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
}
// the frame's red + a dark outer margin so it reads like a card
const OUT = textPlane(FRAME, W, H, (x, w, h) => { x.fillStyle = '#0c0620'; x.fillRect(0, 0, w, h); x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.roundRect(30, 30, w - 60, h - 60, 66); x.fill(); }); OUT.renderOrder = ORDER++;

/* ---------- applying fades and drawing a frame at time T ---------- */
function applyFade(group, a) {
  group.traverse((o) => {
    if (!o.material) return;
    const ms = Array.isArray(o.material) ? o.material : [o.material];
    for (const m of ms) { if (m.userData.o === undefined) m.userData.o = m.opacity; const v = m.userData.o * a; if (m.uniforms && m.uniforms.uA) m.uniforms.uA.value = v; else m.opacity = v; }
  });
}
function renderAt(T) {
  NOW = T; BOIL = Math.floor(T * 8); bgMat.uniforms.uT.value = T; starMat.uniforms.uT.value = T;
  for (const s of scenes) {
    const on = T >= s.s - 0.001 && T <= s.e + 0.001; s.g.visible = on; if (!on) continue;
    const t = T - s.s; if (s.update) s.update(t);
    const fi = sstep(0, 0.5, t), fo = 1 - sstep(s.e - 0.55, s.e, T); applyFade(s.g, s.id === 'end' ? fi : Math.min(fi, s.id === 'sky' ? 1 : fo) * 1);
  }
  updateConstellation();
  // outro: the card text comes up as the voice says the address
  const oa = sstep(TL.D + 0.3, TL.D + 1.0, T); OUTRO.visible = oa > 0; applyFade(OUTRO, oa);
  const endDim = 1 - 0.0; applyFade(OV, 1); applyFade(FRAME, 1);
  renderer.render(scene, camera);
}
window.renderAt = renderAt; window.TL = TL;
