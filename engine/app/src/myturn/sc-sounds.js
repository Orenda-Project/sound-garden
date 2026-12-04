// The only sounds the round-2 checker may ever say "I heard it" for (plan/falou-gauntlet/spike-checker/ROUND-2.md, "Confirmable list"). The other 33 are unchecked.
// Small on purpose: index.js reads it to decide, before anything is loaded, whether a sound can be checked at all. soundcheck.test.js fails if this list and
// sc-thresholds.json (the file the numbers came from) ever disagree. Extending it needs a new round on real recordings, not an edit here.
export const CHECKABLE = Object.freeze(['ey', 'ay', 'aw', 'sh', 'v', 'h', 'b', 'p', 'w', 'y']);
export const canCheck = pid => CHECKABLE.includes(pid);
