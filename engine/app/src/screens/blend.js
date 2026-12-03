// E5 Blend it: tap each letter left to right (its sound plays AFTER the tap), say the word
// (self-report: the app does not hear you), then the tap gate on the same word.
import { play, wait, mark, has } from '../audio.js';
import { h } from '../ui.js';
import { entry } from '../content.js';
import { gate, printedWord } from '../gate.js';
import { teacher } from '../teacher.js';
import { btn } from '../ui.js';
import * as db from '../db.js';
import { turnOn, listenOn } from '../myturn/flag.js';   // My turn with a microphone: on by default (a grown-up can switch it off); the listening model: off by default

export async function blendOne(ctx, item, { model = false } = {}) {
  const e = entry(item.w);
  const s = ctx.stage();
  const box = printedWord(item.w, item.kind === 'syllable' ? null : item.kind, ctx.track);
  box.classList.add('tiles');
  const spans = [...box.querySelectorAll('.g')];
  s.append(h('h2', {}, item.kind === 'syllable' ? 'A practice sound (not a word yet)' : 'Blend it'), box);
  if (model) {
    await ctx.instruct('ui:blendModel');
    for (let i = 0; i < spans.length; i++) { spans.slice(0, i + 1).forEach(x => x.classList.add('hl')); if ((await play(`ph:${e.p[i]}`)) === false) break; await wait(200); }
    // the sounds slide together: the whole word is the product of the blend, so the learner hears it (UFLI: /p/ /i/ /k/ then "pick")
    if (item.kind !== 'syllable' && has(`w:${item.w}`)) { spans.forEach(x => x.classList.add('hl')); await wait(250); mark('blend-model-word', { word: item.w }); await play(`w:${item.w}`); await wait(300); }
    spans.forEach(x => x.classList.remove('hl'));
    await teacher.say('ui:yourTurn');
  }
  const hint = h('p', { class: 'prompt' }, 'Say each sound, then tap its letter. Left to right.');
  s.append(hint);
  const pulse = () => teacher.point(box.querySelector('.g.next'));
  await ctx.instruct('ui:blendIntro', { nudge: 'ui:idleTap', hint: pulse });
  spans.forEach(x => x.classList.add('tap'));
  // a tile tapped out of order: "Start at the first letter." (only before it has been done)
  box.addEventListener('click', ev => { const g = ev.target.closest('.g'); if (g && !g.classList.contains('next') && !g.classList.contains('done')) { mark('wrong-tile', { word: item.w }); teacher.say('ui:wrongTile'); } });
  for (let i = 0; i < spans.length; i++) {
    spans[i].classList.add('next');
    await new Promise(r => spans[i].addEventListener('click', r, { once: true }));
    spans[i].classList.remove('next'); spans[i].classList.add('done');
    mark('tile', { word: item.w, i });
    await play(`ph:${e.p[i]}`);
  }
  hint.textContent = 'Now slide the sounds together and say it out loud.';
  const said = btn('I said it', 'mic', { class: 'btn primary saidit', say: 'ui:saidIt' });
  s.append(said, h('p', { class: 'selfreport' }, 'self-report: the app does not hear you'));
  const tapped = new Promise(r => said.addEventListener('click', r, { once: true }));   // listen BEFORE the prompt: a tap during "Now slide the sounds together" counts
  // My turn (on unless a grown-up switched it off): the learner records the word; with the listening model on too, a real word may be confirmed on the device (myturn/).
  // The microphone is asked for only when the learner taps it. No microphone (or already had a turn this sitting): the self-report above stays as it is.
  const mine = item.kind !== 'syllable' && (await turnOn()) ? await (await import('../myturn/index.js')).mountWord(ctx, s, { word: item.w, kind: item.kind, spans, said, selfreport: s.querySelector('.selfreport'), listen: await listenOn() }) : null;
  await ctx.instruct('ui:blendSay', { nudge: 'ui:idleSay', hint: () => teacher.point(mine ? mine.el.querySelector('.mt-mic') : said) });
  await (mine ? mine.done : tapped);
  mark('said-it', { word: item.w });
  // "I'll listen" (grown-up setting): a helper hears the blend and taps right / not yet; that tap is the judged result of the child's own voice.
  let helper = false; try { helper = !!(await db.setting('helperMode')); } catch { /* no db: tap-only */ }
  if (helper) {
    s.querySelector('.selfreport')?.remove(); said.remove();
    const yes = btn('Said it right', 'check', { class: 'btn primary helper-yes' }), no = btn('Not yet', 'arrow', { class: 'btn ghost helper-no' });
    const row = h('div', { class: 'row helper-row' }, yes, no); s.append(h('p', { class: 'muted small selfreport' }, 'Grown-up: did they say the word?'), row);
    mark('helper-ask', { word: item.w });
    const ok = await new Promise(r => { yes.addEventListener('click', () => r(true), { once: true }); no.addEventListener('click', () => r(false), { once: true }); });
    row.remove(); mark('helper-judged', { word: item.w, correct: ok });
    if (item.kind !== 'syllable') await ctx.record(`say:${item.w}`, 'say', { judged: true, correct: ok, mode: 'helper', picks: [{ n: 1, ok, at: Date.now() }] });
    if (ok) await teacher.ack('sound'); else await sayItOutAgain(spans, e);
  } else await teacher.ack('sound');   // a self-report cannot be checked: acknowledge it, then the tap gate checks for real
  if (item.kind === 'syllable') return { judged: false };
  const r = await gate(ctx, item.w, item.kind);
  await ctx.record(item.w, item.kind, r);
  return r;
}
export async function blend(ctx, items) {
  const out = [];
  for (let i = 0; i < items.length; i++) out.push(await blendOne(ctx, items[i], { model: i === 0 && ctx.sitting.new?.length > 0 }));
  return out;
}

// a "Not yet": sound it out once more under the highlighter, then on to the pick
async function sayItOutAgain(spans, e) {
  for (let i = 0; i < spans.length; i++) { spans.forEach(x => x.classList.remove('hl')); spans[i].classList.add('hl'); if ((await play(`ph:${e.p[i]}`)) === false) break; await wait(300); }
  spans.forEach(x => x.classList.remove('hl'));
}
