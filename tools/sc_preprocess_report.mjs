// node tools/sc_preprocess_report.mjs  -> prints how the in-browser preprocessing (trim, 100 ms floor) moves the checker's answer against the scorer's path.
// See tests/js/sc-preprocess-lib.js for exactly what is compared and what is not.
import { compare, table } from '../tests/js/sc-preprocess-lib.js';
const rows = compare();
console.log(table(rows));
const d = rows.filter(r => r.diff != null), flips = rows.filter(r => r.heardScored != null && r.heardBrowser !== r.heardScored);
console.log(`\n${rows.length} takes (${new Set(rows.map(r => r.clip)).size} clips x 4 kinds). Max |p diff| ${Math.max(...d.map(r => r.diff)).toFixed(4)}, mean ${(d.reduce((a, r) => a + r.diff, 0) / d.length).toFixed(4)}. "Heard" flipped on ${flips.length} of ${rows.filter(r => r.heardScored != null).length}; no check made on ${rows.filter(r => r.keptMs == null).length}.`);
