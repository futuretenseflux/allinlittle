// The error curve of a bowl L = a(w-m)^2 + c, with a point on it. Drag the point or press "step downhill":
// the point moves by minus the step size times the slope. Predict first whether the step crosses the bottom.
export default function (stage, props, { S, H, board, scrub, word, say, drag, tween }) {
  const a = +(props.a ?? 7.5), m = +(props.m ?? 1.5), c = +(props.c ?? 0.375);
  const W = 520, Ht = 270, lo = m - 2.2, hi = m + 2.2, top = a * 2.2 * 2.2 + c, x0 = 20, x1 = W - 20, yb = Ht - 20, yt = 14;
  const X = w => x0 + (w - lo) / (hi - lo) * (x1 - x0), Y = v => yb - Math.min(v, top) / top * (yb - yt);
  const L = w => a * (w - m) ** 2 + c, slope = w => 2 * a * (w - m);
  const start = +(props.w ?? 0.4);
  let w = start, eta = +(props.eta ?? 0.04), guess = null, note = '', trail = [], steps = 0;

  const svg = board(W, Ht, 'The error curve with a point on it');
  svg.setAttribute('tabindex', 0);
  stage.append(svg);
  const info = H('span'), verdict = H('span');

  function paint() {
    const pts = [];
    for (let i = 0; i <= 120; i++) { const v = lo + (hi - lo) * i / 120; pts.push(`${X(v).toFixed(1)} ${Y(L(v)).toFixed(1)}`); }
    const inView = w >= lo && w <= hi && L(w) <= top, px = X(Math.max(lo, Math.min(hi, w))), py = Y(L(w)), s = slope(w), d = 0.55;
    const kids = [
      S('line', { x1: x0, x2: x1, y1: yb, y2: yb, class: 's-ghost' }),
      S('line', { x1: X(m), x2: X(m), y1: yb - 5, y2: yb + 5, class: 's-ink' }),
      S('path', { d: 'M' + pts.join('L'), class: 'none s-ink thick' }),
      ...trail.filter(t => t >= lo && t <= hi).map(t => S('circle', { cx: X(t), cy: Y(L(t)), r: 3.5, class: 'ghost' })),
    ];
    if (inView) kids.push(S('line', { x1: X(w - d), y1: Y(L(w) - s * d), x2: X(w + d), y2: Y(L(w) + s * d), class: 's-gold thick' }));
    kids.push(S('circle', { cx: px, cy: Math.min(py, yb), r: 8, class: 'red' }));
    if (!inView) kids.push(S('text', { x: Math.min(x1 - 6, Math.max(x0 + 6, px)), y: yt + 12, 'text-anchor': w > hi ? 'end' : 'start', class: 't-red' }, 'off the chart'));
    kids.push(S('rect', { x: 0, y: 0, width: W, height: Ht, fill: 'transparent' }));
    svg.replaceChildren(...kids);
    const g = Math.abs(w) < 1e5;
    info.textContent = g ? `w = ${w.toFixed(3)}, error ${L(w).toFixed(3)}, slope ${s.toFixed(3)}, step ${(-eta * s).toFixed(3)}` : 'w has flown off to a huge number';
    verdict.textContent = (guess ? `You expect: ${guess === 'same' ? 'same side' : 'across the bottom'}. ` : 'Choose a prediction, then step. ') + note;
  }

  drag(svg, svg, x => { w = Math.max(lo, Math.min(hi, lo + (x - x0) / (x1 - x0) * (hi - lo))); w = Math.round(w * 100) / 100; note = ''; guess = null; paint(); });
  svg.addEventListener('keydown', e => { const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (k) { e.preventDefault(); w = Math.max(lo, Math.min(hi, Math.round((w + k * 0.1) * 100) / 100)); note = ''; guess = null; paint(); } });

  function step() {
    const from = w, to = from - eta * slope(from), crossed = (to - m) * (from - m) < 0;
    note = `That step ${crossed ? 'crossed the bottom' : 'stayed on its side'}${guess ? (guess === (crossed ? 'cross' : 'same') ? ', as you expected.' : ', not as you expected.') : '.'}`;
    guess = null; steps++; trail.push(from);
    tween(450, t => { w = from + (to - from) * t; paint(); });
  }
  const sizeNum = scrub({ value: eta, min: 0.01, max: 0.2, step: 0.01, label: 'step size', onChange: v => { eta = Math.round(v * 100) / 100; note = ''; paint(); } });
  eta = Math.round(eta * 100) / 100; sizeNum.set(eta);

  stage.append(
    say('Step size ', sizeNum, '. Before you press, expect the step from here to land ',
      word('on the same side', () => { guess = 'same'; paint(); }), ' or ', word('across the bottom', () => { guess = 'cross'; paint(); }), '. Then ',
      word('step downhill', step), ', or ', word('start over', () => { w = start; trail = []; steps = 0; note = ''; guess = null; paint(); }), '.'),
    say(info), say(verdict));
  paint();
}
