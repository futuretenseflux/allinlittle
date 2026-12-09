// A small safe parser for what a reader types: 2x(x+3)^2, 3/22, |x-1|, -4. No eval.
export function parse(src) {
  const s = src.toLowerCase().replace(/[−–]/g, '-').replace(/[×·⋅*]/g, '*').replace(/÷/g, '/').replace(/²/g, '^2').replace(/³/g, '^3').replace(/(\d),(?=\d{3}(\D|$))/g, '$1').replace(/\s+/g, '');
  let i = 0, vars = new Set(), abs = 0;
  const fail = () => { throw Error('cannot read that'); };
  const sum = () => { let a = prod(); while (s[i] === '+' || s[i] === '-') { const o = s[i++], l = a, r = prod(); a = o === '+' ? e => l(e) + r(e) : e => l(e) - r(e); } return a; };
  const prod = () => { let a = unary(); for (;;) { if (s[i] === '*' || s[i] === '/') { const o = s[i++], l = a, r = unary(); a = o === '*' ? e => l(e) * r(e) : e => l(e) / r(e); } else if (i < s.length && (/[a-z0-9.(]/.test(s[i]) || (s[i] === '|' && !abs))) { const l = a, r = pow(); a = e => l(e) * r(e); } else return a; } };
  const unary = () => { if (s[i] === '-') { i++; const r = unary(); return e => -r(e); } if (s[i] === '+') { i++; return unary(); } return pow(); };
  const pow = () => { const b = atom(); if (s[i] === '^') { i++; const x = unary(); return e => Math.pow(b(e), x(e)); } return b; };
  const atom = () => {
    const c = s[i];
    if (c === '(') { i++; const keep = abs; abs = 0; const a = sum(); abs = keep; if (s[i++] !== ')') fail(); return a; }
    if (c === '|') { i++; abs++; const a = sum(); abs--; if (s[i++] !== '|') fail(); return e => Math.abs(a(e)); }
    const m = /^(\d+\.?\d*|\.\d+)/.exec(s.slice(i));
    if (m) { i += m[0].length; const v = +m[0]; return () => v; }
    if (c && /[a-z]/.test(c)) { i++; vars.add(c); return e => e[c]; }
    fail();
  };
  if (!s) fail();
  const f = sum(); if (i < s.length) fail();
  return { f, vars: [...vars] };
}
const near = (a, b) => Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
// The same expression, judged at several points. "3" and "6/2" agree; so do "(x+1)^2" and "x^2+2x+1".
export function same(a, b) {
  const plain = t => t.trim().toLowerCase().replace(/\s+/g, ' ').replace(/[.!]$/, '');
  if (plain(a) === plain(b)) return true;
  try {
    const A = parse(a), B = parse(b), names = [...new Set([...A.vars, ...B.vars])];
    for (let t = 0; t < 6; t++) { const env = {}; names.forEach((v, k) => env[v] = 1.37 + 0.83 * t + 0.59 * k * (t + 1)); const x = A.f(env), y = B.f(env); if (!isFinite(x) || !isFinite(y) || !near(x, y)) return false; }
    return true;
  } catch { return false; }
}
// "3; 5" matches "5, 3". Alternatives are separated by " | " with spaces, so |x| still works.
export function check(input, answer) {
  input = input.trim().replace(/^[a-z]\s*=\s*/i, '').replace(/^([-−]?[\d.,/]+)\s+(?!and\b|or\b)[a-z]{2,}.*$/i, '$1'); // "x = 3", "14 cows"
  const list = t => t.split(/\s*(?:;|,\s|\band\b)\s*/).filter(Boolean);
  return answer.split(' | ').some(alt => {
    if (same(input, alt)) return true;
    const a = list(input), b = list(alt);
    return b.length > 1 && a.length === b.length && b.every(x => a.some(y => same(x, y)));
  });
}
