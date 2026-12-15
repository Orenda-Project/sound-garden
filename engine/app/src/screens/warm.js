// Warm-up: flash known letters ("what does it say?") — the learner picks the sound — plus due review cards.
import { play, mark } from '../audio.js';
import { h, speaker, btn } from '../ui.js';
import { teacher } from '../teacher.js';
import { g2p } from '../content.js';
import { foilsFor } from './spell.js';

const shuffle = a => [...a].sort(() => Math.random() - 0.5);

export async function warmLetter(ctx, letter, known, only = null) {   // only: the practice helper's contrast pair [letter, the one picked instead]
  const s = ctx.stage();
  const pool = shuffle(only || [letter, ...foilsFor(letter, known)]);   // taught letters only (plus the previewed s, a)
  s.append(h('h2', {}, 'What does it say?'), h('div', { class: 'lettercard small' }, letter));
  const row = h('div', { class: 'options three' });
  let first = null, tries = 0, resolve; const done = new Promise(r => { resolve = r; });
  const picks = []; let tReady = null;   // weakness record: every pick with its position and time
  pool.forEach((l, i) => {
    const card = h('div', { class: 'opt', 'data-sound': l },
      speaker(`ph:${g2p[l]}:lone`, { label: `Sound ${i + 1}` }),
      btn('This one', 'check', { class: 'opt-pick', say: 'ui:thisOne' }));
    card.querySelector('.opt-pick').addEventListener('click', async () => {
      const ok = l === letter; if (first === null) first = ok;
      picks.push({ n: picks.length + 1, id: l, pos: i, rt: Math.max(0, performance.now() - (tReady ?? performance.now())), ok, at: Date.now() });
      mark('warm-pick', { letter, pick: l, correct: ok });
      card.classList.add(ok ? 'right' : 'wrong');
      if (ok) { await teacher.right({ kind: 'pick', tries: tries ? 2 : 1 }); resolve(); }
      else await teacher.wrong({ first: tries++ === 0, carrier: 'ui:thisLetterSays', model: [`ph:${g2p[letter]}:lone`] });   // "Not quite. This letter says /s/. Now you try."
    });
    row.append(card);
  });
  s.append(row);
  const cardOf = l => row.querySelector(`.opt[data-sound='${l}'] .opt-pick`);
  const hearAll = async () => { for (const l of pool) { if ((await play(`ph:${g2p[l]}:lone`)) === false) return false; } return true; };
  await ctx.instruct('ui:warmIntro', { stim: hearAll, nudge: 'ui:idlePick', hint: () => teacher.point(cardOf(letter)) });
  tReady = performance.now();
  await done;
  const hint = teacher.hinted();
  const r = { judged: true, correct: first && !teacher.consumeHinted(), picks, nc: pool.length, hint };
  await ctx.record(`letter:${letter}`, 'letter', r);
  return r;
}
