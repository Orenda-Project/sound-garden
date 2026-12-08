# Sound checker v2: wiring into My turn (behind a switch, confirmable sounds only)

Status: NOT shippable as a general checker. It may say a quiet "I heard that sound" for 10 sounds: **ey, ay, aw, sh, v, h, b, p, w, y**. It never says "wrong", never shows red, never changes a streak, level, star or the weakness record. Evidence and limits: `../ROUND-2.md`.

## Files (this folder)
- `sound_checker.onnx` 494,839 bytes (fp32, 122,587 params). Inputs `logmel` float32 [1,40,101] (layout [40][101]) and `valid` float32 [1,101] (0/1). Output `probs` float32 [1,43], softmax, order = `keys` in `mel_config.json`.
- `mel_config.json` (47 KB): window, mel filterbank, keys, front-end constants.
- `featurize.cjs`: pure JS front end, one tight clip of 16 kHz mono float32 in, `{mel, valid}` out. Pads to 1600 samples, crops to the centre 16000, centres in a 16000-sample window of zeros, log-mel of the whole window, subtract max, clamp -9, `valid` marks frames whose centre is inside the clip. Do not change a step: parity with training depends on all of them. About 12 ms per clip in node (naive DFT; an FFT would be faster). `featurize_dump.cjs` is the test harness.
- `thresholds.json`: per sound `confirm` and `threshold`; for the 10 confirmable sounds also the measured test numbers. Sounds with `confirm: false` get no automatic check.
- Parity check: `gauntlet/repro_200.py` (spark) must print PASS (200 test clips, JS front end then ONNX versus evaluation scores, max diff under 1e-3; measured 3.3e-4). Re-run it after any change to the model, front end or onnxruntime version.

## Wiring (matches the existing My turn code in `engine/app/src/myturn/`)
1. **Second switch, default OFF, under the first.** `flag.js` already gates everything on `myTurnListen`. Add `SOUND_CHECK = 'myTurnSoundCheck'` next to `SETTING`, read it with `db.setting`, and `soundCheckOn()` = `listenOn() && setting`. Test-build page flag `?soundcheck=1` only under the same DEV / `VITE_SG_TEST` guard as `urlFlag`. In `toggle.js` add a second checkbox shown only when listening is on, with a one-line plain note: "Quietly says 'I heard it' for some sounds. It never says a sound is wrong." Add the new files to `files.json` (name, size, sha256) so `tools/check_whistle.py` covers them; update `PRIVACY_ON` (same device-only, never-sent wording; extra download about 0.5 MB plus the onnxruntime-web wasm).
2. **Load on demand only.** With the switch off nothing is fetched. With it on, `index.js` `mountSound` lazy-imports a new `myturn/soundcheck.js`: onnxruntime-web (wasm, `numThreads = 1`, no cross-origin isolation, same constraints as `listen.js`), the ONNX and `mel_config.json`, cached by `model.js` like the whistle files. Run it in a Web Worker so the 12 ms front end plus about 2 ms network never touches the UI thread. Load failure, no wasm or a time limit (reuse `listen.js` `limits`: two slow turns switch it off for the visit) means silently no check.
3. **Where it runs.** Only in `mountSound` (single sounds, `meetsound.js` "Your turn" beat), only for the sound being taught, `pid` mapped to a key in `keys`, and only if `thresholds.sounds[key].confirm === true`. Any other sound: do nothing, the turn is exactly today's "hear the teacher, hear yourself, choose".
4. **Feeding it.** After the learner stops recording, take the recorded samples (already 16 kHz mono in `rec.js`), trim leading and trailing silence, drop clips shorter than about 100 ms (no check), then `featurize` the tight clip (never pad it yourself) and run the ONNX with batch size 1.
5. **Decision.** `heard = probs[index(key)] >= thresholds.sounds[key].threshold`. If true: `turn()` plays its existing gentle positive (`teacher.ack('sound')` style) and may light the "I heard it" mark. If false: show nothing. No cross, no "try again" caused by the checker, no different audio. A miss must be indistinguishable from the checker being off, because the checker misses about 3 of 10 correct tries and cannot tell a half-right sound from a right one.
6. **Logging.** Never into the weakness record as proof or failure. At most `mark('my-turn', { step: 'sound-heard', key, p })` for the grown-up diagnostics, same as the other `my-turn` marks. A heard result is not an event for `learner.js`; a non-heard result is never recorded at all.
7. **Copy.** Positive only, and soft: "I heard that one." not "Correct", "Perfect" or a score. Never imply the app can tell right from wrong.

## What must not happen
- Never mark a child wrong, never show a negative state, never withhold progress because the checker stayed silent.
- Never extend to unlisted sounds (the other 33 are unchecked) without a new round on real recordings.
- Never ship it on by default. Keep it off until the recording set in `ROUND-2.md` (about 40 Pakistani children, cheap Android phones, held sounds, blind labels) has been scored on this ONNX path and the list re-derived from it.
- Do not re-tune thresholds on the children you test with.

## Known risks to test in a real browser before anyone turns it on
Held 0.5 to 2 s sounds (training saw 60 to 250 ms cuts; clips over 1 s are centre-cropped), phone microphone gain and noise, first-run download on weak connections, onnxruntime-web size (about 10 MB class) against the 17 MB listening files already on offer, and iOS Safari wasm limits. None of these was measured here; only python onnxruntime and node 20 were.
