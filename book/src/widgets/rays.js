// The lattice of pairs (b, a), each standing for the equation bx = a. Points on one line through the origin are one number.
export default function (stage, props, { S, H, board, scrub, say, drag }) {
  const W = 540, Ht = 352, B = 12, A = 8, x0 = 48, dx = 38, yb = 298, dy = 33;
  const X = b => x0 + b * dx, Y = a => yb - a * dy, svg = board(W, Ht, 'lattice of pairs; the line through the origin and the chosen pair lights every equal name');
  let a = +(props.a ?? 2), b = +(props.b ?? 3);
  stage.append(svg);
  const names = H('span', { class: 't-red' });
  function paint() {
    const on = [], all = [];
    for (let q = 1; q <= B; q++) for (let p = 0; p <= A; p++) { const hit = p * b === a * q; all.push([q, p, hit]); if (hit) on.push([q, p]); }
    const reach = Math.min((B + .45) / b, a ? (A + .45) / a : Infinity), out = [];
    out.push(S('line', { x1: X(0), y1: Y(0), x2: X(B + .55), y2: Y(0), class: 's-ink' }), S('line', { x1: X(0), y1: Y(0), x2: X(0), y2: Y(A + .55), class: 's-ink' }));
    out.push(S('line', { x1: X(0), y1: Y(0), x2: X(reach * b), y2: Y(reach * a), class: 's-red thick' }));
    for (const [q, p, hit] of all) out.push(S('circle', { cx: X(q), cy: Y(p), r: hit ? 7 : 3, class: hit ? 'red' : 'hairfill' }));
    out.push(S('circle', { cx: X(b), cy: Y(a), r: 10, class: 'none s-ink thick' }));
    const [lq, lp] = on[0]; out.push(S('circle', { cx: X(lq), cy: Y(lp), r: 12.5, class: 'none s-gold thick' }));
    for (let q = 1; q <= B; q++) out.push(S('text', { x: X(q), y: yb + 26, 'text-anchor': 'middle', class: 'small' }, q));
    for (let p = 0; p <= A; p++) out.push(S('text', { x: x0 - 18, y: Y(p) + 5, 'text-anchor': 'middle', class: 'small' }, p));
    out.push(S('text', { x: X(B / 2 + .5), y: yb + 50, 'text-anchor': 'middle', class: 'it' }, 'b'), S('text', { x: x0 - 18, y: Y(A) - 22, 'text-anchor': 'middle', class: 'it' }, 'a'));
    svg.replaceChildren(...out);
    names.textContent = on.map(([q, p]) => `${p}/${q}`).join(' = ');
    count.textContent = on.length === 1 ? 'only this name' : `${on.length} names`;
  }
  const A_ = scrub({ value: a, min: 0, max: A, label: 'numerator', onChange: v => { a = v; paint(); } });
  const B_ = scrub({ value: b, min: 1, max: B, label: 'denominator', onChange: v => { b = v; paint(); } });
  const count = H('span');
  stage.append(say('The fraction ', A_, '/', B_, ' lies on a line through the origin, with ', count, ' in this window: ', names, '.'));
  paint();
  drag(svg, svg, (px, py) => {
    const q = Math.max(1, Math.min(B, Math.round((px - x0) / dx))), p = Math.max(0, Math.min(A, Math.round((yb - py) / dy)));
    if (q !== b) B_.set(q); if (p !== a) A_.set(p);
  });
}
