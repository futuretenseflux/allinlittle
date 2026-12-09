// Build-time figures. A ```fig block is JavaScript that returns svg(width, height, ...parts).
// Fill classes: red blue gold ink ghost none paper.  Stroke classes: s-red s-blue s-gold s-ink s-ghost dash thick.
const num = v => +(+v).toFixed(2);
const at = o => Object.entries(o).filter(([, v]) => v !== undefined && v !== '').map(([k, v]) => ` ${k}="${typeof v === 'number' ? num(v) : v}"`).join('');
const flat = p => p.flat(Infinity).filter(Boolean).join('');
export const helpers = {
  svg: (w, h, ...parts) => `<svg viewBox="0 0 ${w} ${h}" style="--w:${w}" role="img">${flat(parts)}</svg>`,
  g: (o, ...parts) => `<g${at(o)}>${flat(parts)}</g>`,
  circle: (cx, cy, r, cls = 'ink') => `<circle${at({ cx, cy, r, class: cls })}/>`,
  rect: (x, y, width, height, cls = 'ink', o = {}) => `<rect${at({ x, y, width, height, class: cls, ...o })}/>`,
  line: (x1, y1, x2, y2, cls = 's-ink') => `<line${at({ x1, y1, x2, y2, class: cls })}/>`,
  path: (d, cls = 'none s-ink') => `<path${at({ d, class: cls })}/>`,
  poly: (pts, cls = 'ink') => `<polygon${at({ points: pts.map(p => p.map(num).join(',')).join(' '), class: cls })}/>`,
  // text: o.anchor start|middle|end, o.cls e.g. 'it' (italic), 'small', 't-red', 'on' (paper-colored, for text on a filled shape)
  text: (x, y, s, o = {}) => `<text${at({ x, y, 'text-anchor': o.anchor ?? 'middle', class: o.cls, transform: o.rotate ? `rotate(${o.rotate} ${x} ${y})` : undefined })}>${s}</text>`,
  // cls may be a string or (row, col) => string; ghost dots are outlines only
  dots: ({ x = 0, y = 0, rows, cols, gap = 24, r = 7, cls = 'ink' }) => Array.from({ length: rows * cols }, (_, i) => { const R = Math.floor(i / cols), C = i % cols; return `<circle${at({ cx: x + C * gap, cy: y + R * gap, r, class: typeof cls === 'function' ? cls(R, C) : cls })}/>`; }),
  grid: ({ x = 0, y = 0, rows, cols, size = 24, cls = 'none s-ink' }) => Array.from({ length: rows * cols }, (_, i) => { const R = Math.floor(i / cols), C = i % cols; return `<rect${at({ x: x + C * size, y: y + R * size, width: size, height: size, class: typeof cls === 'function' ? cls(R, C) : cls })}/>`; }),
  // square bracket along a segment, with a label outside it. side: top bottom left right
  brace: (x1, y1, x2, y2, label, side = 'top') => {
    const k = 6, v = side === 'left' || side === 'right', s = side === 'top' || side === 'left' ? -1 : 1;
    const d = v ? `M${x1} ${y1}h${s * k}V${y2}h${-s * k}` : `M${x1} ${y1}v${s * k}H${x2}v${-s * k}`;
    const tx = v ? x1 + s * 14 : (x1 + x2) / 2, ty = v ? (y1 + y2) / 2 + 5 : y1 + (s < 0 ? -13 : 24);
    return `<path${at({ d, class: 'none s-ink' })}/>` + (label ? helpers.text(tx, ty, label, { anchor: v ? (s < 0 ? 'end' : 'start') : 'middle' }) : '');
  },
  // isometric block of unit cubes. (x,y) is the front-bottom corner on screen; cls (i,j,k) => fill class of that cube
  cubes: ({ x = 0, y = 0, w, d, h, size = 24, cls = 'paper', lift = () => [0, 0] }) => {
    const c = Math.cos(Math.PI / 6) * size, s = size / 2, out = [];
    const P = (i, j, k) => [x + (i - j) * c, y - (i + j) * s - k * size];
    for (let k = 0; k < h; k++) for (let i = w - 1; i >= 0; i--) for (let j = d - 1; j >= 0; j--) {
      const [lx, ly] = lift(i, j, k), q = (...p) => { const [a, b] = P(...p); return [a + lx, b + ly]; }, f = typeof cls === 'function' ? cls(i, j, k) : cls;
      out.push(helpers.poly([q(i, j, k), q(i + 1, j, k), q(i + 1, j, k + 1), q(i, j, k + 1)], f + ' s-line side-b'));
      out.push(helpers.poly([q(i, j, k), q(i, j + 1, k), q(i, j + 1, k + 1), q(i, j, k + 1)], f + ' s-line side-a'));
      out.push(helpers.poly([q(i, j, k + 1), q(i + 1, j, k + 1), q(i + 1, j + 1, k + 1), q(i, j + 1, k + 1)], f + ' s-line'));
    }
    return out;
  },
};
export function draw(code, where) {
  try { return new Function(...Object.keys(helpers), code)(...Object.values(helpers)); }
  catch (e) { throw Error(`${where}: figure failed: ${e.message}`); }
}
