// Scales for Chapter 2: expanding, factoring, mental squares, linear equations.  Each maker returns { q: TeX, a: answer, show?: text }.
const rand = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), pick = l => l[Math.floor(Math.random() * l.length)];
const sup = s => s.replace(/\^2/g, '²').replace(/\^3/g, '³');
// 1x^2 reads as x^2; the answer string is what the checker parses, the shown one is for people
const poly = (...cs) => { const names = cs.length === 3 ? ['x^2', 'x', ''] : ['x^3', 'x^2', 'x', '']; return cs.map((c, i) => c === 0 ? '' : (c === 1 && names[i] ? '' : c) + names[i]).filter(Boolean).join('+'); };
const ans = (...cs) => ({ a: poly(...cs), show: sup(poly(...cs)) });
export default [
  () => { const p = rand(1, 9), q = rand(1, 9); return { q: `(x+${p})(x+${q}) = \\ ?`, ...ans(1, p + q, p * q) }; },
  () => { const m = rand(1, 3), n = rand(1, 3), p = rand(1, 6), q = rand(1, 6); return { q: `(${m === 1 ? '' : m}x+${p})(${n === 1 ? '' : n}x+${q}) = \\ ?`, ...ans(m * n, m * q + n * p, p * q) }; },
  () => { const p = rand(2, 4), q = rand(1, 7); return { q: `(${p}x+${q})^2 = \\ ?`, ...ans(p * p, 2 * p * q, q * q) }; },
  () => { const p = rand(1, 3), q = rand(1, 4), r = rand(1, 4); return { q: `(x+${p})(x+${q})(x+${r}) = \\ ?`, ...(() => { const s = poly(1, p + q + r, p * q + p * r + q * r, p * q * r); return { a: s, show: sup(s) }; })() }; },
  () => { const p = rand(1, 9), q = rand(1, 9); return { q: `x^2+${p + q}x+${p * q} = (x+${p})\\cdot\\ ?`, a: `x+${q}` }; },
  () => { const p = rand(2, 9); return { q: `x^2-${p * p} = (x+${p})\\cdot\\ ?\\qquad(x\\ge${p})`, a: `x-${p}` }; },
  () => { const n = pick([20, 30, 40, 50, 100, 200, 1000]), k = rand(1, 9); return { q: `${n - k}\\times${n + k} = \\ ?`, a: String(n * n - k * k) }; },
  () => { const m = rand(25, 80), k = rand(1, 12); return { q: `${m + k}^2-${m - k}^2 = \\ ?`, a: String(4 * m * k) }; },
  () => { const n = pick([10, 20, 30, 40, 50, 60, 100]), k = rand(1, 3); return { q: `${n + k}^2 = \\ ?`, a: String((n + k) ** 2) }; },
  () => { const x = rand(1, 12), c = rand(1, 4), a = c + rand(1, 4), b = rand(1, 15), d = b + (a - c) * x; return { q: `${a}x+${b} = ${c}x+${d}\\qquad x = \\ ?`, a: String(x) }; },
  () => { const x = rand(1, 15), m = rand(2, 6), p = rand(1, 9); return { q: `${m}(x+${p}) = ${m * (x + p)}\\qquad x = \\ ?`, a: String(x) }; },
  () => { const m = rand(2, 6), t = rand(2, 9); return { q: `\\text{Think of a number. Times ${m}, add ${m * t}, divide by ${m}, take away your number. You hold } \\ ?`, a: String(t) }; },
];
