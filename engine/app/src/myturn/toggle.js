// The grown-up setting for listening (shown in "Settings and privacy"). Small on purpose: it is part of the privacy screen. The download, its progress and
// the failure messages live in settings.js, which is fetched only when this switch is on or being turned on.
import { h } from '../ui.js';
import * as db from '../db.js';
import { SETTING, TURN_SETTING, listenOn, turnOn } from './flag.js';

export const SHARED = 'This applies to every learner who uses this device.';

export const PRIVACY_TURN = SHARED + ' It does not use the internet, show ads, or ask for the camera, location, contacts or files. When a learner taps the microphone in My turn, Sound Garden records what they say in memory only, plays it back to them, and drops it when the turn ends: it is never saved and never sent anywhere. The microphone is asked for only at that tap. Deleting the app deletes everything.';

export const PRIVACY_ON = SHARED + ' Listening is on. It still shows no ads and does not ask for the camera, location, contacts or files. When a learner taps the microphone, Sound Garden records what they say in memory only, plays it back to them, and for a whole word a small model on this device can confirm the word. The listening files (about 17 MB) are downloaded once, from this site and nowhere else. The voice is dropped when the turn ends; it is never saved and never sent anywhere. Deleting the app deletes everything.';

// returns the rows to put on the page, and keeps `privacyP` (the "does not record or listen" paragraph) true to the switch
export function listenSetting(privacyP, privacyOff) {
  if (import.meta.env.VITE_ARTIFACT === '1') return [];   // the claude.ai viewer copy ships no listening files
  const turnCb = h('input', { type: 'checkbox', id: 'myturn-on', class: 'chk' });
  const cb = h('input', { type: 'checkbox', id: 'listen-on', class: 'chk' });
  const box = h('div', { class: 'lis-box', 'aria-live': 'polite' });
  let ui = null;
  const text = () => (!turnCb.checked ? privacyOff : cb.checked ? PRIVACY_ON : PRIVACY_TURN);
  const paint = () => { if (privacyP) { privacyP.textContent = text(); privacyP.hidden = false; } };   // the paragraph stays empty and hidden until both switches are known, so it is never false
  const sync = async on => {
    paint();
    if (on || ui) { ui = ui || (await import('./settings.js')); ui.render(box, on); }
  };
  Promise.all([turnOn(), listenOn()]).then(([tOn, lOn]) => { turnCb.checked = tOn; cb.checked = lOn; sync(lOn); }).catch(() => { turnCb.checked = true; paint(); });
  turnCb.addEventListener('change', async () => {
    try { await db.setting(TURN_SETTING, turnCb.checked); } catch { /* no db: the box shows the choice for this visit */ }
    paint();
  });
  cb.addEventListener('change', async () => {
    // write My turn's own value first, so that unticking the model later can never be read as the old single switch being off (see flag.js)
    try { if ((await db.setting(TURN_SETTING)) === undefined) await db.setting(TURN_SETTING, turnCb.checked); } catch { /* no db */ }
    try { await db.setting(SETTING, cb.checked); } catch { /* no db: the box shows the choice for this visit */ }
    sync(cb.checked);
  });
  return [
    h('label', { class: 'chkrow', for: 'myturn-on' }, turnCb, h('span', {}, 'My turn: the learner records themselves')),
    h('p', { class: 'muted small left' }, 'On by default. The learner taps the microphone, says a sound or a word, hears the teacher and then themselves, and taps "I said it right" or "Again". The microphone is asked for only at that tap, and the voice is never saved or sent. If the microphone does not work, the learner just taps "I said it" as before. Untick to turn it off. This applies to every learner who uses this device.'),
    h('label', { class: 'chkrow', for: 'listen-on' }, cb, h('span', {}, 'Listen with the model (about 17 MB)')),
    h('p', { class: 'muted small left' }, 'Off by default. Tick this to download a small listening model (about 17 MB, once, from this site, kept on this device) so My turn can also confirm a whole word. It never says a word is wrong. It needs My turn to be on. This applies to every learner who uses this device.'),
    box,
  ];
}
