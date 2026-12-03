// The grown-up report: what the app really knows about one learner, in kind plain words. Reached from the grown-up hub (behind the sum gate).
// Nothing leaves the device. "Share" only shows text the adult can read first, and copies it when they press Copy.
import './report.css';
import { h, btn, speaker } from '../ui.js';
import { stop } from '../audio.js';
import { teacher } from '../teacher.js';
import { buddy } from '../buddy.js';
import * as db from '../db.js';
import { g2p } from '../content.js';
import { loadLearner, itWasRight } from './data.js';
import { groups, reason, countsLine, apartLine, topSentences, shareText, q } from './profile.js';
import { wordsFor, activeStepBacks } from './plan.js';

const TITLE = { knows: 'Knows it', growing: 'Still growing', notMet: 'Not met yet' };

export async function reportScreen(app, pid, note = null) {
  const all = (await db.all('profiles')).sort((a, b) => (a.createdAt || 0) - (b.createdAt || 0));
  pid = pid || (await db.setting('active')) || all[0]?.id;
  const page = h('div', { class: 'guide report track-B', 'data-guide': 'report' });
  page.append(h('header', { class: 'hdr gd-hdr' }, btn('All topics', 'arrow', { class: 'btn ghost small gd-back', onclick: () => { stop(); app.grownups(); } })), h('h1', {}, 'How the sounds are going'));
  document.documentElement.classList.add('track-B'); buddy.setTrack(null);
  app.mount(page); teacher.hideEar();
  if (!pid) { page.append(emptyBox('There is no learner on this device yet.', 'Start a lesson, and their sounds will show here.')); return page; }
  if (all.length > 1) {
    const who = h('div', { class: 'rp-who', role: 'group', 'aria-label': 'Which learner' });
    for (const p of all) who.append(h('button', { type: 'button', 'aria-pressed': String(p.id === pid), onclick: () => reportScreen(app, p.id) }, p.name || 'Learner'));
    page.append(who);
  }
  const L = await loadLearner(pid), stepBacks = activeStepBacks(L.helper, L.profile), G = groups(L.profile);
  const examples = {};
  for (const s of L.profile.sounds) examples[s.skill] = wordsFor(s.skill, L.env).find(w => w.kind === 'real') || wordsFor(s.skill, L.env)[0] || null;
  const body = h('div', { class: 'rp-body' });
  if (note) page.append(h('p', { class: 'rp-note', role: 'status' }, note));
  page.append(body);
  if (!L.profile.tries) {   // a new learner: a plain empty state (sounds already taught, if any, are still listed below it)
    body.append(emptyBox(`${L.name} has not answered any questions yet.`, 'After a lesson or two, their sounds will show here.'));
    for (const st of ['knows', 'growing', 'notMet']) if (G[st].length) body.append(group(app, L, st, G[st], examples, stepBacks, (note) => reportScreen(app, pid, note)));
    return page;
  }
  body.append(h('div', { class: 'rp-top' }, ...topSentences(L.profile, L.name, g2p, stepBacks).map(t => h('p', {}, t))));
  for (const st of ['knows', 'growing', 'notMet']) if (G[st].length) body.append(group(app, L, st, G[st], examples, stepBacks, note => reportScreen(app, pid, note)));
  body.append(shareBox(shareText(L.name, L.profile, g2p, stepBacks, Object.fromEntries(Object.entries(examples).filter(([, v]) => v).map(([k, v]) => [k, v.w])))));
  return page;
}

const emptyBox = (a, b) => h('div', { class: 'rp-empty' }, h('p', {}, a), h('p', { class: 'muted' }, b));

function group(app, L, st, sounds, examples, stepBacks, again) {   // again(note): draw the report again with a plain line about what was done
  const sec = h('section', { class: 'rp-group', 'data-state': st, 'aria-label': TITLE[st] });
  sec.append(h('h2', {}, h('span', { class: 'rp-mark', 'aria-hidden': 'true' }), TITLE[st], h('span', { class: 'rp-n' }, String(sounds.length))));
  const ul = h('ul', { class: 'rp-list' });
  for (const s of sounds) {
    const ex = examples[s.skill], li = h('li', { class: 'rp-card', 'data-skill': s.skill });
    li.append(h('div', { class: 'rp-head' }, h('b', { class: 'rp-g' }, s.g), ex ? h('span', { class: 'rp-ex' }, speaker(`w:${ex.w}`, { label: `Hear the word ${ex.w}` }), ex.w) : null));
    li.append(h('p', { class: 'rp-count' }, countsLine(s)));
    const apart = apartLine(s); if (apart) li.append(h('p', { class: 'rp-apart' }, apart));
    li.append(h('p', { class: 'rp-reason' }, reason(s, g2p)));
    if (stepBacks[s.skill]) li.append(h('p', { class: 'rp-reason' }, `We went back to ${q(stepBacks[s.skill].split(':')[0])} first.`));
    if (s.machine) {
      li.append(h('p', { class: 'rp-mach' }, 'Part of this came from the app listening, not from a tap.'));
      li.append(btn('It was right', 'check', { class: 'btn ghost small rp-right', type: 'button', 'aria-label': `It was right: the app heard another sound instead of ${s.g}`, onclick: async () => { const { removed } = await itWasRight(L.pid, s.skill); again(`Removed ${removed} ${removed === 1 ? 'note' : 'notes'} the app made from listening to ${s.g}. Notes that were already summarised from older answers cannot be taken out, so the app now trusts its listening less for this sound.`); } }));
    }
    ul.append(li);
  }
  sec.append(ul);
  return sec;
}

function shareBox(text) {
  const box = h('div', { class: 'rp-share' });
  const open = btn('Share', 'arrow', { class: 'btn ghost', type: 'button', 'aria-expanded': 'false' });
  const panel = h('div', { hidden: true });
  const ta = h('textarea', { readonly: true, 'aria-label': 'The text that will be copied', rows: '10' }); ta.value = text;
  const msg = h('p', { class: 'muted', 'aria-live': 'polite' }, 'Nothing is sent from this device. Read the text, then copy it if you want to share it.');
  const copy = btn('Copy text', 'check', { class: 'btn primary', type: 'button' });
  copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(ta.value); msg.textContent = 'Copied. You can paste it into a message.'; }
    catch { ta.focus(); ta.select(); msg.textContent = 'Your phone did not allow copying. The text is selected: copy it by hand.'; }
  });
  open.addEventListener('click', () => { panel.hidden = !panel.hidden; open.setAttribute('aria-expanded', String(!panel.hidden)); });
  panel.append(ta, msg, copy); box.append(open, panel);
  return box;
}
