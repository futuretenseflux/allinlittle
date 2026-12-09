// The whole numbers within a distance of a center: |x - c| < r, or its opposite, |x - c| >= r.
export default function (stage, props, { S, H, board, scrub, word, say, tex }) {
  const W = 540, Ht = 118, lo = -9, hi = 9, gap = 27, y = 50, X = n => 26 + (n - lo) * gap;
  const svg = board(W, Ht, 'the whole numbers on a line, those at a given distance from a center marked in red');
  let c = +(props.c ?? 3), r = +(props.r ?? 2), near = true;
  stage.append(svg);
  const minus = n => (n < 0 ? '−' + -n : String(n));
  const eq = H('p', { class: 'say' });
  function paint() {
    const lit = n => (near ? Math.abs(n - c) < r : Math.abs(n - c) >= r), a = c - r, b = c + r, edge = 10, end = W - 10;
    const out = [S('line', { x1: edge, x2: end, y1: y, y2: y, class: 's-ink' })];
    if (near && r > 0) out.push(S('line', { x1: X(a), x2: X(b), y1: y, y2: y, class: 's-red thick' }));
    if (!near) { if (r > 0) out.push(S('line', { x1: edge, x2: X(a), y1: y, y2: y, class: 's-red thick' })); out.push(S('line', { x1: X(b), x2: end, y1: y, y2: y, class: 's-red thick' })); }
    for (let n = lo; n <= hi; n++) {
      out.push(S('circle', { cx: X(n), cy: y, r: lit(n) ? 7 : 3.5, class: lit(n) ? 'red' : 'ink' }));
      if (n % 2 === 0) out.push(S('text', { x: X(n), y: y + 28, 'text-anchor': 'middle', class: 'small' }, minus(n)));
    }
    if (near && r > 0) for (const e of [a, b]) out.push(S('circle', { cx: X(e), cy: y, r: 7, class: 'paper s-ink' }));
    out.push(S('polygon', { points: `${X(c) - 7},${y - 30} ${X(c) + 7},${y - 30} ${X(c)},${y - 15}`, class: 'blue' }));
    if (r > 0) for (const [p, q] of [[a, c], [c, b]]) {
      out.push(S('path', { d: `M${X(p)} ${y + 46}v8H${X(q)}v-8`, class: 'none s-gold thick' }), S('text', { x: (X(p) + X(q)) / 2, y: y + 72, 'text-anchor': 'middle', class: 't-gold it' }, r));
    }
    svg.replaceChildren(...out);
    const xc = c === 0 ? 'x' : c < 0 ? `x+${-c}` : `x-${c}`;
    tex(eq, near
      ? `|${xc}|<${r}\\;\\iff\\;\\red{${c - r}<x<${c + r}}`
      : `|${xc}|\\ge${r}\\;\\iff\\;\\red{x\\le${c - r}\\ \\text{or}\\ x\\ge${c + r}}`);
  }
  const flip = word('less than', () => { near = !near; flip.textContent = near ? 'less than' : 'at least'; paint(); });
  const C = scrub({ value: c, min: -4, max: 4, label: 'center', onChange: v => { c = v; paint(); } });
  const R = scrub({ value: r, min: 0, max: 5, label: 'radius', color: 'gold', onChange: v => { r = v; paint(); } });
  stage.append(say('Mark the whole numbers ', H('i', {}, 'x'), ' whose distance from ', C, ' is ', flip, ' ', R, '.'), eq);
  paint();
}
