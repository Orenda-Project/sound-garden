// One "My turn": the learner taps the microphone and says the sound or word; then hears the teacher's clip and, right after it, their own recording;
// then taps "I said it right" or "Again". For a whole word the listener (listen.js) may confirm it; it never says "wrong".
//   sound : no machine judgement at all. Hear yourself, choose.
//   word  : confirmed -> the letters light and the turn closes warmly.
//           anything else (another word, nothing usable, too slow, no model) -> no red, no mark: the teacher says the word sound by sound,
//           and the learner may try once more or tap "I said it right". Without the model it is "hear yourself and choose".
// The recording is dropped when the turn ends. Nothing is stored or sent. The turn can always be finished without a microphone.
import './myturn.css';
import { h, btn } from '../ui.js';
import { stop, mark, wait } from '../audio.js';
import { teacher } from '../teacher.js';
import * as rec from './rec.js';

const MAX_MS = { sound: 4000, word: 5000 };
const TRIES = 2;   // a word: the first go and one more
const HEARD_GRACE_MS = 400;   // after the learner's own voice has played, how much longer a sound check may take. Past it the turn goes on exactly as if there were no checker
const ASK_MS = 12000;   // how long to wait for the browser's microphone prompt before giving the self-tap back

const NOTE = {
  denied: 'The microphone is switched off for this page. That is fine: say it out loud, then tap.',
  nomic: 'No microphone was found. That is fine: say it out loud, then tap.',
  error: 'The microphone did not start. That is fine: say it out loud, then tap.',
};

