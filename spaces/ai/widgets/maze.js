// The Maze: a machine that tries squares outward from the start until it touches the goal.
// props: x, y = the goal's column and row (from 0). Pressing a square moves the goal (or a wall).
const ROWS = ['S...#....', '.##.#.##.', '.#..#..#.', '.#.####..', '.#......#', '.####.##.', '.........'];
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const C = ROWS[0].length, R = ROWS.length, Z = 50, M = 5, W = C * Z + 2 * M, Ht = R * Z + 2 * M;
  const wall = ROWS.map(r => [...r].map(ch => ch === '#'));
  let gx = +(props.x ?? 3), gy = +(props.y ?? 0), shown = 0, ran = false, mode = 'goal';
  const svg = board(W, Ht, 'a grid with walls; the machine tries squares outward from the start');
  stage.append(svg);
  // breadth first: take squares in the order reached, try up, right, down, left; stop the moment the goal is reached
  function solve() {
    const key = (c, r) => r * C + c, from = new Map([[key(0, 0), null]]), order = [], q = [[0, 0]];
    let found = gx === 0 && gy === 0;
    for (let i = 0; i < q.length && !found; i++) {
      const [c, r] = q[i];
      for (const [dc, dr] of [[0, -1], [1, 0], [0, 1], [-1, 0]]) {
        const a = c + dc, b = r + dr;
        if (a < 0 || b < 0 || a >= C || b >= R || wall[b][a] || from.has(key(a, b))) continue;
        from.set(key(a, b), [c, r]); order.push([a, b]); q.push([a, b]);
        if (a === gx && b === gy) { found = true; break; }
      }
    }
    let path = null;
    if (found) { path = []; for (let p = [gx, gy]; p; p = from.get(key(...p))) path.push(p); path.reverse(); }
    return { order, path };
  }
  let sol = solve();
  const px = c => M + c * Z + Z / 2, py = r => M + r * Z + Z / 2;
  const status = H('span'), modeWord = word('the goal', () => { mode = mode === 'goal' ? 'wall' : 'goal'; paint(); });
  function press(c, r) {
    if (mode === 'goal') { if (wall[r][c]) return; xs.set(c); ys.set(r); return; }
    if ((c === 0 && r === 0) || (c === gx && r === gy)) return;
    wall[r][c] = !wall[r][c]; refresh();
  }
  function refresh() { sol = solve(); shown = ran ? sol.order.length : 0; paint(); }
  const xs = scrub({ value: gx, min: 0, max: C - 1, label: 'goal column', color: 'gold', onChange: v => { gx = v; if (wall[gy][gx]) wall[gy][gx] = false; refresh(); } });
  const ys = scrub({ value: gy, min: 0, max: R - 1, label: 'goal row', color: 'gold', onChange: v => { gy = v; if (wall[gy][gx]) wall[gy][gx] = false; refresh(); } });
  function paint() {
    const idx = new Map(sol.order.map(([c, r], i) => [r * C + c, i]));
    const dist = new Map([[0, 0]]);
    // distances by replaying the order: a square's parent is the earliest tried neighbor
    for (const [c, r] of sol.order) {
      let best = 1e9;
      for (const [dc, dr] of [[0, -1], [1, 0], [0, 1], [-1, 0]]) { const k = (r + dr) * C + c + dc; if (dist.has(k) && c + dc >= 0 && c + dc < C) best = Math.min(best, dist.get(k)); }
      dist.set(r * C + c, best + 1);
    }
    const parts = [], nums = [];
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      const i = idx.get(r * C + c), tried = i !== undefined && i < shown;
      const cls = wall[r][c] ? 'ink' : tried ? (dist.get(r * C + c) % 2 ? 'red' : 'blue') : 'ghost';
      parts.push(S('rect', { x: M + c * Z + 1.5, y: M + r * Z + 1.5, width: Z - 3, height: Z - 3, class: cls, 'pointer-events': 'all', onclick: () => press(c, r) }));
      if (tried) nums.push(S('text', { x: px(c), y: py(r) + 5, 'text-anchor': 'middle', class: 'on small', 'pointer-events': 'none' }, i + 1));
    }
    if (sol.path && shown === sol.order.length && ran)
      parts.push(S('polyline', { points: sol.path.map(p => px(p[0]) + ',' + py(p[1])).join(' '), class: 'none s-gold', 'stroke-width': 7, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', 'pointer-events': 'none' }));
    parts.push(...nums);
    parts.push(S('circle', { cx: px(0), cy: py(0), r: 12, class: 'ink', 'pointer-events': 'none' }), S('text', { x: px(0), y: py(0) + 5, 'text-anchor': 'middle', class: 'on small', 'pointer-events': 'none' }, 'S'));
    parts.push(S('circle', { cx: px(gx), cy: py(gy), r: 13, class: 'gold s-ink', 'stroke-width': 2, 'pointer-events': 'none' }), S('text', { x: px(gx), y: py(gy) + 5, 'text-anchor': 'middle', class: 'small', 'pointer-events': 'none' }, 'G'));
    svg.replaceChildren(...parts);
    modeWord.textContent = mode === 'goal' ? 'the goal' : 'a wall';
    const n = sol.order.length, done = ran && shown === n;
    status.textContent = !ran ? 'Nothing tried yet.'
      : !done ? `Tried ${shown} squares so far.`
      : sol.path ? `Tried ${n} squares. The way back from the goal is ${sol.path.length - 1} steps long.`
      : `Tried ${n} squares, every square it can reach, and never touched the goal.`;
  }
  const go = () => { ran = true; const n = sol.order.length; tween(Math.max(600, n * 60), t => { shown = Math.round(t * n); paint(); }); };
  const one = () => { ran = true; shown = Math.min(sol.order.length, shown + 1); paint(); };
  stage.append(
    say('The machine stands on S and looks for G, now at column ', xs, ' and row ', ys, '. ', word('Run it', go), ', or try ', word('one more', one), ' square at a time, or ', word('clear', () => { ran = false; shown = 0; paint(); }), ' it. Pressing a square moves ', modeWord, '.'),
    say(status));
  paint();
}
