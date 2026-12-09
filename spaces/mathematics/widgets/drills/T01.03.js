// Scales for the chapter on new numbers: signed arithmetic, fractions, equations and inequalities with fraction answers, algebraic fractions.
const rand = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const nz = (a, b) => { let n; do n = rand(a, b); while (n === 0); return n; };
const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a));
const frac = (p, q) => { if (q < 0) { p = -p; q = -q; } const g = gcd(p, q) || 1; p /= g; q /= g; return q === 1 ? `${p}` : `${p}/${q}`; };
const tx = (p, q) => { if (q < 0) { p = -p; q = -q; } const g = gcd(p, q) || 1; p /= g; q /= g; return q === 1 ? `${p}` : p < 0 ? `-\\frac{${-p}}{${q}}` : `\\frac{${p}}{${q}}`; };
const tp = (p, q) => (p * q < 0 ? `\\left(${tx(p, q)}\\right)` : tx(p, q));
const wrap = n => (n < 0 ? `(${n})` : `${n}`);
const lin = (k, c) => `${k === 1 ? '' : k === -1 ? '-' : k}x${c === 0 ? '' : c < 0 ? c : '+' + c}`;
const bound = (p, q) => frac(p, q);
const distinctDen = () => { const b = rand(2, 9); let d; do d = rand(2, 9); while (d === b); return [b, d]; };

export default [
  // signed arithmetic
  () => { const a = nz(-9, 9), b = nz(-9, 9), c = nz(-9, 9), d = nz(2, 9); return { q: `${wrap(a)}\\cdot${wrap(b)}-${c}\\cdot${wrap(-d)}`, a: String(a * b + c * d) }; },
  () => { const a = rand(-15, 15), b = nz(-12, 12), c = nz(-12, 12); return { q: `${a}-${wrap(b)}+${wrap(c)}`, a: String(a - b + c) }; },
  () => { const a = nz(-6, 6), b = nz(-6, 6), c = nz(-6, 6); return { q: `${wrap(a)}\\bigl(${b}-${wrap(c)}\\bigr)`, a: String(a * (b - c)) }; },
  // fractions
  () => { const [b, d] = distinctDen(), a = nz(-8, 8), c = nz(-8, 8); return { q: `${tx(a, b)}+${tx(c, d)}`.replace('+-', '-'), a: frac(a * d + c * b, b * d) }; },
  () => { const [b, d] = distinctDen(), a = nz(-8, 8), c = nz(-8, 8); return { q: `${tp(a, b)}\\cdot${tp(c, d)}`, a: frac(a * c, b * d) }; },
  () => { const [b, d] = distinctDen(), a = nz(1, 8), c = nz(-8, 8); return { q: `${tx(a, b)}\\div\\left(${tx(c, d)}\\right)`, a: frac(a * d, b * c) }; },
  // equations with fraction solutions
  () => { const a = nz(2, 9), c = nz(-9, 9), k = nz(-9, 9), e = nz(-9, 9); if (a === c) return null; return { q: `${lin(a, k)}=${lin(c, e)}\\qquad x=\;?`, a: frac(e - k, a - c) }; },
  () => { const a = rand(2, 9), b = distinctDen()[0], c = nz(-9, 9); return { q: `\\frac{x}{${a}}+\\frac{x}{${b === a ? a + 1 : b}}=${c}\\qquad x=\;?`, a: frac(c * a * (b === a ? a + 1 : b), a + (b === a ? a + 1 : b)) }; },
  () => { const a = nz(2, 6), b = rand(1, 5), c = nz(2, 5), d = rand(1, 7); if (a === c) return null; return { q: `\\frac{${a}x+${b}}{${c}}=${d}\\qquad x=\;?`, a: frac(c * d - b, a) }; },
  // inequalities: the edge of the solutions
  () => { const a = nz(2, 8), b = nz(-9, 9), c = nz(-9, 9); return { q: `${b}-${a}x<${c}\\ \\text{ means }\\ x>\;?`, a: bound(b - c, a) }; },
  () => { const a = nz(2, 6), b = nz(-6, 6), c = rand(2, 9); return { q: `|${a}x${b < 0 ? b : '+' + b}|<${c}.\\ \\text{The larger end is }\\ x=\;?`, a: bound(c - b, a) }; },
  // algebraic fractions
  () => { const k = rand(1, 5); return { q: `\\frac1x-\\frac1{x+${k}}`, a: `${k}/(x(x+${k}))` }; },
  () => { const k = rand(2, 9); return { q: `\\frac{x^2-${k * k}}{x-${k}}\\quad(x\\ne${k})`, a: `x+${k}` }; },
  () => { const a = rand(2, 5), b = rand(2, 5); return { q: `\\frac{${a}}{x}+\\frac{${b}}{x}`, a: `${a + b}/x` }; },
  () => { const a = rand(2, 6), k = rand(1, 4); return { q: `\\frac{${a}}{x}\\cdot\\frac{x+${k}}{${a + 1}}`, a: `${a}(x+${k})/(${a + 1}x)` }; },
].map(f => () => { let r; do r = f(); while (!r); return r; });
