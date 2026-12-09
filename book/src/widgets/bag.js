// The closed bag.  A trick performed on a bag nobody opens: the picture is fixed, the number inside is yours to change.
export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const W = 520, Ht = 196, svg = board(W, Ht, 'a closed bag and loose pebbles, going through the steps of a trick');
  const STEPS = [
    ['Think of a number', 'one bag', n => n],
    ['Double it', 'two bags', n => 2 * n],
    ['Add ten', 'two bags and ten pebbles', n => 2 * n + 10],
    ['Halve it', 'one bag and five pebbles', n => n + 5],
    ['Take your number away', 'five pebbles', () => 5],
  ];
  const ROW = [58, 140], ids = ['B0', 'B1', 'L', ...Array.from({ length: 10 }, (_, i) => 'P' + i)];
  const target = s => {
    const bx = s < 2 || s === 4 ? 260 : 170, px = s === 4 ? 192 : 240;
    const T = { B0: { x: bx, y: s === 0 ? 99 : 58, o: s >= 4 ? 0 : 1 }, B1: { x: bx, y: s === 0 ? 99 : 140, o: s === 0 || s === 4 ? 0 : s === 3 ? .2 : 1 }, L: { x: 0, y: 99, o: s === 3 ? 1 : 0 } };
    for (let i = 0; i < 10; i++) {
      const r = i < 5 ? 0 : 1, k = i % 5;
      T['P' + i] = { x: px + k * 34 + (s < 2 ? 40 : 0), y: s === 4 && r === 0 ? 99 : ROW[r], o: s < 2 ? 0 : s === 2 ? 1 : s === 3 ? (r ? .2 : 1) : (r ? 0 : 1) };
    }
    return T;
  };
  let step = 0, n = +(props.n ?? 7), cur = target(0), token = 0;
  stage.append(svg);
  const status = H('p', { class: 'say' }), nextW = word('next', () => go(step === 4 ? -4 : 1)), backW = word('back', () => go(-1));
  function go(d) {
    const to = Math.max(0, step + d), from = structuredClone(cur), T = target(to), mine = ++token; step = to; text();
    tween(d === 1 || d === -1 ? 650 : 900, t => { if (mine !== token) return; for (const id of ids) cur[id] = { x: from[id].x + (T[id].x - from[id].x) * t, y: from[id].y + (T[id].y - from[id].y) * t, o: from[id].o + (T[id].o - from[id].o) * t }; paint(); });
  }
  function bag(x, y, o) {
    return S('g', { transform: `translate(${x} ${y})`, opacity: o },
      S('path', { d: 'M-13 -35 Q0 -23 13 -35 L9 -27 L-9 -27 Z', class: 'blue s-ink' }),
      S('path', { d: 'M-9 -27 C-6 -18 -25 -12 -25 8 C-25 25 -12 30 0 30 C12 30 25 25 25 8 C25 -12 6 -18 9 -27 Z', class: 'blue s-ink' }),
      S('path', { d: 'M-10 -21 L10 -21', class: 'none s-ink thick' }),
      S('text', { x: 0, y: 14, 'text-anchor': 'middle', class: 'on' }, '?'));
  }
  function paint() {
    const kids = [S('line', { x1: 100, x2: 430, y1: cur.L.y, y2: cur.L.y, class: 's-ghost dash', opacity: cur.L.o })];
    for (let i = 0; i < 10; i++) { const p = cur['P' + i]; kids.push(S('circle', { cx: p.x, cy: p.y, r: 9, class: 'red', opacity: p.o })); }
    kids.push(bag(cur.B1.x, cur.B1.y, cur.B1.o), bag(cur.B0.x, cur.B0.y, cur.B0.o));
    svg.replaceChildren(...kids);
    nextW.textContent = step === 4 ? 'start again' : 'next'; backW.hidden = step === 0;
  }
  function text() {
    const [act, pic, f] = STEPS[step];
    status.replaceChildren(`${act}: ${pic}. With `, S2(n), ` inside, you hold ${f(n)}.`);
  }
  const S2 = v => H('span', { class: 't-blue' }, v);
  const pick = scrub({ value: n, min: 0, max: 60, label: 'the number inside the bag', onChange: v => { n = v; text(); } });
  stage.append(say('Put ', pick, ' pebbles in the bag, tie it shut, and press ', nextW, '. ', backW), status);
  text(); paint();
}
