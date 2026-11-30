// The grown-up setting for listening (shown in "Settings and privacy"). Small on purpose: it is part of the privacy screen. The download, its progress and
// the failure messages live in settings.js, which is fetched only when this switch is on or being turned on.
import { h } from '../ui.js';
import * as db from '../db.js';
import { SETTING, listenOn } from './flag.js';

export const PRIVACY_ON = 'Listening is on. It still shows no ads and does not ask for the camera, location, contacts or files. When a learner taps the microphone, Sound Garden records what they say in memory only, plays it back to them, and for a whole word a small model on this device can confirm the word. The listening files (about 17 MB) are downloaded once, from this site and nowhere else. The voice is dropped when the turn ends; it is never saved and never sent anywhere. Deleting the app deletes everything.';

// returns the rows to put on the page, and keeps `privacyP` (the "does not record or listen" paragraph) true to the switch
export function listenSetting(privacyP, privacyOff) {
  if (import.meta.env.VITE_ARTIFACT === '1') return [];   // the claude.ai viewer copy ships no listening files
  const cb = h('input', { type: 'checkbox', id: 'listen-on', class: 'chk' });
  const box = h('div', { class: 'lis-box', 'aria-live': 'polite' });
  let ui = null;
  const sync = async on => {
    if (privacyP) privacyP.textContent = on ? PRIVACY_ON : privacyOff;
    if (on || ui) { ui = ui || (await import('./settings.js')); ui.render(box, on); }
  };
  listenOn().then(on => { cb.checked = on; sync(on); }).catch(() => {});
  cb.addEventListener('change', async () => {
    try { await db.setting(SETTING, cb.checked); } catch { /* no db: the box shows the choice for this visit */ }
    sync(cb.checked);
  });
  return [
    h('label', { class: 'chkrow', for: 'listen-on' }, cb, h('span', {}, "Listen to the learner's voice (My turn)")),
    h('p', { class: 'muted small left' }, 'Tick this to let the learner record a sound or a word, hear themselves, and tap "I said it right". For whole words a small listening model (about 17 MB, downloaded once from this site and kept on this device) can also confirm the word. It never says a word is wrong. The first time, the browser asks to use the microphone. Off by default.'),
    box,
  ];
}
