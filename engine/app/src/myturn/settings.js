// The listening setting's download area: progress, kept size, a clear failure with "Try again", and "Delete the download". Loaded by toggle.js.
import { h } from '../ui.js';
import { model, mb, TOTAL, WHY } from './model.js';
import { micSupport } from './rec.js';

let job = null;   // { ac, box } while a download runs

export async function render(box, on) {
  if (on && job) return;   // a download is already running and showing its progress
  box.replaceChildren();
  const msg = t => h('p', { class: 'lis-msg' }, t);
  const kept = await model.installed();
  if (!on) {
    if (job) { job.ac.abort(); job = null; }
    if (kept) box.append(msg(`Listening is off. ${mb(TOTAL)} MB are still kept on this device.`), row(del(box)));
    return;
  }
  const sup = micSupport();
  if (!sup.ok) box.append(msg(sup.reason === 'inapp' ? 'This looks like an app browser (for example inside WhatsApp), which often blocks the microphone. Open Sound Garden in Chrome. Until then My turn works without the microphone.' : 'This browser cannot record. My turn works without the microphone.'));
  if (kept) { box.append(msg(`Listening is on. ${mb(TOTAL)} MB are kept on this device and work offline.`), row(del(box))); return; }
  download(box);
}

const row = (...b) => h('div', { class: 'lis-row' }, ...b);
const del = box => {
  const b = h('button', { class: 'btn ghost', type: 'button' }, 'Delete the download');
  b.addEventListener('click', async () => { await model.remove(); render(box, !!document.getElementById('listen-on')?.checked); });
  return b;
};

async function download(box) {
  if (job) return;
  const ac = new AbortController(); job = { ac, box };
  const bar = h('progress', { max: '100', value: '0', 'aria-label': 'Download progress' });
  const line = h('p', { class: 'lis-msg' }, `Downloading ${mb(TOTAL)} MB, once…`);
  const holder = h('div', {}, line, bar); box.append(holder);
  try {
    await model.install({ signal: ac.signal, onProgress: ({ loaded, total }) => { bar.value = total ? Math.round(loaded / total * 100) : 100; line.textContent = `Downloading ${mb(loaded)} of ${mb(total)} MB…`; } });
    job = null; render(box, true);
  } catch (e) {
    job = null;
    if (e && e.code === 'aborted') return;
    holder.replaceChildren(msg2(WHY[e && e.code] || 'The download did not finish.'), row(retry(box)));
  }
}
const msg2 = t => h('p', { class: 'lis-msg' }, t);
const retry = box => {
  const b = h('button', { class: 'btn primary', type: 'button' }, 'Try again');
  b.addEventListener('click', () => { box.replaceChildren(); download(box); });
  return b;
};
