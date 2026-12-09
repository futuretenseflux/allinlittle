// Shared tools for widgets. A widget is src/widgets/NAME.js:  export default (stage, props, kit) => {...}
const NS = 'http://www.w3.org/2000/svg';
const put = (n, attrs, kids) => {
  for (const [k, v] of Object.entries(attrs ?? {})) k.startsWith('on') ? n.addEventListener(k.slice(2), v) : v === false || v == null ? n.removeAttribute(k) : n.setAttribute(k, v);
  n.append(...kids.flat(Infinity).filter(x => x != null && x !== false)); return n;
};
export const S = (tag, attrs, ...kids) => put(document.createElementNS(NS, tag), attrs, kids);
export const H = (tag, attrs, ...kids) => put(document.createElement(tag), attrs, kids);
// an svg that scales to the column; set it once and replace its children as state changes
export const board = (w, h, label) => S('svg', { viewBox: `0 0 ${w} ${h}`, style: `--w:${w}`, role: 'img', 'aria-label': label ?? '' });
// A number inside a sentence that can be dragged, or changed with the arrow keys.
export function scrub({ value, min, max, step = 1, label, onChange, color }) {
  const n = H('span', { class: 'scrub' + (color ? ' t-' + color : ''), role: 'slider', tabindex: 0, 'aria-valuemin': min, 'aria-valuemax': max, 'aria-label': label ?? 'number' });
  const set = (v, quiet) => { v = Math.max(min, Math.min(max, Math.round(v / step) * step)); if (v === n.value && !quiet) return; n.value = v; n.textContent = v; n.setAttribute('aria-valuenow', v); if (!quiet) onChange?.(v); };
  n.set = v => set(v); set(value, true);
  n.addEventListener('pointerdown', e => {
    e.preventDefault(); n.focus(); n.setPointerCapture(e.pointerId);
    const x0 = e.clientX, v0 = n.value, per = Math.max(6, Math.min(22, 260 * step / (max - min || 1)));
    const move = m => set(v0 + step * Math.round((m.clientX - x0) / per));
    n.addEventListener('pointermove', move);
    n.addEventListener('lostpointercapture', () => n.removeEventListener('pointermove', move), { once: true });
  });
  n.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (d) { e.preventDefault(); e.stopPropagation(); set(n.value + d * step); } });
  return n;
}
// a word in a sentence that does something when pressed
export const word = (text, onclick) => H('button', { class: 'word', type: 'button', onclick }, text);
// the sentence under a widget that holds its controls
export const say = (...parts) => H('p', { class: 'say' }, ...parts);
// drag an svg node; fn gets the pointer in svg coordinates
export function drag(node, svg, fn, onEnd) {
  node.style.cursor = 'grab'; node.style.touchAction = 'none';
  const pt = e => { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse()); return [p.x, p.y]; };
  node.addEventListener('pointerdown', e => {
    e.preventDefault(); node.setPointerCapture(e.pointerId);
    const move = m => fn(...pt(m));
    node.addEventListener('pointermove', move);
    node.addEventListener('lostpointercapture', () => { node.removeEventListener('pointermove', move); onEnd?.(); }, { once: true });
  });
}
// animate t from 0 to 1
export function tween(ms, fn) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return fn(1);
  const t0 = performance.now(), ease = t => t * t * (3 - 2 * t);
  const step = now => { const t = Math.min(1, Math.max(0, (now - t0) / ms)); fn(ease(t)); if (t < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
let katex;
export async function tex(node, src, display = false) {
  katex ??= import('./katex/katex.mjs').then(m => m.default);
  (await katex).render(src, node, { displayMode: display, throwOnError: false, trust: true, strict: 'ignore', macros: { '\\red': '\\htmlClass{t-red}{#1}', '\\blue': '\\htmlClass{t-blue}{#1}', '\\gold': '\\htmlClass{t-gold}{#1}' } });
}
export const rand = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
export const pick = list => list[Math.floor(Math.random() * list.length)];
