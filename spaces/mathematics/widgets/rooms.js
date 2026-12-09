// Four rooms.  A floor a+b wide and c+d deep, two walls you can pull; the letters on the plan never change, the numbers do.
export default function (stage, props, { S, H, board, scrub, say, drag }) {
  const W = 520, Ht = 292, svg = board(W, Ht, 'a floor plan of four rooms, with sides a, b, c and d');
  let a = +(props.a ?? 5), b = +(props.b ?? 4), c = +(props.c ?? 2), d = +(props.d ?? 4);
  const plan = S('g'), hv = S('rect', { fill: 'transparent' }), hh = S('rect', { fill: 'transparent' });
  svg.append(plan, hv, hh); stage.append(svg);
  const geo = () => { const u = Math.min(430 / (a + b), 214 / (c + d), 36); return { u, x0: (W - u * (a + b)) / 2 + 8, y0: 38 }; };
  const room = (x, y, w, h, cls, label, on) => [S('rect', { x, y, width: w, height: h, class: cls + ' s-ink' }), w >= 24 && h >= 22 ? S('text', { x: x + w / 2, y: y + h / 2 + 6, 'text-anchor': 'middle', class: 'it' + (on ? ' on' : '') }, label) : null];
  const L = s => s.split(/([a-d])/).map(p => /^[a-d]$/.test(p) ? H('i', {}, p) : p);
  const seg = (cls, s) => H('span', { class: cls }, ...L(s));
  const eq1 = H('p', { class: 'say' }), eq2 = H('p', { class: 'say' });
  function paint() {
    const { u, x0, y0 } = geo(), w = (a + b) * u, h = (c + d) * u, xv = x0 + a * u, yh = y0 + c * u, lab = (x, y, t, o = {}) => S('text', { x, y, 'text-anchor': o.anchor ?? 'middle', class: 'it' }, t);
    plan.replaceChildren(
      ...room(x0, y0, a * u, c * u, 'red', 'ac', true), ...room(xv, y0, b * u, c * u, 'gold', 'bc'),
      ...room(x0, yh, a * u, d * u, 'gold', 'ad'), ...room(xv, yh, b * u, d * u, 'blue', 'bd', true),
      S('line', { x1: xv, x2: xv, y1: y0, y2: y0 + h, class: 's-ink thick' }), S('line', { x1: x0, x2: x0 + w, y1: yh, y2: yh, class: 's-ink thick' }),
      S('rect', { x: x0, y: y0, width: w, height: h, class: 'none s-ink thick' }),
      lab(x0 + a * u / 2, y0 - 11, 'a'), lab(xv + b * u / 2, y0 - 11, 'b'), lab(x0 - 12, y0 + c * u / 2 + 6, 'c', { anchor: 'end' }), lab(x0 - 12, yh + d * u / 2 + 6, 'd', { anchor: 'end' }),
      S('circle', { cx: xv, cy: y0 + h + 15, r: 6, class: 'paper s-ink thick' }), S('circle', { cx: x0 + w + 15, cy: yh, r: 6, class: 'paper s-ink thick' }));
    Object.entries({ x: xv - 16, y: y0 - 6, width: 32, height: h + 40 }).forEach(([k, v]) => hv.setAttribute(k, v));
    Object.entries({ x: x0 - 6, y: yh - 16, width: w + 40, height: 32 }).forEach(([k, v]) => hh.setAttribute(k, v));
    const [ac, bc, ad, bd] = [a * c, b * c, a * d, b * d], tot = (a + b) * (c + d);
    eq1.replaceChildren(...L('(a+b)(c+d)'), ` = (${a} + ${b})(${c} + ${d}) = ${a + b} × ${c + d} = ${tot}`);
    eq2.replaceChildren(seg('t-red', 'ac'), ' + ', seg('t-gold', 'bc'), ' + ', seg('t-gold', 'ad'), ' + ', seg('t-blue', 'bd'), ` = `, seg('t-red', String(ac)), ' + ', seg('t-gold', String(bc)), ' + ', seg('t-gold', String(ad)), ' + ', seg('t-blue', String(bd)), ` = ${ac + bc + ad + bd}`);
  }
  const sA = scrub({ value: a, min: 1, max: 9, label: 'a', onChange: v => { a = v; paint(); } }), sB = scrub({ value: b, min: 1, max: 9, label: 'b', onChange: v => { b = v; paint(); } });
  const sC = scrub({ value: c, min: 1, max: 6, label: 'c', onChange: v => { c = v; paint(); } }), sD = scrub({ value: d, min: 1, max: 6, label: 'd', onChange: v => { d = v; paint(); } });
  drag(hv, svg, x => { const { u, x0 } = geo(), t = a + b, n = Math.max(1, Math.min(t - 1, Math.round((x - x0) / u))); if (n !== a) { a = n; b = t - n; sA.set(a); sB.set(b); } });
  drag(hh, svg, (x, y) => { const { u, y0 } = geo(), t = c + d, n = Math.max(1, Math.min(t - 1, Math.round((y - y0) / u))); if (n !== c) { c = n; d = t - n; sC.set(c); sD.set(d); } });
  const lab = (l, s) => [H('i', {}, l), ' = ', s];
  stage.append(say('Pull the walls, or set the sides: ', ...lab('a', sA), ', ', ...lab('b', sB), ', ', ...lab('c', sC), ', ', ...lab('d', sD), '.'), eq1, eq2);
  paint();
}
