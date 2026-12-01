// What the on-device listener's answer means. Pure functions, no browser needed (match.test.js).
// The rule that matters: the model may CONFIRM a word. It never says "wrong". Anything that is not the expected word is "other" or "nothing", and the
// turn treats both the same way (the teacher says the word again sound by sound; the learner tries once more or taps "I said it right").

export const MIN_RMS = 0.004;   // a take quieter than this is treated as silence and never sent to the model (it would only hear its own noise)
export const MAX_SECONDS = 8;   // a take longer than this is cut: a single word never needs more

// the words of a transcript, lower case, letters and apostrophes only ("Cat!" -> ["cat"], "\"Pig.\"" -> ["pig"])
export function tokens(result) {
  const text = typeof result === 'string' ? result : result && result.text;
  return String(text || '').toLowerCase().replace(/[‘’]/g, "'").match(/[a-z]+(?:'[a-z]+)*/g) || [];
}

// 'expected' = the expected word is among the words heard; 'other' = words were heard but not that one; 'nothing' = no words
export function judgeHeard(result, expected) {
  const toks = tokens(result);
  if (!toks.length) return 'nothing';
  const want = String(expected || '').toLowerCase().replace(/[^a-z']/g, '');
  return want && toks.includes(want) ? 'expected' : 'other';
}

export function rms(pcm) {
  if (!pcm || !pcm.length) return 0;
  let s = 0;
  for (let i = 0; i < pcm.length; i++) s += pcm[i] * pcm[i];
  return Math.sqrt(s / pcm.length);
}

// a take the model should hear: not silent, not longer than MAX_SECONDS (16 kHz mono)
export function usable(pcm) {
  return !!pcm && pcm.length >= 1600 && rms(pcm) >= MIN_RMS;   // at least 0.1 s
}
export function clip(pcm) {
  const max = MAX_SECONDS * 16000;
  return pcm.length > max ? pcm.subarray(0, max) : pcm;
}
