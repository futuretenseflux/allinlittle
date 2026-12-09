// Scales. :::widget drill set=T01.02 n=10 minutes=15   loads drills/T01.02.js, which exports an array of () => ({ q: 'TeX', a: 'answer' })
import { check } from '../../expr.js';
export default async function (stage, props, { H, word, say, tex, pick }) {
  const makers = (await import(`./drills/${props.set}.js`)).default, n = +(props.n ?? 10), limit = +(props.minutes ?? 15) * 60;
  const box = H('div', { class: 'drill' }); stage.append(box);
  let i, right, t0, seen;
  const rest = (...msg) => box.replaceChildren(say(...msg, word(i ? 'play them again' : `play ${n} scales`, start), i ? '.' : `, ${props.minutes ?? 15} minutes, no mistakes.`));
  function start() { i = 0; right = 0; seen = new Set(); t0 = Date.now(); ask(); }
  async function ask() {
    if (i === n) { const s = Math.round((Date.now() - t0) / 1000), time = `${Math.floor(s / 60)} min ${s % 60} s`; return rest(right === n && s <= limit ? `All ${n}, in ${time}. You are through the gate. ` : `${right} of ${n}, in ${time}. `); }
    let it, tries = 0; do it = pick(makers)(); while (seen.has(it.q) && tries++ < 20); seen.add(it.q);
    const q = H('div', { class: 'q' }), inp = H('input', { autocomplete: 'off', spellcheck: 'false', 'aria-label': 'answer' }), out = H('output');
    const go = async e => {
      e.preventDefault(); if (!inp.value.trim()) return;
      if (form.dataset.wrong) { i++; return ask(); }
      if (check(inp.value, it.a)) { right++; i++; return ask(); }
      form.dataset.wrong = 1; inp.readOnly = true; out.className = 'no'; out.textContent = ' It is ' + (it.show ?? it.a.split(' | ')[0]) + '. Press enter.';
    };
    const form = H('form', { onsubmit: go }, q, inp, out, say(`${i + 1} of ${n}`));
    box.replaceChildren(form); await tex(q, it.q, true); inp.focus({ preventScroll: true });
  }
  i = 0; rest();
}
