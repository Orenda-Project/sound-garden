// The app's own lexicon, tap-gate options and letter-sound map, merged the way engine/app/src/content.js and levels.js merge them, for Node tests.
import fs from 'node:fs';
const R = new URL('../../engine/content/', import.meta.url);
const J = f => JSON.parse(fs.readFileSync(new URL(f, R), 'utf8'));
const lexicon = J('lexicon.json'), options = J('options.json'), gpc = J('gpc.json');
const g2p = Object.fromEntries(gpc.order.map(o => [o.g, o.p]));
for (const f of fs.readdirSync(new URL('levels/', R))) {
  const b = J('levels/' + f);
  for (const [k, e] of Object.entries(b.lexicon)) if (!lexicon[k] || (e.kind === 'heart' && lexicon[k].kind !== 'heart')) lexicon[k] = e;
  for (const [g, p] of Object.entries(b.g2p)) if (!(g in g2p)) g2p[g] = p;
}
for (const f of fs.readdirSync(R).filter(f => /^options_L\d+\.json$/.test(f))) for (const [k, o] of Object.entries(J(f))) if (!options[k]) options[k] = o;
export const env = { entry: w => lexicon[w] || lexicon[w.toLowerCase()], options, g2p };
export { lexicon, options, g2p };
