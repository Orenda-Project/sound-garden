// Practice my sounds: a short session (about 2 minutes) built from the sounds that are still growing (plan.js), run with the existing screens.
// The shell copies runSitting's (class "sitting", header, close, progress bar) so every lesson screen looks and behaves as it does in a lesson.
// Every judged turn goes through weakness.log and the Leitner review exactly like a lesson turn. A step with no clip or no material was already left out by plan.js.
import './helper.css';
import { play, stop, mark, has } from '../audio.js';
import { h, icon, btn, speaker } from '../ui.js';
import { buddy } from '../buddy.js';
import { teacher } from '../teacher.js';
import * as db from '../db.js';
import { review } from '../scheduler.js';
import { localDay } from '../localday.js';
import { g2p, lessonById } from '../content.js';
import { warmLetter } from '../screens/warm.js';
import { spellWord } from '../screens/spell.js';
import { read } from '../screens/read.js';
import { gate } from '../gate.js';
import { loadLearner, helperKey, taughtOrder } from './data.js';
import { planSession, noteRun } from './plan.js';
import { splitSkill, q } from './profile.js';

const weakness = () => import('../weakness.js');

export async function runHelper(app, profile) {
  const L = await loadLearner(profile.id), today = localDay();
  const plan = planSession(L.profile, L.helper, today, L.env);
  if (!plan.steps.length) return app.home();   // nothing still growing (or no material): the learner never sees an empty session
  const track = profile.track, known = taughtOrder(L.prog, track), prog = L.prog;
  const root = h('div', { class: `sitting helper-run track-${track}` });
  const bar = h('div', { class: 'progress' }, h('i'));
  const close = h('button', { class: 'close', 'aria-label': 'Stop and go home', 'data-say': 'ui:goHome', onclick: () => { stop(); app.home(); } }, icon('close'));
  const body = h('main', { class: 'stage' }), foot = h('footer', { class: 'foot' });
  root.append(h('header', { class: 'hdr' }, close, h('div', { class: 'buddy-slot hdr-buddy' }), bar), body, foot);
  app.mount(root);
  if (track === 'A') { buddy.setHome(root.querySelector('.hdr-buddy')); buddy.arrive(); }
  teacher.track(track);
  const runId = Date.now();
  const ctx = {
    track, profile, lesson: null, sitting: { new: [] },
    endBeat() { root.classList.remove('has-beat'); root.querySelector('.beat')?.remove(); buddy.endBeat(); },
    stage(opts = {}) {
      teacher.newScreen(); body.replaceChildren(); foot.replaceChildren();
      const s = h('div', { class: 'screen enter-fwd', 'data-step': ctx.step || '' }); body.append(s);
      const line = track === 'A' ? (opts.beat || (ctx.beaten ? null : "Let's practise!")) : null; ctx.beaten = true;
      root.classList.toggle('has-beat', !!line);
      if (line) { const slot = h('div', { class: 'buddy-slot' }), box = h('div', { class: 'beat' }, slot); s.append(box); buddy.beat(slot, box, line); }
      return s;
    },
    async instruct(k, opts) {
      if (root.classList.contains('has-beat') && root.getBoundingClientRect().height > window.innerHeight + 1) ctx.endBeat();
      return teacher.prompt(Array.isArray(k) ? k : [k], { nudge: 'ui:idlePick', ...opts });
    },
    enableNext: () => {},
    next({ disabledUntil } = {}) {
      return new Promise(res => {
        const nb = btn('Next', 'arrow', { class: 'btn primary next', say: 'ui:next', 'aria-label': 'Next' });
        const update = () => { nb.disabled = disabledUntil ? !disabledUntil() : false; };
        ctx.enableNext = update; update();
        nb.addEventListener('click', () => { stop(); res(); });
        foot.append(nb);
      });
    },
    log: (item, kind, r) => weakness().then(w => w.log(profile.id, { ss: runId, sit: 'helper', st: ctx.step }, item, kind, r)).catch(e => console.warn('weakness:', e)),
    async record(item, kind, r) {
      ctx.log(item, kind, r);
      if (!r.judged) return;
      await review(profile.id, item, kind, !!r.correct, prog.sittingCount || 0);
    },
    lessonSitting: () => null, known: () => known, rememberWord: () => {}, hasClip: has,
  };

  // a short screen (a phone on its side) has no room for the big buddy beat: it goes back to the header, as ctx.instruct does for the lesson screens
  const fit = () => { if (root.classList.contains('has-beat') && root.getBoundingClientRect().height > window.innerHeight + 1) ctx.endBeat(); };
  ctx.fit = fit;
  const total = plan.steps.length + (plan.story ? 1 : 0);
  let n = 0, lastBack = null;
  const tick = () => { bar.firstChild.style.transform = `scaleX(${(++n / (total + 1)).toFixed(3)})`; bar.classList.remove('bump'); void bar.offsetWidth; bar.classList.add('bump'); };
  for (const st of plan.steps) {
    tick(); ctx.step = `helper-${st.type}`; mark('step', { key: 'helper', step: st.type, skill: st.skill });
    const pk = plan.picks.find(p => p.skill === st.skill);
    if (pk?.stepBack && lastBack !== st.skill) {   // say so, in plain words, before going back
      lastBack = st.skill;
      const s = ctx.stage({ beat: 'Let us go back a little.' });
      s.append(h('h2', {}, `Let us go back to ${q(splitSkill(st.skill)[0])} first.`), h('p', { class: 'prompt' }, 'It helps the next sound.'));
      fit(); await ctx.next();
    }
    try {
      if (st.type === 'hear') await hearStep(ctx, st.g);
      else if (st.type === 'contrast') await warmLetter(ctx, st.a, known, [st.a, st.b]);
      else if (st.type === 'build') await spellWord(ctx, st.word, known);
      else if (st.type === 'read') { const r = await gate(ctx, st.word, st.kind); await ctx.record(st.word, st.kind, r); }
    } catch (e) { console.warn('helper step skipped:', st, e); }   // a screen that cannot run is skipped, never a stuck learner
  }
  if (plan.story) { tick(); ctx.step = 'helper-story'; await storyOffer(ctx, plan.story.lid); }
  // remember the round (for stepping back and for the report), prune old events like a lesson does
  try { await db.setting(helperKey(profile.id), noteRun(L.helper, today, plan.picks)); } catch { /* no db: no memory of this round */ }
  weakness().then(w => w.afterSitting(profile.id)).catch(() => {});
  mark('helper-end', { picks: plan.picks.map(p => p.skill) });
  return endScreen(app, track);
}

