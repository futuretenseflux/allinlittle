// Turns content/ into a static site in dist/: the shelf (All in Little) at the top, the book in dist/mathematics/,
// and the styles, scripts and fonts they share beside the shelf. No framework: one HTML file per page.
import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';
import katex from 'katex';
import { draw } from './src/draw.mjs';

const here = import.meta.dirname, root = path.dirname(here);
const at = (...p) => path.join(root, ...p);      // from the project root
const eng = (...p) => path.join(here, ...p);     // from engine/
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// the series name keeps its last words, "in Little", in italic wherever it is set
const little = s => esc(s).replace(/in Little$/, '<em>in Little</em>');

// ---------- markdown ----------
const macros = { '\\red': '\\htmlClass{t-red}{#1}', '\\blue': '\\htmlClass{t-blue}{#1}', '\\gold': '\\htmlClass{t-gold}{#1}' };
const md = new MarkdownIt({ html: true, typographer: true });
const tex = (src, displayMode) => katex.renderToString(src, { displayMode, macros: { ...macros }, trust: true, strict: 'ignore', throwOnError: true });
md.inline.ruler.before('escape', 'math', (state, silent) => {
  const m = /^\$\$([\s\S]+?)\$\$|^\$((?:\\.|[^$\\])+)\$/.exec(state.src.slice(state.pos));
  if (!m || (m[2] && /^\s|\s$/.test(m[2]))) return false;
  if (!silent) state.push('html_inline', '', 0).content = m[2] && m[2].length < 15 ? `<span class="nw">${tex(m[2], false)}</span>` : tex(m[1] ?? m[2], !!m[1]);
  state.pos += m[0].length;
  return true;
});
md.block.ruler.before('paragraph', 'mathblock', (state, start, end, silent) => {
  const line = n => state.src.slice(state.bMarks[n] + state.tShift[n], state.eMarks[n]);
  if (!line(start).startsWith('$$')) return false;
  let n = start, text = line(start);
  while (!/\$\$[.,;]?\s*$/.test(text.slice(2)) && ++n < end) text += '\n' + line(n);
  if (n >= end) return false;
  if (silent) return true;
  const t = state.push('html_block', '', 0); t.content = `<div class="display">${tex(text.trim().replace(/^\$\$/, '').replace(/\$\$[.,;]?$/, ''), true)}</div>\n`;
  state.line = n + 1;
  return true;
}, { alt: ['paragraph', 'blockquote', 'list'] });

const GLYPH = {
  circle: '<svg class="glyph red" viewBox="0 0 20 20" role="img" aria-label="circle"><circle cx="10" cy="10" r="8.4"/></svg>',
  square: '<svg class="glyph blue" viewBox="0 0 20 20" role="img" aria-label="square"><rect x="2.2" y="2.2" width="15.6" height="15.6"/></svg>',
  triangle: '<svg class="glyph gold" viewBox="0 0 20 20" role="img" aria-label="triangle"><path d="M10 1.4 19 18H1z"/></svg>',
};
md.inline.ruler.before('emphasis', 'book', (state, silent) => {
  const rest = state.src.slice(state.pos);
  let m;
  if ((m = /^:(circle|square|triangle):/.exec(rest))) {
    if (!silent) state.push('html_inline', '', 0).content = GLYPH[m[1]];
  } else if ((m = /^\{(red|blue|gold|sc|term):\s*([^{}]+)\}/.exec(rest))) {
    if (!silent) {
      const tag = m[1] === 'term' ? 'dfn' : 'span', cls = { sc: 'sc', term: '' }[m[1]] ?? 't-' + m[1];
      state.push('html_inline', '', 0).content = `<${tag}${cls ? ` class="${cls}"` : ''}>${md.renderInline(m[2], state.env)}</${tag}>`;
    }
  } else return false;
  state.pos += m[0].length;
  return true;
});

