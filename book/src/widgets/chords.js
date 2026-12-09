// Points on a circle, every chord drawn, and the regions counted: 1 + chords + crossings.  Drag the points; scrub how many.
const START = [-5.5, 186.3, 94.8, 265.1, 33.2, 236.6, 137.2, 311.5]; // irregular, so that for every count no three chords meet
export default function (stage, props, { S, H, board, scrub, say, drag }) {
  const W = 520, Ht = 340, cx = W / 2, cy = Ht / 2, R = 150, top = Math.min(8, +(props.max ?? 8));
  let n = Math.min(top, +(props.n ?? 2)); const ang = START.map(d => d * Math.PI / 180);
  const svg = board(W, Ht, 'points on a circle, joined by chords');
  const chordsG = S('g'), crossG = S('g'), tell = S('g');
  const dots = ang.map((_, i) => {
    const hit = S('circle', { r: 20, fill: 'transparent', tabindex: 0, role: 'slider', 'aria-label': `point ${i + 1}`, 'aria-valuemin': 0, 'aria-valuemax': 360 });
    const dot = S('circle', { r: 7, class: 'red s-ink', 'pointer-events': 'none' });
    drag(hit, svg, (x, y) => { ang[i] = Math.atan2(y - cy, x - cx); paint(); });
    hit.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (d) { e.preventDefault(); ang[i] += d * Math.PI / 90; paint(); } });
    return { hit, dot };
  });
  svg.append(S('circle', { cx, cy, r: R, class: 'none s-ink' }), chordsG, crossG, ...dots.flatMap(d => [d.dot, d.hit]));
  stage.append(svg);
  const line = H('span'), out = H('p', { class: 'say' }, line);
  function paint() {
    const TAU = 2 * Math.PI, norm = a => ((a % TAU) + TAU) % TAU;
    const order = [...Array(n).keys()].sort((a, b) => norm(ang[a]) - norm(ang[b]));
    const P = order.map(i => [cx + R * Math.cos(ang[i]), cy + R * Math.sin(ang[i])]);
    dots.forEach((d, i) => {
      const on = i < n, x = cx + R * Math.cos(ang[i]), y = cy + R * Math.sin(ang[i]);
      for (const [el, r] of [[d.dot, 7], [d.hit, 20]]) { el.setAttribute('cx', x); el.setAttribute('cy', y); el.style.display = on ? '' : 'none'; }
      d.hit.setAttribute('aria-valuenow', Math.round(norm(ang[i]) * 180 / Math.PI)); d.hit.tabIndex = on ? 0 : -1;
    });
    const chords = []; for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) chords.push([a, b]);
    chordsG.replaceChildren(...chords.map(([a, b]) => S('line', { x1: P[a][0], y1: P[a][1], x2: P[b][0], y2: P[b][1], class: 's-ink' })));
    // two chords cross inside the circle exactly when their four ends are distinct and alternate around it
    const meets = [];
    chords.forEach(([a, b], u) => chords.slice(u + 1).forEach(([c, d], v) => {
      if (new Set([a, b, c, d]).size < 4 || (c > a && c < b) === (d > a && d < b)) return;
      const [x1, y1] = P[a], [x2, y2] = P[b], [x3, y3] = P[c], [x4, y4] = P[d];
      const den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4), t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den;
      meets.push({ x: x1 + t * (x2 - x1), y: y1 + t * (y2 - y1), ids: [u, u + 1 + v] });
    }));
    // chords that pass through one common point count that point once for each chord after the first
    const spots = [];
    for (const m of meets) { const s = spots.find(s => Math.hypot(s.x - m.x, s.y - m.y) < 1); s ? m.ids.forEach(i => s.ids.add(i)) : spots.push({ x: m.x, y: m.y, ids: new Set(m.ids) }); }
    const crossings = spots.reduce((t, s) => t + s.ids.size - 1, 0);
    crossG.replaceChildren(...spots.map(s => S('circle', { cx: s.x, cy: s.y, r: s.ids.size > 2 ? 6.5 : 4, class: s.ids.size > 2 ? 'gold s-ink' : 'blue' })));
    const regions = 1 + chords.length + crossings, plural = (k, w) => `${k} ${w}${k === 1 ? '' : 's'}`;
    line.replaceChildren(`${plural(n, 'point')}, ${plural(chords.length, 'chord')}, ${plural(crossings, 'crossing')}:  1 + ${chords.length} + ${crossings} = `, Object.assign(document.createElement('b'), { textContent: regions }), ` ${regions === 1 ? 'region' : 'regions'}`);
  }
  stage.append(say('Take ', scrub({ value: n, min: 1, max: top, label: 'number of points', onChange: v => { n = v; paint(); } }), ' points on a circle and drag them wherever you like.'), out);
  paint();
}