async function hearStep(ctx, g) {
  const key = has(`ph:${g2p[g]}:pure`) ? `ph:${g2p[g]}:pure` : `ph:${g2p[g]}`;
  const s = ctx.stage({ beat: 'Listen to this sound.' });
  s.append(h('h2', {}, 'Listen to the sound'), h('div', { class: 'hp-letter', 'aria-hidden': 'true' }, g), speaker(key, { big: true, label: `Hear the sound for ${g}` }));
  ctx.fit(); await play(key);
  await ctx.next();
}

// "Read a short story": offered, never pushed. The story screen is the lesson's own.
async function storyOffer(ctx, lid) {
  const s = ctx.stage({ beat: 'Want to read a story?' });
  const yes = btn('Read a short story', 'book', { class: 'btn primary hp-story' }), no = btn('Not now', 'arrow', { class: 'btn ghost hp-skip' });
  s.append(h('h2', {}, 'A short story'), h('p', { class: 'prompt' }, 'It uses the sounds you are practising.'), h('div', { class: 'row' }, yes, no));
  ctx.fit();
  const go = await new Promise(r => { yes.addEventListener('click', () => r(true), { once: true }); no.addEventListener('click', () => r(false), { once: true }); });
  if (!go) return;
  stop();
  await read(Object.create(ctx, { lesson: { value: lessonById(lid) } }));
}

function endScreen(app, track) {
  const s = h('div', { class: `endscreen helper-end track-${track}` });
  if (track === 'A') s.append(h('div', { class: 'buddy-slot' }));
  s.append(h('h2', {}, 'Well done!'), h('p', { class: 'muted' }, 'Your sounds are growing.'), h('div', { class: 'row' }, btn('Home', 'home', { class: 'btn primary', onclick: () => app.home() })));
  app.mount(s);
  if (track === 'A') { buddy.dock(s.querySelector('.buddy-slot')); buddy.pin('celebrating'); buddy.arrive(); }
}
