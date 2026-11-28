// shared easing helpers
const ez = (x) => x * x * (3 - 2 * x), cl = (x) => Math.min(1, Math.max(0, x)), sm = (a, b, x) => ez(cl((x - a) / (b - a))), mix = (a, b, k) => a + (b - a) * k;
const lp2 = (p, q, k) => [mix(p[0], q[0], k), mix(p[1], q[1], k)];
