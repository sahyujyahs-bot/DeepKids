// Puppet rig for mom (front view) from the Gemini parts sheet. Origin = hip centre; y up is negative.
const MP = 'art/parts/mom/';
const SZ = { torso_body: [511, 453], head: [430, 410], uarm1: [124, 316], farm1: [136, 431], uarm2: [137, 288], farm2: [125, 407], leg2: [136, 579], hand_relax1: [147, 195], hand_relax2: [148, 193], hand_open1: [281, 363], hand_open2: [283, 363] };
const AS = 0.8;
const ARM = { L: { up: 'uarm1', fa: 'farm1', sh: [102, 92], lu: 236, lf: 350, upv: [62, 36], fav: [68, 34] }, R: { up: 'uarm2', fa: 'farm2', sh: [409, 92], lu: 210, lf: 330, upv: [68, 36], fav: [62, 34] } };
// hand pivots (wrist) and the direction the fingers point by default
const HAND = { relax1: { img: 'hand_relax1', piv: [74, 14], dir: 90 }, relax2: { img: 'hand_relax2', piv: [74, 14], dir: 90 }, open1: { img: 'hand_open1', piv: [140, 330], dir: -90 }, open2: { img: 'hand_open2', piv: [141, 330], dir: -90 } };
const deg = (r) => (r * 180) / Math.PI;
function ik2(S, T, L1, L2, bendSign) {
  const dx = T[0] - S[0], dy = T[1] - S[1]; let d = Math.hypot(dx, dy) || 1; const c = Math.min(d, (L1 + L2) * 0.998), ux = dx / d, uy = dy / d;
  const a = (L1 * L1 - L2 * L2 + c * c) / (2 * c), h = Math.sqrt(Math.max(0, L1 * L1 - a * a));
  const px = S[0] + ux * a, py = S[1] + uy * a, e1 = [px - uy * h, py + ux * h], e2 = [px + uy * h, py - ux * h];
  const el = bendSign * (e1[0] - e2[0]) > 0 ? e1 : e2;     // elbow bends outward
  return { el, wr: [S[0] + ux * c, S[1] + uy * c] };
}
const img = (name, x, y, w, h, pivx, pivy, rot = 0, flip = false) => `<g transform="translate(${x} ${y}) rotate(${rot}) ${flip ? 'scale(-1 1)' : ''}"><image href="${MP}${name}.png" x="${-pivx}" y="${-pivy}" width="${w}" height="${h}"/></g>`;
// pose: {head:'neutral'|'asleep'|'laugh'|'amazed'|'surprised', tilt, L:{wr:[x,y], hand:'relax1'|'open1'}, R:{...}, lean}
function momRig(p) {
  const [tw, th] = SZ.torso_body, tx = -tw / 2, ty = -th;
  let s = '';
  // legs (the same front leg, mirrored)
  s += img('leg2', -58, -40, 136, 579, 68, 0) + img('leg2', 58, -40, 136, 579, 68, 0, 0, true);
  const sway = p.lean || 0;
  let up = `<image href="${MP}torso_body.png" x="${tx}" y="${ty}" width="${tw}" height="${th}"/>`;
  // arms
  const arms = ['L', 'R'].map((k) => {
    const A = ARM[k], a = p[k]; if (!a) return '';
    const S = [tx + A.sh[0], ty + A.sh[1]], T = a.wr, bs = k === 'L' ? -1 : 1;
    const { el, wr } = ik2(S, T, A.lu * AS, A.lf * AS, bs);
    const r1 = deg(Math.atan2(el[1] - S[1], el[0] - S[0])) - 90, r2 = deg(Math.atan2(wr[1] - el[1], wr[0] - el[0])) - 90;
    const hk = HAND[a.hand || 'relax1'], hd = deg(Math.atan2(wr[1] - el[1], wr[0] - el[0])), hr = hd - hk.dir;
    return img(A.up, S[0], S[1], SZ[A.up][0] * AS, SZ[A.up][1] * AS, A.upv[0] * AS, A.upv[1] * AS, r1) + img(A.fa, el[0], el[1], SZ[A.fa][0] * AS, SZ[A.fa][1] * AS, A.fav[0] * AS, A.fav[1] * AS, r2) + `<g transform="translate(${wr[0]} ${wr[1]}) rotate(${hr}) scale(${(a.hs || 0.5) * AS / 0.8})"><image href="${MP}${hk.img}.png" x="${-hk.piv[0]}" y="${-hk.piv[1]}" width="${SZ[hk.img][0]}" height="${SZ[hk.img][1]}"/></g>`;
  });
  s += `<g transform="rotate(${sway} 0 0)">` + up + arms.join('') + img('head_' + (p.head || 'neutral'), 0, ty + 70, 430, 410, 215, 410, p.tilt || 0) + `</g>`;
  return s;
}
