// Screenshots and errors.   node check.mjs OUTDIR [page.html ...]
import { chromium } from 'playwright';
import fs from 'node:fs';
const [out, ...names] = process.argv.slice(2), base = process.env.BASE ?? 'http://localhost:4321/';
const list = names.length ? names : fs.readdirSync(new URL('../dist', import.meta.url), { recursive: true }).filter(f => f.endsWith('.html'));
const b = await chromium.launch();
let bad = 0;
for (const [tag, size, scheme] of [['wide', { width: 1360, height: 900 }, 'light'], ['phone', { width: 390, height: 844 }, 'light'], ['night', { width: 1360, height: 900 }, 'dark']]) {
  if (process.env.ONLY && !process.env.ONLY.split(',').includes(tag)) continue;
  const p = await b.newPage({ viewport: size, colorScheme: scheme });
  for (const n of list) {
    const errs = []; const h1 = e => errs.push(e.message ?? e), h2 = m => m.type() === 'error' && errs.push(m.text());
    p.on('pageerror', h1); p.on('console', h2);
    await p.goto(base + n); await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); }); await p.waitForTimeout(300);
    const over = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (over > 1) errs.push(`overflows sideways by ${over}px`);
    const dead = await p.evaluate(() => [...document.querySelectorAll('.stage')].filter(s => !s.children.length).length); if (dead) errs.push(`${dead} dead widgets`);
    if (out && out !== '-') await p.screenshot({ path: `${out}/${n.replace('.html', '').replaceAll('/', '-')}-${tag}.png`, fullPage: true });
    if (errs.length) { bad++; console.log(tag, n, errs); }
    p.off('pageerror', h1); p.off('console', h2);
  }
  await p.close();
}
await b.close(); console.log(bad ? `${bad} problems` : 'all clean');
