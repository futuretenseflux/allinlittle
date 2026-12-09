// The Scatter table with a guess line through zero (left) and the error curve of its knob (right).
// Drag the knob in the sentence, or the dot on the curve; press a word to change the score.
export default function (stage, props, { S, board, scrub, word, say, drag, H }) {
  const ys = [-20.6, -16.7, -15.8, -12.4, -10.2, -11.6, -9.9, -3.0, -4.4, -2.6, 4.0, 2.8, 7.0, 6.9, 9.8, 8.9, 13.8, 17.2, 17.1, 20.4];
  const xs = ys.map((_, i) => i - 9.5), N = xs.length;
  const W = 540, Ht = 250, lo = -1, hi = 5;
  let w = +(props.w ?? 0), mode = 'square';
  const svg = board(W, Ht, 'the twenty points with a guess line, and the error curve of the knob');
  stage.append(svg);

  const miss = (k, m) => xs.reduce((s, x, i) => s + (m === 'square' ? (k * x - ys[i]) ** 2 : Math.abs(k * x - ys[i])), 0) / N;
  const curve = m => { const v = Array.from({ length: 121 }, (_, i) => lo + (hi - lo) * i / 120); return v.map(k => [k, miss(k, m)]); };
  const top = { square: Math.max(...curve('square').map(p => p[1])), absolute: Math.max(...curve('absolute').map(p => p[1])) };

  // left panel: points and line
  const sx = x => 135 + x * 12.5, sy = y => 125 - y * 5.2;
  // right panel: knob across, loss up
  const cx = k => 300 + (k - lo) * 230 / (hi - lo), cy = (L, m) => 232 - L * 215 / top[m];
  const value = H('span');
  const knob = scrub({ value: w, min: lo, max: hi, step: 0.1, label: 'knob w', onChange: v => { w = v; paint(); }, color: 'blue' });

  const hit = S('rect', { x: 290, y: 0, width: 250, height: Ht, fill: 'transparent' });
  drag(hit, svg, px => { knob.set(Math.max(lo, Math.min(hi, lo + (px - 300) * (hi - lo) / 230))); });

  function paint() {
    const left = S('g', {}, S('line', { x1: 10, x2: 260, y1: sy(0), y2: sy(0), class: 's-ghost' }), S('line', { x1: sx(0), x2: sx(0), y1: 8, y2: 242, class: 's-ghost' }));
    xs.forEach((x, i) => left.append(S('line', { x1: sx(x), x2: sx(x), y1: sy(ys[i]), y2: sy(w * x), class: (w * x > ys[i] ? 's-red' : 's-blue') + ' thick' })));
    left.append(S('line', { x1: sx(-10), y1: sy(-10 * w), x2: sx(10), y2: sy(10 * w), class: 's-ink' }));
    xs.forEach((x, i) => left.append(S('circle', { cx: sx(x), cy: sy(ys[i]), r: 3.5, class: 'ink' })));
    const pts = curve(mode), L = miss(w, mode);
    const right = S('g', {},
      S('line', { x1: 300, x2: 530, y1: 232, y2: 232, class: 's-ghost' }),
      S('path', { d: 'M' + pts.map(([k, v]) => cx(k).toFixed(1) + ' ' + cy(v, mode).toFixed(1)).join('L'), class: 'none s-ink thick' }),
      S('line', { x1: cx(w), x2: cx(w), y1: cy(L, mode), y2: 232, class: 's-ghost dash' }),
      S('circle', { cx: cx(w), cy: cy(L, mode), r: 7, class: 'gold' }),
      S('text', { x: 528, y: 222, 'text-anchor': 'end', class: 'it small' }, 'w'));
    svg.replaceChildren(left, right, hit);
    knob.textContent = w.toFixed(1);
    value.textContent = L.toFixed(1);
  }

  stage.append(say('The knob is ', knob, '. The mean ', word('squared', () => { mode = 'square'; paint(); }), ' or ', word('absolute', () => { mode = 'absolute'; paint(); }), ' miss is ', value, '.'));
  paint();
}
