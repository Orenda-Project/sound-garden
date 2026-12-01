import { defineConfig } from 'vite';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
const sh = (f) => fileURLToPath(new URL(`./src/shims/${f}`, import.meta.url));
// Stamps the build id into dist/sw.js (public/sw.js holds the placeholder __SG_BUILD__; every cache name for code is built from it).
// SG_BUILD_ID if set (tests do), else the first 10 hex of a SHA-1 over the files that make a build what it is. tools/check_sw_stamp.py fails if the placeholder is left.
function stampServiceWorker() {
  let out;
  return {
    name: 'sg-stamp-sw',
    apply: 'build',
    configResolved(c) { out = resolve(c.root, c.build.outDir); },
    closeBundle() {
      const f = join(out, 'sw.js');
      if (!existsSync(f)) throw new Error('sg-stamp-sw: ' + f + ' not found (public/sw.js is copied into the build)');
      let src = readFileSync(f, 'utf8');
      let id = process.env.SG_BUILD_ID;
      if (!id) {
        const h = createHash('sha1');
        for (const n of ['asset-manifest.json', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png']) if (existsSync(join(out, n))) h.update(readFileSync(join(out, n)));
        h.update(src);
        id = h.digest('hex').slice(0, 10);
      }
      writeFileSync(f, src.replaceAll('__SG_BUILD__', id));
    },
  };
}
export default defineConfig({
  plugins: [stampServiceWorker()],
  base: './',
  server: { port: 5390, strictPort: true },
  // the engine's Capacitor imports (native shell) resolve to inert shims on the web
  resolve: { alias: { '@capacitor/core': sh('capacitor-core.js'), '@capacitor/app': sh('capacitor-app.js'), '@capacitor/status-bar': sh('capacitor-status-bar.js') } },
  build: { manifest: 'asset-manifest.json', assetsInlineLimit: 0, rollupOptions: { input: { main: 'index.html', 'sprig-demo': 'sprig-demo.html' } } },
  test: { include: ['src/**/*.test.js', 'tests/js/**/*.test.js', 'engine/app/src/myturn/*.test.js'] },
});
