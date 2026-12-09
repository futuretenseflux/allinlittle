// The machine with one knob: guess the time as knob x distance, add up the misses, nudge the knob.
// props: start (the starting knob), nudge (the nudge size).
const PTS = [[2, 5], [3, 8], [5, 11], [6, 16], [8, 19]]; // distance in km, time in minutes
const miss = k => PTS.reduce((s, [d, t]) => s + Math.abs(t - k * d), 0);
const r2 = v => Math.round(v * 100) / 100;
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 540, Ht = 270, X0 = 38, Y0 = 236, CW = 300, CH = 214, DX = 9, DY = 24;
  const sx = d => X0 + d / DX * CW, sy = t => Y0 - t / DY * CH;
  const svg = board(W, Ht, 'five van trips, distance against time, with a line time = knob x distance');
  stage.append(svg);
  let knob = +(props.start ?? 1), size = +(props.nudge ?? 0.3), hist = [miss(knob)], shownKnob = knob, timer = 0, note = 'Nothing nudged yet.';
  const show = (n, d) => { n.textContent = (+n.value).toFixed(d); };
  const kn = scrub({ value: knob, min: 0, max: 5, step: 0.1, label: 'starting knob', color: 'red', onChange: v => { stop(); knob = r2(v); show(kn, 1); restart(); } });
  const sz = scrub({ value: size, min: 0.01, max: 2, step: 0.01, label: 'nudge size', color: 'gold', onChange: v => { size = r2(v); show(sz, 2); } });
  show(kn, 1); show(sz, 2);
  function restart() { hist = [miss(knob)]; shownKnob = knob; note = 'Nothing nudged yet.'; paint(); }
  function paint() {
    const k = shownKnob, parts = [];
    parts.push(S('line', { x1: X0, y1: Y0, x2: X0 + CW, y2: Y0, class: 's-ink' }), S('line', { x1: X0, y1: Y0, x2: X0, y2: Y0 - CH, class: 's-ink' }));
    for (const d of [2, 4, 6, 8]) parts.push(S('text', { x: sx(d), y: Y0 + 18, 'text-anchor': 'middle', class: 'small' }, d));
    for (const t of [5, 10, 15, 20]) parts.push(S('text', { x: X0 - 7, y: sy(t) + 5, 'text-anchor': 'end', class: 'small' }, t));
    parts.push(S('text', { x: X0 + CW, y: Y0 + 18, 'text-anchor': 'end', class: 'small it' }, 'km'), S('text', { x: X0 + 8, y: Y0 - CH + 6, class: 'small it' }, 'minutes'));
    const xe = k > 0 ? Math.min(DX, DY / k) : DX;
    parts.push(S('line', { x1: sx(0), y1: sy(0), x2: sx(xe), y2: sy(k * xe), class: 's-red', 'stroke-width': 2.6, 'stroke-linecap': 'round' }));
    for (const [d, t] of PTS) {
      const y = Math.min(k * d, DY * 1.02);
      parts.push(S('line', { x1: sx(d), y1: sy(t), x2: sx(d), y2: sy(y), class: 's-gold', 'stroke-width': 5 }));
    }
    for (const [d, t] of PTS) parts.push(S('circle', { cx: sx(d), cy: sy(t), r: 6, class: 'blue s-ink', 'stroke-width': 1.2 }));
    // the miss each round
    const BX = 372, BW = 150, BH = 110, by = 196, last = hist.slice(-14), top = Math.max(...last, 1), w = BW / 14;
    parts.push(S('line', { x1: BX, y1: by, x2: BX + BW, y2: by, class: 's-ink' }));
    last.forEach((m, i) => parts.push(S('rect', { x: BX + i * w + 2, y: by - m / top * BH, width: w - 4, height: Math.max(1, m / top * BH), class: i === last.length - 1 ? 'red' : 'ghost' })));
    parts.push(S('text', { x: BX, y: by + 20, class: 'small it' }, 'total miss, round by round'));
    parts.push(S('text', { x: BX, y: 30, class: 'small t-red' }, `time = ${r2(k).toFixed(2)} × distance`), S('text', { x: BX, y: 54, class: 'small' }, `total miss ${miss(k).toFixed(1)} min`));
    svg.replaceChildren(...parts);
    stat.textContent = note;
  }
  const stat = H('span');
  function round() {
    const here = miss(knob), up = miss(knob + size), down = miss(Math.max(0, knob - size));
    let to = knob;
    if (up < here && up <= down) to = knob + size; else if (down < here) to = Math.max(0, knob - size);
    to = r2(to);
    note = to === knob ? `Tried ${r2(knob + size).toFixed(2)} (miss ${up.toFixed(1)}) and ${r2(Math.max(0, knob - size)).toFixed(2)} (miss ${down.toFixed(1)}); neither beats ${knob.toFixed(2)}, so it stays.`
      : `Tried ${r2(knob + size).toFixed(2)} (miss ${up.toFixed(1)}) and ${r2(Math.max(0, knob - size)).toFixed(2)} (miss ${down.toFixed(1)}); kept ${to.toFixed(2)}.`;
    const from = shownKnob, moved = to !== knob; knob = to; hist.push(miss(knob));
    tween(moved ? 350 : 1, t => { shownKnob = from + (knob - from) * t; paint(); });
    return moved;
  }
  const stop = () => { clearInterval(timer); timer = 0; };
  const nudge = () => { stop(); round(); };
  const keep = () => { stop(); let still = 0, n = 0; timer = setInterval(() => { if (!stage.isConnected || ++n > 80) return stop(); if (round()) still = 0; else if (++still >= 2) stop(); }, 450); };
  stage.append(
    say('Start the knob at ', kn, ' and guess time as the knob times distance. ', word('Nudge', nudge), ' it by ', sz, ' each way and keep the better, or ', word('nudge until it stops', keep), ', or ', word('start over', () => { stop(); restart(); }), '.'),
    say(stat));
  paint();
}
