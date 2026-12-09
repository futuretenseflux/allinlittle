// A staircase of squares, and a second one, turned upside down, that completes it to a rectangle.
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 520, Ht = 260, svg = board(W, Ht, 'a staircase of squares and a second staircase fitted upside down against it');
  let n = +(props.n ?? 6), p = 0, ticket = 0;
  stage.append(svg);
  const plain = H('span');
  const stairs = (g, cls) => { const out = []; for (let r = 0; r < n; r++) for (let c = 0; c <= r; c++) out.push(S('rect', { x: c * g, y: r * g, width: g, height: g, class: cls, style: 'stroke:var(--paper);stroke-width:2' })); return out; };
  function paint() {
    const g = Math.min(34, 470 / (2 * n + 1.5)), total = (2 * n + 1.5) * g, x0 = (W - total) / 2, y0 = (Ht - n * g) / 2 + 8;
    const red = S('g', { transform: `translate(${x0} ${y0})` }, stairs(g, 'red'));
    const start = x0 + (n + 1.5) * g, here = start + (x0 + g - start) * p;
    const blue = S('g', { transform: `translate(${here} ${y0}) rotate(${180 * p} ${n * g / 2} ${n * g / 2})` }, stairs(g, 'blue'));
    const notes = [];
    if (p === 1) {
      const label = (tx, ty, s, o = {}) => { const t = S('text', { x: tx, y: ty, 'text-anchor': o.anchor ?? 'middle', class: 'small' }); t.textContent = s; return t; };
      notes.push(label(x0 + (n + 1) * g / 2, y0 - 8, n + 1), label(x0 - 8, y0 + n * g / 2 + 5, n, { anchor: 'end' }));
    }
    svg.replaceChildren(red, blue, ...notes);
    const each = n <= 6 ? Array.from({ length: n }, (_, i) => i + 1).join(' + ') : '1 + 2 + 3 + … + ' + n;
    plain.replaceChildren(p === 1
      ? `Twice the staircase is ${n} × ${n + 1} = ${n * (n + 1)}, so the staircase is ${n * (n + 1) / 2}.`
      : `The staircase is ${each}.`);
  }
  const move = word('slide the second staircase in', () => go(p < 1 ? 1 : 0));
  function go(to) {
    const from = p, id = ++ticket; move.textContent = to ? 'take it away again' : 'slide the second staircase in';
    tween(900, t => { if (id === ticket) { p = from + (to - from) * t; paint(); } });
  }
  stage.append(say('A staircase of ', scrub({ value: n, min: 2, max: 12, label: 'steps', onChange: v => { n = v; paint(); } }), ' steps, in ', H('span', { class: 't-red' }, 'red'), '. Now ', move, '.'), say(plain));
  paint();
}
