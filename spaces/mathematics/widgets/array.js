// An array of dots.  mode=swap: read by rows or columns, then turn it.  mode=cut: drag the cut; the distributive law.
export default function (stage, props, { S, H, board, scrub, word, say, drag, tween }) {
  const cut = props.mode === 'cut', W = 520, Ht = cut ? 230 : 280, svg = board(W, Ht, 'an array of dots');
  let rows = +(props.rows ?? 6), cols = +(props.cols ?? 7), k = +(props.at ?? Math.floor(cols / 2)), read = 'rows', turned = 0;
  stage.append(svg);
  const line = H('span'); let hit;
  function paint() {
    const g = Math.min((W - 60) / Math.max(cols, rows), (Ht - 40) / Math.max(rows, cut ? 1 : cols)), r = g * .3;
    const x0 = W / 2 - (cols - 1) * g / 2, y0 = Ht / 2 - (rows - 1) * g / 2;
    const tint = (i, j) => cut ? (j < k ? 'red' : 'blue') : (read === 'rows' ? i : j) % 2 ? 'blue' : 'red';
    const dots = S('g', { transform: `rotate(${turned} ${W / 2} ${Ht / 2})` });
    for (let i = 0; i < rows; i++) for (let j = 0; j < cols; j++) dots.append(S('circle', { cx: x0 + j * g, cy: y0 + i * g, r, class: tint(i, j) }));
    svg.replaceChildren(dots);
    if (cut) {
      const x = x0 + (k - .5) * g, handle = S('g', {}, S('line', { x1: x, x2: x, y1: y0 - g * .8, y2: y0 + (rows - .2) * g, class: 's-ink thick' }), S('rect', { x: x - 16, y: 0, width: 32, height: Ht, fill: 'transparent' }));
      svg.append(handle);
      line.replaceChildren(`${rows} × ${cols}  =  `, H('span', { class: 't-red' }, `${rows} × ${k}`), '  +  ', H('span', { class: 't-blue' }, `${rows} × ${cols - k}`), `  =  ${rows * k} + ${rows * (cols - k)}`);
      hit = handle;
    } else line.textContent = read === 'rows' ? `${rows} rows of ${cols}: ${rows * cols}` : `${cols} columns of ${rows}: ${rows * cols}`;
  }
  const grab = () => hit && drag(svg, svg, x => { const g = Math.min((W - 60) / Math.max(cols, rows), (Ht - 40) / rows), x0 = W / 2 - (cols - 1) * g / 2, n = Math.max(0, Math.min(cols, Math.round((x - x0) / g + .5))); if (n !== k) { k = n; paint(); } });
  const size = [scrub({ value: rows, min: 1, max: 9, label: 'rows', onChange: v => { rows = v; turned = 0; paint(); } }), ' rows of ', scrub({ value: cols, min: 2, max: 13, label: 'columns', onChange: v => { cols = v; k = Math.min(k, v); turned = 0; paint(); } })];
  stage.append(cut
    ? say(...size, ', cut after ', word('one fewer', () => { k = Math.max(0, k - 1); paint(); }), ' or ', word('one more', () => { k = Math.min(cols, k + 1); paint(); }), ' column.')
    : say(...size, '. Read it ', word('by rows', () => { read = 'rows'; paint(); }), ' or ', word('by columns', () => { read = 'cols'; paint(); }), ', or ', word('turn it', () => { const from = turned; tween(700, t => { turned = from + 90 * t; paint(); }); }), '.'),
    say(line));
  paint(); if (cut) grab();
}