// opts: { kind: 'sound'|'word', track, word (for a word), teach(), repair() (word), confirm() (word), ack(), fallback: [elements to show again when there is no microphone],
//         check(take) (sound only, optional): resolves true when the sound checker "heard it", anything else (null, a rejection, too slow) means nothing happened }
// returns { el, done: Promise<{outcome, heard?}>, dispose() }
export function turn(opts) {
  const { kind, track, word } = opts;
  const hear = opts.hear || null;   // hear.js, passed in only when the listening model is switched on; absent = the learner hears themselves and chooses
  const machine = !!hear && kind === 'word' && !!word && opts.machine !== false;
  const label = track === 'A' ? 'My turn' : kind === 'word' ? 'Tap and say the word' : 'Tap and say it';
  const mic = btn(label, 'mic', { class: 'btn primary myturn mt-mic', type: 'button', 'aria-label': label, say: 'ui:yourTurn' });   // hold to hear: "Now you try."
  const stopBtn = btn('Done', 'check', { class: 'btn primary mt-stop', type: 'button', hidden: true, 'aria-label': 'I finished saying it' });   // "Done" has no clip yet (plan/falou-gauntlet/audio-needed-myturn.json): the icon carries it until then
  const status = h('p', { class: 'mt-status', role: 'status', 'aria-live': 'polite' });
  const wave = h('div', { class: 'sm-wave mt-wave', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), h('i'), h('i'));
  const right = btn('I said it right', 'check', { class: 'btn primary mt-right', type: 'button', hidden: true, say: 'ui:saidIt' });
  const again = btn('Again', 'play', { class: 'btn ghost mt-again', type: 'button', hidden: true, say: 'ui:tryAgain' });
  const el = h('div', { class: 'mt', 'data-kind': kind, 'data-state': 'ready' }, wave, mic, stopBtn, status, h('div', { class: 'row mt-row' }, right, again));

  // the learner left the screen (Next, the close button): let the microphone go and drop the take
  let seen = false;
  const watch = new MutationObserver(() => { if (el.isConnected) seen = true; else if (seen) close({ outcome: 'left' }); });
  watch.observe(document.body, { childList: true, subtree: true });
  let state = 'ready', tries = 0, take = null, live = null, closed = false;
  let resolve; const done = new Promise(r => { resolve = r; });
  const set = (s, text) => { state = s; el.dataset.state = s; if (text !== undefined) status.textContent = text; };
  const show = (...bs) => { for (const b of [right, again, mic, stopBtn]) b.hidden = !bs.includes(b); };
  const drop = () => { if (take) { take.dispose(); take = null; } };
  const close = out => { if (closed) return; closed = true; drop(); if (live) { live.cancel(); live = null; } watch.disconnect(); mark('my-turn', { step: 'end', kind, word, ...out }); resolve(out); };

  const fallback = reason => {   // no microphone: the old self-tap goes back on screen and the turn is finished by that tap
    mark('my-turn', { step: 'fallback', kind, word, reason });
    set('fallback', NOTE[reason] || NOTE.error); show();
    wave.hidden = true; mic.hidden = true;
    for (const b of opts.fallback || []) { b.hidden = false; b.addEventListener('click', () => close({ outcome: 'fallback', reason }), { once: true }); }
  };

  async function press() {
    if (state !== 'ready') return;
    set('asking', ''); stop();   // the teacher goes quiet: the microphone must not hear her
    // a permission prompt nobody answers must not trap the turn: after ASK_MS the old self-tap comes back
    const gave = setTimeout(() => { if (state === 'asking') fallback('nomic'); }, ASK_MS);
    let got;
    try { got = await rec.start({ maxMs: MAX_MS[kind] }); }
    catch (e) { clearTimeout(gave); return state === 'asking' ? fallback((e && e.reason) || 'error') : undefined; }
    clearTimeout(gave);
    if (state !== 'asking' || closed) { got.cancel(); return; }   // it came too late: the turn has moved on
    live = got;
    set('listening', 'Listening. Tap Done when you have said it.'); show(stopBtn);
    mark('my-turn', { step: 'record', kind, word });
    live.done.then(t => { if (state === 'listening') finish(t); });   // the take ended by itself at its time limit
  }
  async function endTake() { if (state === 'listening' && live) finish(await live.stop()); }

  // whatever goes wrong while the take is being played and judged, the learner ends up at "I said it right" / "Again": never stuck
  async function finish(t) {
    if (state !== 'listening') return;
    try { await judge(t); }
    catch (e) {
      mark('my-turn', { step: 'error', kind, word, why: String(e && e.message || e) });
      if (!closed) { set('choose', 'Did you say it right?'); show(right, again); again.querySelector('.bl').textContent = 'Again'; }
    }
  }
  async function judge(t) {
    live = null; take = t; set('hearing', 'Listen.'); show();
    mark('my-turn', { step: 'stop', kind, word, ms: Math.round(t.ms), bytes: t.size });
    if (!t.size) return fallback('error');
    const t0 = performance.now();
    const heard = machine ? hear.analyse(t, word) : Promise.resolve({ heard: 'skipped', why: hear ? 'sound' : 'nomodel' });
    // a sound check (switch on, one of the ten sounds) runs beside the playback; its only possible result is "I heard that one"
    const checked = kind === 'sound' && opts.check ? Promise.resolve().then(() => opts.check(t)).then(v => v === true, () => false) : null;
    // the teacher's clip, then the learner's own voice right after it
    await opts.teach();
    await wait(250);
    await t.play();
    if (closed) return;
    const soundHeard = checked ? await Promise.race([checked, new Promise(res => setTimeout(() => res(false), HEARD_GRACE_MS))]) : false;
    if (closed) return;
    // the answer is waited for only up to the device's time limit (counted from the end of the take)
    const lim = machine ? hear.limit() : 0;
    const r = machine ? await Promise.race([heard, new Promise(res => setTimeout(() => res({ heard: 'skipped', why: 'slow' }), Math.max(0, lim - (performance.now() - t0))))]) : await heard;
    if (closed) return;
    if (machine) mark('heard', { word, result: r.heard, text: r.text, ms: r.ms, why: r.why });   // the session trace only, for now
    if (r.heard === 'expected') {
      set('confirmed', 'I heard you.'); show();
      await opts.confirm();
      return close({ outcome: 'confirmed', heard: r });
    }
    if (r.heard === 'nothing') {
      // too quiet, or no words: "I didn't hear you", not a correction. No repair, and it does not use up the second try
      set('choose', "I didn't hear you. Try again, or tap I said it right."); show(again, right);
      again.querySelector('.bl').textContent = 'Try again';
      return mark('my-turn', { step: 'choose', kind, word, tries, quiet: true });
    }
    tries++;
    if (r.heard === 'other') {
      // no red, no "wrong": the word again, sound by sound
      set('repair', 'Listen to the sounds.'); await opts.repair();
      set('choose', tries < TRIES ? 'Try again, or tap I said it right.' : 'Tap I said it right.');
      show(...(tries < TRIES ? [again, right] : [right]));
      again.querySelector('.bl').textContent = 'Try again';
    } else {
      // the same two buttons either way. A heard sound only adds a quiet line; a miss looks exactly like the checker being off
      if (soundHeard) el.dataset.heard = 'sound';
      set('choose', soundHeard ? 'I heard that one. Did you say it right?' : 'Did you say it right?'); show(right, again);
      again.querySelector('.bl').textContent = 'Again';
    }
    mark('my-turn', { step: 'choose', kind, word, tries });
  }

  mic.addEventListener('click', press);
  stopBtn.addEventListener('click', endTake);
  again.addEventListener('click', () => { if (state !== 'choose') return; drop(); delete el.dataset.heard; set('ready', ''); show(mic); mark('my-turn', { step: 'again', kind, word, tries }); });
  right.addEventListener('click', async () => {
    if (state !== 'choose') return;
    set('self', ''); show(); right.hidden = true;
    mark('say-tick', { word, pid: opts.pid, mine: true });
    await (opts.ack ? opts.ack() : teacher.ack('sound'));
    close({ outcome: 'self' });
  });
  show(mic);
  return { el, done, dispose: () => close({ outcome: 'disposed' }) };
}
