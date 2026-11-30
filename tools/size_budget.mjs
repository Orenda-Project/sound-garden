// Landing page weight budget, static (no browser): gzip of everything the landing page at #/ needs to render, from dist/.
//   index.html, the entry script, its static imports, the landing chunks it loads on demand (landing, hero-art, art, engine, sprig),
//   the CSS files, and the web fonts the landing CSS names (Fredoka and Nunito; the app's Andika is loaded later, by the app).
// Not counted: audio (never fetched before a tap), lazy images (reported), the lesson engine and lesson data (loaded after Start).
// Limit 300 KB gzip. tools/landing_budget.py measures the same thing with a real browser and real requests.
//
// Second gate, the first load of the play page (#/play), read from dist/asset-manifest.json: the entry (index.html) and its static imports, src/play.js and its
// static imports, the dynamic imports src/play.js itself makes (the engine main, native, motion, content) with their static imports, the CSS of all of those, and
// the fonts (.woff2) they name. Chunks reached only through a nested dynamic import (lesson sessions, skills) are printed, not gated.
// Both numbers must stay within +10% of tools/size_baseline.json ({landing, play}, gzip bytes). The baseline is raised only by a commit whose message
// starts "size baseline:" and gives the reason.
// Usage: node tools/size_budget.mjs [dist-dir]
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const DIST = process.argv[2] || 'dist', LIMIT = 300 * 1024, A = join(DIST, 'assets');
const set = new Set(['index.html']);
const html = readFileSync(join(DIST, 'index.html'), 'utf8');
const walk = (f) => {   // an entry file, its static imports, and the landing chunks it loads on demand
  if (set.has(f)) return; set.add(f); if (!f.endsWith('.js')) return;
  const src = readFileSync(join(DIST, f), 'utf8');
  for (const m of src.matchAll(/(?:from|import)\s*["']\.\/([^"']+\.js)["']/g)) walk('assets/' + m[1]);
  for (const m of src.matchAll(/["']\.\/((?:landing|hero-art|art|sprig|engine)-[^"']+\.js)["']/g)) walk('assets/' + m[1]);
};
for (const m of html.matchAll(/(?:src|href)="\.\/(assets\/[^"]+\.(?:js|css))"/g)) walk(m[1]);
for (const f of [...set]) {   // CSS that a landing chunk names
  if (!f.endsWith('.js')) continue;
  for (const m of readFileSync(join(DIST, f), 'utf8').matchAll(/["']\.\/([^"']+\.css)["']/g)) if (/^(landing|sprig|engine|hero-art|art|main)-/.test(m[1]) && existsSync(join(A, m[1]))) set.add('assets/' + m[1]);
}
for (const f of [...set]) {   // fonts named by the landing CSS
  if (!f.endsWith('.css')) continue;
  for (const m of readFileSync(join(DIST, f), 'utf8').matchAll(/url\((?:\.\/|\.\.\/assets\/|\/assets\/)?([^)"']+\.woff2)\)/g)) { const n = m[1].split('/').pop(); if (/^(Fredoka|Nunito)/.test(n) && existsSync(join(A, n))) set.add('assets/' + n); }
}
let total = 0, code = 0, css = 0, font = 0;
console.log('Landing files (gzip bytes):');
for (const f of [...set].sort()) {
  const raw = readFileSync(join(DIST, f)), g = f.endsWith('.woff2') ? raw.length : gzipSync(raw, { level: 9 }).length;   // woff2 is already compressed
  total += g; if (f.endsWith('.css')) css += g; else if (f.endsWith('.woff2')) font += g; else code += g;
  console.log(`  ${String(g).padStart(7)}  ${f}`);
}
const imgs = existsSync(join(DIST, 'img/site')) ? readdirSync(join(DIST, 'img/site')).reduce((n, f) => n + statSync(join(DIST, 'img/site', f)).size, 0) : 0;
console.log(`\nTotal: ${(total / 1024).toFixed(1)} KB gzip (code ${(code / 1024).toFixed(1)}, css ${(css / 1024).toFixed(1)}, fonts ${(font / 1024).toFixed(1)}; limit ${LIMIT / 1024} KB). Lazy phone screens: ${(imgs / 1024).toFixed(0)} KB (webp), loaded as the section scrolls near.`);

// ---- the play page's first load
const man = JSON.parse(readFileSync(join(DIST, 'asset-manifest.json'), 'utf8'));
const entryOf = (k) => man[k];
const play = new Set(['index.html']), nested = new Set();
const addChunk = (k) => {   // a manifest key: its file, its static imports, its css, its fonts
  const v = entryOf(k); if (!v || play.has(v.file)) return; play.add(v.file);
  (v.css || []).forEach((f) => play.add(f)); (v.assets || []).filter((f) => f.endsWith('.woff2')).forEach((f) => play.add(f));
  (v.imports || []).forEach(addChunk);
};
const indexKey = Object.keys(man).find((k) => man[k].isEntry && man[k].src === 'index.html' || k === 'index.html');
addChunk(indexKey); addChunk('src/play.js');
for (const k of man['src/play.js'].dynamicImports || []) addChunk(k);
for (const f of [...play]) { const k = Object.keys(man).find((x) => man[x].file === f); if (k) for (const d of man[k].dynamicImports || []) if (!play.has(man[d]?.file)) nested.add(man[d]?.file); }
const gz = (f) => { const raw = readFileSync(join(DIST, f)); return f.endsWith('.woff2') ? raw.length : gzipSync(raw, { level: 9 }).length; };
let playTotal = 0;
for (const f of play) playTotal += gz(f);
const nestedTotal = [...nested].filter((f) => f && existsSync(join(DIST, f))).reduce((n, f) => n + gz(f), 0);
console.log(`\nPlay page first load: ${(playTotal / 1024).toFixed(1)} KB gzip in ${play.size} files. Nested dynamic chunks (not gated): ${nested.size} files, ${(nestedTotal / 1024).toFixed(1)} KB.`);
console.log(`size numbers: ${JSON.stringify({ landing: total, play: playTotal })}`);

const base = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), 'size_baseline.json'), 'utf8'));
let bad = false;
if (total > LIMIT) { console.error('FAIL landing over its 300 KB budget'); bad = true; }
for (const [name, now] of [['landing', total], ['play', playTotal]]) {
  const cap = Math.round(base[name] * 1.1);
  if (now > cap) { console.error(`FAIL ${name}: ${now} bytes is over the baseline ${base[name]} + 10% (${cap}). Raise it only with a commit starting "size baseline:" that says why.`); bad = true; }
  else console.log(`${name}: ${now} <= ${cap} (baseline ${base[name]} + 10%)`);
}
if (bad) process.exit(1);
console.log('size budget OK');
