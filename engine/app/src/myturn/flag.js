// The switch for My turn with a microphone. OFF by default. On when a grown-up ticks it in the grown-up area (stored as the setting `myTurnListen`),
// or, in a dev or TEST build only (never in the build that ships), ?listen=1 in the page address (?listen=0 forces it off). A link shared with ?listen=1
// does nothing on the live site. With it off, nothing in this folder is loaded and nothing is downloaded.
// This file is the only part of the feature the lesson screens import directly; everything else is fetched on demand after the switch is on.
import * as db from '../db.js';

export const SETTING = 'myTurnListen';

// true | false | null (no flag in the address)
export function urlFlag(search = location.search) {
  if (!(import.meta.env.DEV || import.meta.env.VITE_SG_TEST === '1')) return null;   // the live build has no page flags
  const v = new URLSearchParams(search).get('listen');
  return v === '1' ? true : v === '0' ? false : null;
}

export async function listenOn() {
  if (import.meta.env.VITE_ARTIFACT === '1') return false;   // the claude.ai viewer copy has no listening files
  const u = urlFlag();
  if (u !== null) return u;
  try { return !!(await db.setting(SETTING)); } catch { return false; }
}