// ---------- directives  :::name key=val "quoted" ... ::: ----------
function parseArgs(s) {
  const a = { _: [] };
  for (const m of s.matchAll(/([\w-]+)=(?:"([^"]*)"|(\S+))|"([^"]*)"|(\S+)/g))
    m[1] ? (a[m[1]] = m[2] ?? m[3]) : a._.push(m[4] ?? m[5]);
  return a;
}
function tree(src, file) {
  const top = { name: 'root', kids: [] }, stack = [top];
  let buf = [], fence = null;
  const flush = () => { if (buf.length) stack.at(-1).kids.push(buf.join('\n')); buf = []; };
  src.split('\n').forEach((line, i) => {
    const f = /^(`{3,})/.exec(line);
    if (f) fence = fence ? (line.startsWith(fence) ? null : fence) : f[1];
    const open = !fence && /^:::\s*([a-z]+)\s*(.*)$/.exec(line);
    if (open) { flush(); const n = { name: open[1], args: parseArgs(open[2]), kids: [], line: i + 1 }; stack.at(-1).kids.push(n); stack.push(n); }
    else if (!fence && /^:::\s*$/.test(line)) { flush(); if (stack.length < 2) throw Error(`${file}:${i + 1} stray :::`); stack.pop(); }
    else buf.push(line);
  });
  flush();
  if (stack.length > 1) throw Error(`${file}:${stack.at(-1).line} :::${stack.at(-1).name} never closed`);
  return top;
}
const raw = n => n.kids.map(k => typeof k === 'string' ? k : '').join('\n').trim();
const fenced = (text) => { const m = /```(\w*)\n([\s\S]*?)```/.exec(text); return m ? { lang: m[1], code: m[2].trimEnd(), rest: (text.slice(0, m.index) + text.slice(m.index + m[0].length)).trim() } : { code: '', rest: text }; };

function render(node, ctx) {
  return node.kids.map(k => typeof k === 'string' ? md.render(k) : block(k, ctx)).join('');
}
function block(n, ctx) {
  const inner = () => render(n, ctx), a = n.args;
  switch (n.name) {
    case 'try': {
      const id = `${ctx.unit}-${a._[0]}`; ctx.tries.push(id);
      const parts = n.kids.filter(k => k.name && ['hint', 'solution', 'taught'].includes(k.name));
      const body = render({ kids: n.kids.filter(k => !parts.includes(k)) }, ctx);
      const hints = parts.filter(p => p.name === 'hint'), sol = parts.find(p => p.name === 'solution'), taught = parts.find(p => p.name === 'taught');
      if (!sol) throw Error(`${ctx.file}: ${id} has no solution`);
      const hidden = hints.map((h, i) => `<div class="hint" hidden><span class="run">${['A nudge', 'The idea', 'The first step'][i] ?? 'Further'}.</span> ${render(h, ctx)}</div>`).join('')
        + `<div class="solution" hidden><span class="run">Solution.</span> ${render(sol, ctx)}${taught ? `<div class="taught">${render(taught, ctx)}</div>` : ''}</div>`;
      const ans = a.answer ? `<label class="blank"><span>${esc(a.ask ?? 'Your answer')}</span><input autocomplete="off" spellcheck="false" inputmode="${a.mode ?? 'text'}" data-answer="${esc(a.answer)}"><output></output></label>` : '';
      return `<section class="try" id="${id}" data-hints="${hints.length}"><div class="statement">${body}</div>${ans}`
        + `<div class="tools"><button data-do="hint">${hints.length ? 'a nudge' : ''}</button><button data-do="solution">the solution</button><button data-do="write">write it out</button><button data-do="done" aria-pressed="false">mark as done</button></div>`
        + `<textarea class="paper" rows="6" hidden aria-label="Your working"></textarea>${hidden}</section>`;
    }
    case 'aside': return `<aside class="note">${inner()}</aside>`;
    case 'line': return `<div class="oneline">${inner()}</div>`;
    case 'law': return `<div class="law">${a._[0] ? `<span class="law-name">${md.renderInline(a._.join(' '))}</span>` : ''}${inner()}</div>`;
    case 'theorem': return `<div class="theorem">${a._[0] ? `<p class="theorem-name">${md.renderInline(a._.join(' '))}</p>` : ''}${inner()}</div>`;
    case 'proof': return `<div class="proof">${inner()}</div>`;
    case 'move': return `<section class="move"><p class="move-name">${esc(a._.join(' '))}</p>${inner()}</section>`;
    case 'ledger': return `<section class="ledger">${inner()}</section>`;
    case 'gate': return `<details class="gate"><summary>If you know this already</summary>${inner()}</details>`;
    case 'answers': return `<details class="answers"><summary>answers</summary>${inner()}</details>`;
    case 'figure': {
      const text = raw(n), f = fenced(text);
      let svg = f.code, cap = f.rest;
      if (f.lang === 'fig') svg = draw(f.code, `${ctx.file}:${n.line}`);
      else if (f.lang !== 'svg') { const m = /<svg[\s\S]*<\/svg>/.exec(text); if (!m) throw Error(`${ctx.file}:${n.line} figure without svg`); svg = m[0]; cap = text.replace(svg, '').trim(); }
      return `<figure class="${esc(a.class ?? '')}">${svg}${cap ? `<figcaption>${md.renderInline(cap)}</figcaption>` : ''}</figure>`;
    }
    case 'widget': {
      const { _, ...props } = a; ctx.widgets.add(_[0]);
      if (![at('spaces', ctx.space, 'widgets'), eng('widgets')].some(d => fs.existsSync(path.join(d, _[0] + '.js')))) throw Error(`${ctx.file}:${n.line} no widget ${_[0]}`);
      return `<figure class="widget" data-widget="${_[0]}" data-props="${esc(JSON.stringify(props))}"><div class="stage"></div><figcaption>${inner()}</figcaption></figure>`;
    }
    case 'python': case 'lean': {
      const f = fenced(raw(n));
      return `<figure class="code" data-lang="${n.name}"><textarea spellcheck="false" rows="${f.code.split('\n').length}" aria-label="${n.name} code">${esc(f.code)}</textarea><div class="tools"><button data-do="run">${n.name === 'lean' ? 'check it in Lean' : 'run'}</button><button data-do="reset">reset</button></div><div class="out" aria-live="polite"></div>${f.rest ? `<figcaption>${md.renderInline(f.rest)}</figcaption>` : ''}</figure>`;
    }
    case 'center': return `<div class="center">${inner()}</div>`;
    default: throw Error(`${ctx.file}:${n.line} unknown directive :::${n.name}`);
  }
}

// ---------- the book ----------
const roman = n => ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][n];
const words = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen'];

function load(space) {
  const outline = JSON.parse(fs.readFileSync(at('spaces', space, 'outline.json'), 'utf8'));
  const pages = [];
  for (const book of outline.books) book.chapters.forEach((ch, i) => {
    ch.n = i + 1; ch.book = book; ch.pages = [];
    const dir = at('spaces', space, 'content', ch.id);
    if (!fs.existsSync(dir)) return;
    for (const f of fs.readdirSync(dir).filter(f => /^\d+.*\.md$/.test(f)).sort()) {
      const text = fs.readFileSync(path.join(dir, f), 'utf8');
      const m = /^---\n([\s\S]*?)\n---\n/.exec(text);
      const meta = Object.fromEntries((m?.[1] ?? '').split('\n').filter(Boolean).map(l => { const j = l.indexOf(':'); return [l.slice(0, j).trim(), l.slice(j + 1).trim()]; }));
      const page = { chapter: ch, title: meta.title, body: text.slice(m?.[0].length ?? 0), file: `spaces/${space}/content/${ch.id}/${f}`, n: ch.pages.length + 1 };
      page.url = `${ch.id}-${String(page.n).padStart(2, '0')}.html`;
      ch.pages.push(page); pages.push(page); page.folio = pages.length;
    }
  });
  return { outline, pages };
}

function shell({ title, body, cls = '', head = '', prev, next, read = 0, left = 0, unwritten = 0, attrs = '', up = '../' }) {
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title>
<link rel="stylesheet" href="${up}katex/katex.min.css"><link rel="stylesheet" href="${up}style.css">
<link rel="preload" href="${up}fonts/literata-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>try{var t=localStorage.lamp;if(t)document.documentElement.dataset.lamp=t}catch(e){}addEventListener('pagereveal',function(e){if(e.viewTransition)e.viewTransition.types.add(sessionStorage.turn||'next')})</script>
${prev ? `<link rel="prev" href="${prev}">` : ''}${next ? `<link rel="next" href="${next}"><link rel="prefetch" href="${next}">` : ''}
<script type="module" src="${up}reader.js"></script></head>
<body class="${cls}" ${attrs} style="--read:${read};--left:${left};--unwritten:${unwritten}">
<div class="leaves read" aria-hidden="true"></div><div class="leaves left" aria-hidden="true"></div>
${head}${body}
<svg width="0" height="0" aria-hidden="true" style="position:absolute"><filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.7"/></filter></svg>
</body></html>`;
}

const lamp = '<button class="lamp" data-do="lamp" aria-label="Switch between paper and night"><svg viewBox="0 0 20 20" width="15" height="15"><circle cx="10" cy="10" r="8" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M10 2a8 8 0 0 1 0 16z" fill="currentColor"/></svg></button>';

const dist = at('dist');
const spaceNames = () => fs.readdirSync(at('spaces')).filter(d => fs.existsSync(at('spaces', d, 'outline.json'))).sort();

// Everything the spaces share: styles, reader, kit, fonts, math type.
function assets() {
  fs.mkdirSync(dist, { recursive: true });
  const cp = (a, b) => fs.cpSync(a, path.join(dist, b), { recursive: true });
  for (const f of ['style.css', 'reader.js', 'kit.js', 'expr.js']) cp(eng('src', f), f);
  const nm = (...p) => at('node_modules', ...p);
  fs.mkdirSync(path.join(dist, 'fonts'), { recursive: true }); for (const s of ['normal', 'italic']) for (const r of ['latin', 'latin-ext']) cp(nm(`@fontsource-variable/literata/files/literata-${r}-opsz-${s}.woff2`), `fonts/literata-${r}-opsz-${s}.woff2`);
  fs.mkdirSync(path.join(dist, 'katex'), { recursive: true }); cp(nm('katex/dist/katex.min.css'), 'katex/katex.min.css'); cp(nm('katex/dist/katex.mjs'), 'katex/katex.mjs'); cp(nm('katex/dist/fonts'), 'katex/fonts');
}

// One space (one book) into dist/<space>/.  Returns what the shelf needs.
function buildSpace(slug, errors) {
  const { outline, pages } = load(slug), out = path.join(dist, slug);
  fs.mkdirSync(out, { recursive: true });
  // widgets: the engine's shared ones, then the space's own, side by side so they can import each other
  fs.rmSync(path.join(out, 'widgets'), { recursive: true, force: true });
  fs.cpSync(eng('widgets'), path.join(out, 'widgets'), { recursive: true });
  if (fs.existsSync(at('spaces', slug, 'widgets'))) fs.cpSync(at('spaces', slug, 'widgets'), path.join(out, 'widgets'), { recursive: true });

  const chapters = outline.books.flatMap(b => b.chapters), total = chapters.length;
  const missing = chapters.find(c => !c.pages.length);
  const stack = (folio) => ({ read: folio, left: pages.length - folio, unwritten: chapters.filter(c => !c.pages.length).length });

  for (const p of pages) {
    const ch = p.chapter, ctx = { unit: ch.id, space: slug, file: p.file, tries: [], widgets: new Set() };
    let html;
    try { html = render(tree(p.body, p.file), ctx); } catch (e) { errors.push(`${p.file}: ${e.message}`); html = `<pre class="no">${esc(e.message)}</pre>`; }
    const opener = p.n === 1 ? `<header class="opener"><p class="opener-n">Chapter ${words[ch.n] ?? ch.n}</p><h1>${md.renderInline(ch.title)}</h1></header>` : '';
    const scene = p.title && p.n > 1 ? `<h2 class="scene">${md.renderInline(p.title)}</h2>` : '';
    const prev = pages[p.folio - 2]?.url ?? 'index.html', next = pages[p.folio]?.url ?? 'end.html';
    const head = `<header class="running"><a href="index.html#b${ch.book.n}">${esc(ch.book.title)}</a><a href="index.html#${ch.id}">${p.n === 1 ? '' : esc(ch.title)}</a>${lamp}</header>`;
    const foot = `<nav class="folio" aria-label="Pages"><a class="turn prev" href="${prev}" rel="prev" aria-label="Previous page">←</a><span>${p.folio}</span><a class="turn next" href="${next}" rel="next" aria-label="Next page">→</a></nav>`;
    fs.writeFileSync(path.join(out, p.url), shell({
      title: `${p.title ?? ch.title} · ${ch.title}`, cls: p.n === 1 ? 'page first' : 'page', head, prev, next, ...stack(p.folio),
      attrs: `data-page="${p.url}" data-folio="${p.folio}"`, body: `<main>${opener}${scene}<article>${html}</article></main>${foot}`,
    }));
  }

  // cover and contents
  const toc = outline.books.map(b => {
    const any = b.chapters.some(c => c.pages.length);
    return `<details class="toc-book" id="b${b.n}" ${any ? 'open' : ''}><summary><span class="num">${roman(b.n)}</span><span class="bt">${esc(b.title)}</span><span class="q">${esc(b.question)}</span></summary><ol>${b.chapters.map(c => c.pages.length
      ? `<li id="${c.id}" class="written"><a href="${c.pages[0].url}"><span>${md.renderInline(c.title)}</span><i></i><span class="pp">${c.pages[0].folio}</span></a></li>`
      : `<li id="${c.id}"><span>${md.renderInline(c.title)}</span></li>`).join('')}</ol></details>`;
  }).join('');
  const begin = pages[0]?.url ?? `#b${outline.books[0].n}`;
  const coverFile = at('spaces', slug, 'cover.fig');
  const cover = fs.existsSync(coverFile) ? draw(fs.readFileSync(coverFile, 'utf8'), `${slug}/cover.fig`) : '';
  fs.writeFileSync(path.join(out, 'index.html'), shell({
    title: outline.title, cls: 'cover', ...stack(0), prev: '../index.html',
    head: `<header class="running"><a href="../index.html">${little(outline.series)}</a><span></span>${lamp}</header>`, next: begin,
    body: `<main><section class="title-page"><h1>${little(outline.title)}</h1><p class="sub">${esc(outline.subtitle)}</p><div class="plate">${cover}</div><p class="begin"><a${pages.length ? ' data-continue' : ''} href="${begin}">${pages.length ? 'Begin' : 'Contents'}</a></p></section><section class="contents"><h2>Contents</h2>${toc}</section></main>`,
  }));
  fs.writeFileSync(path.join(out, 'end.html'), shell({
    title: 'To be continued', cls: 'page end', prev: pages.at(-1)?.url, ...stack(pages.length),
    head: `<header class="running"><a href="index.html">Contents</a><span></span>${lamp}</header>`,
    body: `<main><article><p class="center-mark">❧</p><p>The written pages stop here. ${missing ? `Next comes <em>${md.renderInline(missing.title)}</em>, chapter ${missing.n} of <em>${esc(missing.book.title)}</em>.` : ''}</p>${missing ? `<p>To have it written, say to Claude Code:</p><p class="ask"><code>write chapter ${missing.id} of ${slug}</code></p>` : ''}</article></main><nav class="folio"><a class="turn prev" href="${pages.at(-1)?.url}" rel="prev" aria-label="Previous page">←</a><span></span><span></span></nav>`,
  }));
  const keep = new Set([...pages.map(p => p.url), 'index.html', 'end.html']);
  for (const f of fs.readdirSync(out)) if (f.endsWith('.html') && !keep.has(f)) fs.rmSync(path.join(out, f), { force: true });
  return { slug, outline, cover, first: pages[0]?.url ?? 'index.html', pages: pages.length, written: chapters.filter(c => c.pages.length).length, total };
}

export function build() {
  const t0 = Date.now(), errors = [], names = spaceNames();
  assets();
  const spaces = names.map(n => buildSpace(n, errors));
  for (const d of fs.readdirSync(dist, { withFileTypes: true })) if (d.isDirectory() && !['fonts', 'katex', ...names].includes(d.name)) fs.rmSync(path.join(dist, d.name), { recursive: true, force: true });

  // the shelf: pointing at a book slips its space into the name of the series
  const series = spaces[0].outline.series, [first, ...rest] = series.split(' ');
  const slips = spaces.map(x => `<span class="slip" data-space="${x.slug}" aria-hidden="true"><span>${esc(x.outline.space)}</span></span>`).join('');
  const shows = spaces.map(x => `.home:has(.shelf [data-space="${x.slug}"] a:is(:hover, :focus-visible)) .slip[data-space="${x.slug}"] { grid-template-columns: 1fr; margin-left: 0; opacity: 1 }`).join('\n');
  const books = spaces.map(x => `<li data-space="${x.slug}"><a class="little" data-turn="open" href="${x.slug}/index.html" aria-label="${esc(x.outline.title)}"><b>${little(x.outline.title)}</b><span class="plate">${x.cover}</span></a><p><a data-turn="open" href="${x.slug}/index.html">${esc(x.outline.space)}</a></p><p class="place"><a${x.pages ? ` data-continue="${x.slug}/"` : ''} data-turn="open" href="${x.slug}/${x.first}">${x.pages ? 'Begin' : 'Planned'}</a></p></li>`).join('');
  fs.writeFileSync(path.join(dist, 'index.html'), shell({
    title: series, cls: 'home', up: '', next: `${spaces[0].slug}/index.html`,
    head: `<header class="running"><span></span><span></span>${lamp}</header><style>@media (min-width: 70rem) {\n${shows}\n}</style>`,
    body: `<main><h1 aria-label="${esc(series)}"><span>${esc(first)}</span>${slips}<em>${esc(rest.join(' '))}</em></h1>
<blockquote>Teaching all that read to know<br>The quintessence of every sprite<br>Heaven would in little show.<cite>As You Like It</cite></blockquote>
<ul class="shelf">${books}<li><div class="little to-come">More coming soon</div></li></ul></main>`,
  }));
  for (const f of fs.readdirSync(dist)) if (f.endsWith('.html') && f !== 'index.html') fs.rmSync(path.join(dist, f), { force: true });
  for (const e of errors) { console.error('ERROR', e); process.exitCode = 1; }
  return spaces.map(x => `${x.slug}: ${x.pages} pages, ${x.written} of ${x.total} chapters`).join('; ') + `, ${Date.now() - t0} ms`;
}
if (process.argv[1] === import.meta.filename) console.log(build());
