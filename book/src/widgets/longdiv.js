// Long division of a by b: the digits, and the remainders as a path that walks back onto a remainder it has already visited.
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 540, Ht = 250, cy = 150, ex = 262, svg = board(W, Ht, 'the digits of a division, and the path of its remainders');
  let a = +(props.a ?? 1), b = +(props.b ?? 7), walk = -1, tok = 0;
  stage.append(svg);
  function expand() {
    let r = a % b; const seen = new Map(), rem = [], dig = [];
    while (r !== 0 && !seen.has(r)) { seen.set(r, rem.length); rem.push(r); dig.push(Math.floor(10 * r / b)); r = (10 * r) % b; }
    const t = r === 0 ? rem.length : seen.get(r);
    return { whole: Math.floor(a / b), rem, dig, stops: r === 0, lead: t, period: r === 0 ? 0 : rem.length - t };
  }
  const arrow = (x, y, ux, uy) => S('polygon', { points: `${x + 6 * ux},${y + 6 * uy} ${x - 3 * ux - 4.5 * uy},${y - 3 * uy + 4.5 * ux} ${x - 3 * ux + 4.5 * uy},${y - 3 * uy - 4.5 * ux}`, class: 'ink' });
  const info = H('p', { class: 'say' });
  function paint() {
    const { whole, rem, dig, stops, lead, period } = expand(), out = [];
    // the digits
    const copies = period ? Math.max(1, Math.ceil(12 / period)) : 0, row = S('text', { x: 24, y: 34, 'text-anchor': 'start', style: 'font-size:22px' });
    row.append(S('tspan', {}, `${a}/${b} = ${whole}${dig.length || !stops ? '.' : ''}`), S('tspan', { style: 'fill:var(--blue-t)' }, dig.slice(0, lead).join('')));
    if (period) row.append(S('tspan', { style: 'fill:var(--red-t)' }, dig.slice(lead).join('').repeat(copies)), S('tspan', {}, '…'));
    out.push(row);
    // the path of remainders
    const nodes = [], tail = rem.slice(0, lead), cyc = rem.slice(lead);
    const node = (x, y, v, cls, on) => { nodes.push([x, y]); return [S('circle', { cx: x, cy: y, r: 11, class: cls }), S('text', { x, y: y + 5, 'text-anchor': 'middle', class: 'small' + (on ? ' on' : '') }, v)]; };
    if (stops) {
      const sp = Math.min(54, (W - 90) / Math.max(1, rem.length)), x1 = 40;
      rem.forEach((v, k) => out.push(node(x1 + k * sp, cy, v, 'paper s-blue')));
      out.push(node(x1 + rem.length * sp, cy, 0, 'ink', true));
      for (let k = 0; k < rem.length; k++) out.unshift(S('line', { x1: x1 + k * sp, x2: x1 + (k + 1) * sp, y1: cy, y2: cy, class: 's-ink' })), out.push(arrow(x1 + (k + .5) * sp, cy, 1, 0));
    } else {
      const R = period === 1 ? 22 : Math.max(40, Math.min(92, period * 30 / (2 * Math.PI) + 14)), sp = Math.min(46, (ex - 34) / Math.max(1, lead)), C = [ex + R, cy];
      const ang = i => Math.PI + i * 2 * Math.PI / period, P = i => [C[0] + R * Math.cos(ang(i)), C[1] + R * Math.sin(ang(i))];
      if (period === 1) out.push(S('circle', { cx: C[0], cy: C[1], r: R, class: 'none s-red' }), arrow(C[0], C[1] - R, 1, 0));
      else for (let i = 0; i < period; i++) {
        const [p, q] = [P(i), P((i + 1) % period)], m = ang(i + .5);
        out.push(S('path', { d: `M${p[0]} ${p[1]}A${R} ${R} 0 0 1 ${q[0]} ${q[1]}`, class: 'none s-red' }), arrow(C[0] + R * Math.cos(m), C[1] + R * Math.sin(m), -Math.sin(m), Math.cos(m)));
      }
      for (let k = 0; k < lead; k++) { const x = ex - (lead - k) * sp; out.unshift(S('line', { x1: x, x2: x + sp, y1: cy, y2: cy, class: 's-blue' })); out.push(arrow(x + sp * .5, cy, 1, 0)); }
      tail.forEach((v, k) => out.push(node(ex - (lead - k) * sp, cy, v, 'paper s-blue')));
      cyc.forEach((v, i) => out.push(node(...P(i), v, i === 0 ? 'red' : 'paper s-red', i === 0)));
    }
    if (walk >= 0 && nodes.length) { const [x, y] = nodes[walk < nodes.length ? walk : lead]; out.push(S('circle', { cx: x, cy: y, r: 17, class: 'none s-gold thick' })); }
    svg.replaceChildren(...out.flat(Infinity));
    const room = b - 1;
    info.textContent = stops ? `The division stops: the remainder reaches 0 after ${rem.length} step${rem.length === 1 ? '' : 's'}.`
      : `${lead} lead-in digit${lead === 1 ? '' : 's'}, then a block of ${period}. Of the ${room} remainders that were possible, the path uses ${rem.length}.`;
  }
  const A = scrub({ value: a, min: 1, max: 40, label: 'numerator', onChange: v => { a = v; walk = -1; tok++; paint(); } });
  const B = scrub({ value: b, min: 2, max: 40, label: 'denominator', onChange: v => { b = v; walk = -1; tok++; paint(); } });
  const pick = n => word(String(n), () => { A.set(1); B.set(n); });
  stage.append(say('Divide ', A, ' by ', B, '. Try 1 over ', pick(7), ', ', pick(13), ', ', pick(17), ', ', pick(22), ', or ', word('walk the path', () => { const { rem } = expand(); const steps = rem.length + 1; const me = ++tok; tween(300 * steps, t => { if (me !== tok) return; walk = Math.min(steps - 1, Math.floor(t * steps)); paint(); }); }), '.'), info);
  paint();
}
