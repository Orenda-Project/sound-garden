// The listening model's side of a turn. Fetched with import() ONLY when a grown-up has switched "Listen with the model" on (index.js asks listenOn()
// first). With it off, none of this file, listen.js, model.js or match.js is ever loaded, and nothing is downloaded.
import { model } from './model.js';
import * as listen from './listen.js';
import { judgeHeard, usable } from './match.js';
import { urlFlag } from './flag.js';
import { mark } from '../audio.js';

let tried = false;
// get the listener ready in the background: load it if the files are kept; if they are not (the test flag, or a download that failed earlier) try
// to fetch them once per visit. Never blocks, never shows an error: a turn that finds no listener is "hear yourself and choose".
export async function preload() {
  try {
    if (!(await model.installed())) {
      if (tried || navigator.onLine === false) return;
      tried = true;
      mark('my-turn', { step: 'download', flag: urlFlag() });
      await model.install();
    }
    await listen.ensure();
    mark('my-turn', { step: 'loaded', ms: listen.state().initMs });
  } catch (e) { mark('my-turn', { step: 'load-failed', why: (e && e.code) || String(e && e.message) }); }
}

export const limit = () => listen.limits().run;

// decode the take, run the listener. Never throws: the answer is always one of expected | other | nothing | skipped
export async function analyse(t, word) {
  try {
    const pcm = await t.pcm();
    if (!pcm) return { heard: 'skipped', why: 'decode' };
    if (!usable(pcm)) return { heard: 'nothing', why: 'quiet' };
    if (!(await model.installed())) return { heard: 'skipped', why: 'nomodel' };
    const r = await listen.transcribe(pcm);
    if (import.meta.env.DEV || import.meta.env.VITE_SG_TEST === '1') {   // test builds only: ?listenhear=<word> replaces what the model heard (the model still runs)
      const forced = new URLSearchParams(location.search).get('listenhear');
      if (forced) r.text = forced;
    }
    return { heard: judgeHeard(r, word), text: r.text, ms: r.ms };
  } catch (e) { return { heard: 'skipped', why: e && e.slow ? 'slow' : 'error' }; }
}
