// Reading the picture backwards.  A square with a corner cut away is an L; one piece of the L turns and the L becomes a rectangle.
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 520, Ht = 300, svg = board(W, Ht, 'a square with a corner cut away, one piece of it turned to make a rectangle');
  let a = +(props.a ?? 7), b = +(props.b ?? 3), t = 0, token = 0;
  stage.append(svg);
  const lab = (x, y, s, o = {}) => S('text', { x, y, 'text-anchor': o.anchor ?? 'middle', class: 'it', opacity: o.o }, s);
  function paint() {
    const u = Math.min(32, 440 / (a + b), 230 / a), x0 = (W - u * (a + b)) / 2, y0 = 44, A = a * u, B = b * u, D = (a - b) * u;
    const cx0 = x0 + D / 2, cy0 = y0 + B / 2, cx1 = x0 + A + B / 2, cy1 = y0 + B + D / 2;
    const cx = cx0 + (cx1 - cx0) * t, cy = cy0 + (cy1 - cy0) * t - Math.sin(Math.PI * t) * 22;
    svg.replaceChildren(
      S('rect', { x: x0 + D, y: y0, width: B, height: B, class: 'none s-blue dash thick', opacity: 1 - t * .6 }),
      S('rect', { x: x0, y: y0 + B, width: A, height: D, class: 'red s-ink' }),
      S('g', { transform: `translate(${cx} ${cy}) rotate(${90 * t})` }, S('rect', { x: -D / 2, y: -B / 2, width: D, height: B, class: 'gold s-ink' })),
      S('rect', { x: x0, y: y0 + B, width: A + B, height: D, class: 'none s-ink thick', opacity: t }),
      lab(x0 + D / 2, y0 - 10, 'a − b', { o: 1 - t }), lab(x0 + D + B / 2, y0 - 10, 'b', { o: 1 - t }), lab(x0 - 12, y0 + A / 2 + 6, 'a', { anchor: 'end', o: 1 - t }),
      lab(x0 + (A + B) / 2, y0 + A + 22, 'a + b', { o: t }), lab(x0 + A + B + 12, y0 + B + D / 2 + 6, 'a − b', { anchor: 'start', o: t }),
      S('text', { x: x0 + D + B / 2, y: y0 + B / 2 + 6, 'text-anchor': 'middle', class: 'it t-blue', opacity: 1 - t }, 'b²'));
    nums.replaceChildren(`${a}² − ${b}² = ${a * a} − ${b * b} = ${a * a - b * b}`);
    nums2.replaceChildren(`(${a} + ${b})(${a} − ${b}) = ${a + b} × ${a - b} = ${(a + b) * (a - b)}`);
    flip.textContent = t > .5 ? 'put it back' : 'cut and turn';
  }
  const nums = H('p', { class: 'say' }), nums2 = H('p', { class: 'say' });
  let sA, sB;
  const flip = word('cut and turn', () => { const from = t, to = from < .5 ? 1 : 0, mine = ++token; tween(900, k => { if (mine === token) { t = from + (to - from) * k; paint(); } }); });
  sA = scrub({ value: a, min: 2, max: 9, label: 'side of the square', onChange: v => { a = v; if (b >= a) sB.set(a - 1); else paint(); } });
  sB = scrub({ value: b, min: 1, max: 8, label: 'side of the corner', onChange: v => { if (v >= a) return sB.set(a - 1); b = v; paint(); } });
  stage.append(say('A square of side ', sA, ', with a corner of side ', sB, ' cut away. Press ', flip, '.'), nums, nums2);
  paint();
}
