// Every fraction between 0 and 1 whose denominator is at most N. Taller ticks have smaller denominators; the newest ones are red.
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 540, Ht = 168, x0 = 20, len = 500, y = 126, MAX = +(props.max ?? 24);
  const svg = board(W, Ht, 'the fractions between 0 and 1 as ticks on a line');
  let N = +(props.n ?? 3);
  stage.append(svg);
  const gcd = (p, q) => (q ? gcd(q, p % q) : p), X = t => x0 + t * len, h = q => 112 / Math.pow(q, .75);
  const count = H('span');
  function paint() {
    const out = [S('line', { x1: 10, x2: W - 10, y1: y, y2: y, class: 's-ink' })];
    let total = 0;
    for (let q = 1; q <= N; q++) for (let p = 0; p <= q; p++) {
      if (gcd(p, q) !== 1) continue;
      total++;
      out.push(S('line', { x1: X(p / q), x2: X(p / q), y1: y, y2: y - h(q), class: q === N && N > 1 ? 's-red' : 's-ink', style: 'stroke-width:2' }));
      if (q <= Math.min(N, 4)) out.push(S('text', { x: X(p / q), y: y + 24, 'text-anchor': 'middle', class: 'small' }, p === 0 ? '0' : p === q ? '1' : `${p}/${q}`));
    }
    svg.replaceChildren(...out);
    count.textContent = total;
  }
  const n = scrub({ value: N, min: 1, max: MAX, label: 'largest denominator', onChange: v => { N = v; paint(); } });
  stage.append(say('Show every fraction from 0 to 1 whose denominator is at most ', n, '. That makes ', count, ' different numbers. ', word('Fill it in', () => { const from = N, to = N === MAX ? 1 : MAX; tween(2600, t => n.set(Math.round(from + (to - from) * t))); }), '.'));
  paint();
}
