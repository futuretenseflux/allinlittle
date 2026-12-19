import * as kit from './kit.js';
import { check } from './expr.js';
const $ = (s, n = document) => n.querySelector(s), $$ = (s, n = document) => [...n.querySelectorAll(s)];
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem('book:' + k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem('book:' + k, JSON.stringify(v)); } catch { } },
};

// ---- where you are ----
// A cover and its link on the shelf share a book directory, even under a Pages subpath.
const placeKey = href => 'place:' + new URL('.', new URL(href, document.baseURI)).pathname;
const page = document.body.dataset.page;
if (page) store.set(placeKey(page), { url: page, folio: document.body.dataset.folio });
for (const cont of $$('[data-continue]')) {
  const key = placeKey(cont.href);
  let place = store.get(key);
  if (!place && document.body.classList.contains('cover')) {
    // Migrate a pre-space bookmark only if this cover lists its chapter.
    const old = store.get('place');
    const unit = old?.url?.match(/^([\w.]+)-\d+\.html$/)?.[1];
    if (unit && document.getElementById(unit)?.classList.contains('written')) {
      store.set(key, old);
      place = old;
    }
  }
  if (place && +place.folio > 1) {
    cont.href = cont.dataset.continue + place.url;
    cont.textContent = `Continue at page ${place.folio}`;
  }
}
const target = location.hash && document.getElementById(location.hash.slice(1))?.closest('details'); if (target) target.open = true;

// ---- turning pages ----
const link = r => $(`.turn[rel=${r}]`)?.href ?? $(`link[rel=${r}]`)?.href;
const turn = r => { const h = link(r); if (h) { sessionStorage.turn = r; location.href = h; } };
document.addEventListener('click', e => { const a = e.target.closest('.turn, [data-turn]'); if (a) sessionStorage.turn = a.dataset.turn ?? a.rel; });
document.addEventListener('keydown', e => {
  if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey || e.target.closest('input,textarea,[role=slider],select')) return;
  if (e.key === 'ArrowRight') turn('next'); else if (e.key === 'ArrowLeft') turn('prev'); else if (e.key === 'c') location.href = 'index.html';
});
let touch;
document.addEventListener('touchstart', e => { touch = e.touches.length === 1 && !e.target.closest('.widget,.code,input,textarea,.katex-display') ? [e.touches[0].clientX, e.touches[0].clientY] : null; }, { passive: true });
document.addEventListener('touchend', e => { if (!touch) return; const dx = e.changedTouches[0].clientX - touch[0], dy = e.changedTouches[0].clientY - touch[1]; if (Math.abs(dx) > 70 && Math.abs(dx) > 2.5 * Math.abs(dy)) turn(dx < 0 ? 'next' : 'prev'); }, { passive: true });

// ---- lamp ----
$('[data-do=lamp]')?.addEventListener('click', () => {
  const root = document.documentElement, dark = (root.dataset.lamp ?? (matchMedia('(prefers-color-scheme: dark)').matches ? 'night' : 'paper')) === 'night';
  root.dataset.lamp = dark ? 'paper' : 'night'; try { localStorage.lamp = root.dataset.lamp; } catch { }
});

// ---- problems ----
const grow = t => { t.style.height = 'auto'; t.style.height = t.scrollHeight + 2 + 'px'; };
for (const p of $$('.try')) {
  const id = p.id, hints = $$('.hint', p), sol = $('.solution', p), paper = $('.paper', p), btn = d => $(`[data-do=${d}]`, p);
  let shown = 0;
  const done = v => { btn('done').setAttribute('aria-pressed', v); btn('done').textContent = v ? 'done ✓' : 'mark as done'; p.classList.toggle('is-done', v); const all = store.get('done', {}); v ? all[id] = 1 : delete all[id]; store.set('done', all); };
  done(!!store.get('done', {})[id]);
  if (!hints.length) btn('hint').remove();
  btn('hint')?.addEventListener('click', () => { hints[shown++].hidden = false; const b = btn('hint'); if (shown >= hints.length) b.remove(); else b.textContent = ['', 'the idea', 'the first step'][shown] ?? 'more'; });
  btn('solution').addEventListener('click', () => { sol.hidden = !sol.hidden; btn('solution').textContent = sol.hidden ? 'the solution' : 'hide the solution'; });
  btn('done').addEventListener('click', () => done(btn('done').getAttribute('aria-pressed') !== 'true'));
  paper.value = store.get('work:' + id, '');
  const openPaper = () => { paper.hidden = false; grow(paper); };
  if (paper.value) openPaper();
  btn('write').addEventListener('click', () => { if (paper.hidden) { openPaper(); paper.focus(); } else paper.hidden = true; });
  paper.addEventListener('input', () => { grow(paper); store.set('work:' + id, paper.value); });
  const inp = $('input[data-answer]', p);
  if (inp) {
    const judge = () => { const o = $('output', p); if (!inp.value.trim()) return void (o.textContent = ''); const ok = check(inp.value, inp.dataset.answer); o.textContent = ok ? 'Yes.' : 'Not that.'; o.className = ok ? 'yes' : 'no'; if (ok) done(true); };
    inp.addEventListener('change', judge); inp.addEventListener('input', () => { $('output', p).textContent = ''; });
  }
}

// ---- widgets ----
const wake = async f => { try { await (await import(new URL(`widgets/${f.dataset.widget}.js`, document.baseURI))).default($('.stage', f), JSON.parse(f.dataset.props), kit); } catch (e) { console.error(e); $('.stage', f).textContent = 'This figure could not be drawn.'; } };
const see = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { see.unobserve(e.target); wake(e.target); } }), { rootMargin: '400px' });
$$('[data-widget]').forEach(f => see.observe(f));

// ---- code ----
const PY = 'https://cdn.jsdelivr.net/pyodide/v0.28.0/full/';
let py;
const python = () => py ??= import(PY + 'pyodide.mjs').then(m => m.loadPyodide({ indexURL: PY })).catch(e => { py = null; throw e; });
for (const f of $$('.code')) {
  const t = $('textarea', f), out = $('.out', f), first = t.value, run = $('[data-do=run]', f);
  const go = async () => {
    if (f.dataset.lang === 'lean') {
      const src = 'https://live.lean-lang.org/#code=' + encodeURIComponent(t.value);
      out.replaceChildren(kit.H('iframe', { src, title: 'Lean', loading: 'lazy' }), kit.H('p', { class: 'say' }, kit.H('a', { href: src, target: '_blank', rel: 'noopener' }, 'open in its own window')));
      return;
    }
    run.disabled = true; out.textContent = py ? '' : 'Fetching Python, once…';
    try {
      const p = await python(); out.textContent = ''; const pre = kit.H('pre'); out.append(pre);
      p.setStdout({ batched: s => pre.append(s + '\n') }); p.setStderr({ batched: s => pre.append(s + '\n') });
      await p.runPythonAsync(t.value);
    } catch (e) { out.replaceChildren(kit.H('pre', { class: 'no' }, String(e.message ?? e).trim().split('\n').slice(-3).join('\n'))); }
    run.disabled = false;
  };
  run.addEventListener('click', go);
  t.addEventListener('keydown', e => { if (e.key === 'Enter' && (e.shiftKey || e.ctrlKey || e.metaKey)) { e.preventDefault(); go(); } });
  t.addEventListener('input', () => { t.rows = t.value.split('\n').length; });
  $('[data-do=reset]', f).addEventListener('click', () => { t.value = first; t.rows = first.split('\n').length; out.replaceChildren(); });
}
