// The two switches for My turn. Each can be turned off by a grown-up in "Settings and privacy".
//   turnOn()   "My turn" (record yourself, hear the teacher then yourself, tap "I said it right" or "Again"). ON by default, for everyone (owner decision 2026-12-01).
//              Stored as the setting `myTurn`; only an explicit false (a grown-up unticked it) turns it off. The microphone is asked for only when the learner taps it.
//   listenOn() "Listen with the model" (the on-device listening model, about 17 MB). OFF by default. On when a grown-up ticks it in the grown-up area
//              (stored as `myTurnListen`; a device where it was already ticked keeps it). With it off nothing is downloaded and no model code is loaded.
//   soundCheckOn() "I heard it" (the round-2 sound checker, about 0.5 MB, for ten single sounds only). OFF by default and only ever on when listenOn() is on too:
//              a grown-up ticks it under the listening switch (stored as `myTurnSoundCheck`). It can only say a quiet "I heard it"; see soundcheck.js and docs/sound-checker/ROUND-2.md.
//              Unticking listening (toggle.js) also unticks this one, clears its stored setting and deletes its cached files, so re-ticking listening never brings it back on.
// In a dev or TEST build only (never in the build that ships): ?listen=1 / ?listen=0 force the model switch, ?soundcheck=1 / ?soundcheck=0 force the sound check (still needs listening on), ?myturn=0 forces My turn off.
// A link shared with these flags does nothing on the live site.
// This file is the only part of the feature the lesson screens import directly; everything else is fetched on demand.
import * as db from '../db.js';

export const SETTING = 'myTurnListen';
export const TURN_SETTING = 'myTurn';
export const SOUND_CHECK = 'myTurnSoundCheck';

const testBuild = () => import.meta.env.DEV || import.meta.env.VITE_SG_TEST === '1';

// true | false | null (no flag in the address)
export function urlFlag(search = location.search, name = 'listen') {
  if (!testBuild()) return null;   // the live build has no page flags
  const v = new URLSearchParams(search).get(name);
  return v === '1' ? true : v === '0' ? false : null;
}

export async function turnOn() {
  if (import.meta.env.VITE_ARTIFACT === '1') return false;   // the claude.ai viewer copy has no microphone turn
  const u = urlFlag(location.search, 'myturn');
  if (u !== null) return u;
  try {
    const v = await db.setting(TURN_SETTING);
    if (v !== undefined) return v !== false;   // an explicit My turn choice always wins
    // one-time migration: a grown-up who unticked the OLD single switch (stored myTurnListen === false) keeps My turn off. Unset or true: on.
    if ((await db.setting(SETTING)) === false) { await db.setting(TURN_SETTING, false); return false; }
    return true;
  } catch { return true; }
}

export async function listenOn() {
  if (import.meta.env.VITE_ARTIFACT === '1') return false;   // the claude.ai viewer copy has no listening files
  const u = urlFlag();
  if (u !== null) return u;
  try { return !!(await db.setting(SETTING)); } catch { return false; }
}

// the sound checker's own switch: default off, and never on while listening is off (a grown-up who turns listening off turns this off with it)
export async function soundCheckOn() {
  if (!(await listenOn())) return false;
  const u = urlFlag(location.search, 'soundcheck');
  if (u !== null) return u;
  try { return !!(await db.setting(SOUND_CHECK)); } catch { return false; }
}
