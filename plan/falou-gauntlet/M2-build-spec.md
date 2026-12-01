# M2 build spec: My turn with a microphone, first shippable version (verified by running the code, 2026-11-30)

Source: PLAN-v6.md ("Speak, listen, close", 3.1 to 3.5, M2) and the listening spike (`spike-listening/REPORT.md`). Where the plan and what runs disagree, what runs wins; every such case is in section 2.
Base: `origin/master` (after PR 3). Branch `m2-speak-listen`. The whole feature is behind a switch that is **off by default**.

## 0. What the measurement allows (and what this PR therefore does and does not do)

- No model can judge a child's single sound yet. **Single sounds get no machine judgement**: record, hear the teacher's clip then your own voice, tap "I said it right" or "Again".
- For a whole word, Cactus Whistle used **without a keyword list** accepted about 72% of correct child readings and about 7% of wrong ones. So it may **confirm** a word. It never says "wrong": anything that is not the expected word (another word, nothing usable, too slow, no model) gets the same quiet treatment: the teacher says the word again sound by sound, the learner may try once more or tap "I said it right". No red, no mark.
- Nothing here measures accuracy on children. The tests below prove the wiring, with a fake microphone playing clean text-to-speech clips.

## 1. What was verified in the code and in Whistle's real web build

| Check | Result |
|---|---|
| Where Whistle's browser build lives | Hugging Face `Cactus-Compute/cactus`, `releases/4.2.2/wasm/{cactus.js, cactus.wasm, cactus.h}` (the engine; release manifest gives sizes and SHA-256) and `Cactus-Compute/whistle/whistle.cact` (weights). Both repos are Apache-2.0; the licence text of each is the file `LICENSE` in the repo. The page `cactuscompute.com/blog/whistle` runs the same build "in this tab". |
| Sizes | `whistle.cact` 16,919,407 bytes; `cactus.wasm` 1,409,412; `cactus.js` 62,319. **Total 18,391,138 bytes (17.5 MiB)**. Each is far under GitHub's 100 MB file limit, so all three are kept in the repo (`public/whistle/`) and served from our own origin. SHA-256 in `engine/app/src/myturn/files.json` and `tools/check_whistle.py`; they equal the engine release manifest's. |
| How it is loaded | `cactus.js` is an Emscripten module (`createCactus({wasmBinary})`, global `var createCactus`). Exports used: `_cactus_load(ptr, BigInt n)`, `_cactus_set_threads`, `ccall('cactus_transcribe', ...)` (pcm pointer, sample count, language, keywords, word timestamps, out buffer), `_malloc/_free`, `HEAPU8`, `UTF8ToString`. The page passes the WASM bytes as `wasmBinary`, so the module fetches nothing by itself. The answer is JSON `{"text", "language", "words": [{word, start, end, probability}]}`. |
| Threads / cross-origin isolation | **None needed.** `cactus.js` contains no `SharedArrayBuffer`, `Atomics`, `pthread` or `crossOriginIsolated` use (grep). It runs single-threaded, which is what GitHub Pages (no COOP/COEP headers) allows. Run in a Web Worker so a slow decode never freezes the screen. |
| Audio it wants | 16 kHz mono float samples in [-1, 1], any length up to 30 s per pass. Our page captures at the device rate (48 or 44.1 kHz), resamples to 16 kHz mono (OfflineAudioContext, box-average fallback). Quiet audio returns an empty transcript. |
| Speed on this machine | Node 20, one thread, desktop CPU: engine start 27 ms, weights load 87 ms, one word 110 to 400 ms (10 clips). In Chromium (headless, this machine): worker start + weights load 122 ms; answer 500 to 640 ms after the end of the take (includes decoding). Phones and Chromebooks: **not measured** (section 6). |
| Download speed | Local server only (instant). Real 4G or school Wi-Fi speed: **not measured**. 17.5 MiB is about 12 s at 12 Mbit/s and about 3 minutes at 1 Mbit/s [arithmetic]. |
| Cost of recording with MediaRecorder | MediaRecorder compresses with Opus. Measured: a clean "cat" clip went in and Whistle heard "CAT." from raw samples and "CAPT." after an Opus round trip (at 32, 64 and 128 kbit/s). So capture is **raw samples through Web Audio** (AudioWorklet, ScriptProcessor where there is no worklet); MediaRecorder is only the second choice. |
| Fake-microphone caveat | Chromium's fake microphone does not hand back the file bit for bit: through it the clip of "cat" was heard as "CANT." and "got" as "God.", while "sat" and "rat" came back right. Tests use the words that survive (sat, rat). It is a test-device property, not evidence about children. |
| Switch | `engine/app/src/myturn/flag.js`: stored setting `myTurnListen` (IndexedDB, same store as `helperMode`), missing = off; `?listen=1` forces on, `?listen=0` forces off; always off in the claude.ai Artifact copy. |
| Step loop | `engine/app/src/session.js` is **not edited** (another builder adds the answer record there and in `db.js`). The two microphone turns hook into the screens the loop calls: `screens/meetsound.js` (the "Your turn" beat of `hear`) and `screens/blend.js` (after the last letter tile of "Blend it"). `screens/read.js` is multi-word text; no My turn there in this version. |
| Service worker | `public/sw.js` handled every same-origin GET: a `/whistle/` request would have fallen into the "json, manifest" branch and been copied into the code cache. One line now returns before any handling for `/whistle/`. Cache names: the page keeps the files in `sound-garden-whistle-v1` (starts with `sound-garden-`, is not `sg-v1`, does not start with `sound-garden-code-`, so `cleanup()` never deletes it). Precache lists only manifest files, so `public/whistle/` is not precached. |
| CI gates that touch this | `check_finch.py` scans `engine/app/src` and `src` for network calls (`fetch('http...`) and tracking words: green. `size_budget.mjs`: play first load 608,293 bytes gzip against baseline 605,531 +10% (the privacy screen and the two flag imports are in it; the listening code is a separate chunk that is not part of the first load). |

## 2. Where the plan was wrong or unsafe against the code

1. **Plan 3.3** says the model is loaded after a pre-screen on the first My turn. This build uses the grown-up area as the switch (owner's brief) and downloads when it is ticked; a first My turn with the switch on but no files tries one download in the background and, until it finishes, the turn is "hear yourself and choose".
2. **Plan M2** lists a keyword list (3.1). The spike measured Whistle **without** one; this build uses none.
3. **MediaRecorder** (the obvious capture) loses the word to compression (section 1). Raw samples instead.
4. **`/whistle/` through the service worker** would have duplicated 18 MB in the code cache (section 1). Excluded.
5. **Made-up words** are not sent to the model (it leans towards real words): they get "hear yourself and choose". Only `kind: 'real'` words are judged.
6. **The privacy page** says the app does not record or listen to anyone or use the internet. That sentence stays word for word while the switch is off and is replaced by a true one while it is on.

## 3. Changes, with file and line

| # | Change | File : lines |
|---|---|---|
| 1 | The files, unmodified, plus licences | `public/whistle/{whistle.cact, cactus.wasm, cactus.js, LICENSE-whistle.txt, LICENSE-cactus-engine.txt}` |
| 2 | Licence entries per file | `NOTICE` |
| 3 | Size and hash list (source of truth) | `engine/app/src/myturn/files.json` |
| 4 | Switch, off by default | `engine/app/src/myturn/flag.js` (all) |
| 5 | Pure logic: what the model's answer means, silence test, clip length | `myturn/match.js`, tests `match.test.js` |
| 6 | Download with progress, size and SHA-256 check, own cache, delete | `myturn/model.js`, tests `model.test.js` (failure per kind, retry fetches only missing files, abort) |
| 7 | Microphone: support check, raw-sample capture, WAV playback, 16 kHz resample, MediaRecorder fallback, drop | `myturn/rec.js`, tests `rec.test.js` |
| 8 | The listener: Web Worker built from a string, load from cache, time limit, strikes | `myturn/listen.js` |
| 9 | The turn itself (one state machine for sounds and words) | `myturn/turn.js`, `myturn/myturn.css` |
| 10 | Mount points and background load | `myturn/index.js` |
| 11 | Grown-up switch, progress, failure, delete | `myturn/toggle.js`, `myturn/settings.js`; wired at `engine/app/src/privacy.js:5, 39-40, 49, 58` |
| 12 | Sound turn hook (3 small edits) | `engine/app/src/screens/meetsound.js:13, 114, 116-118` |
| 13 | Word turn hook (1 edit) | `engine/app/src/screens/blend.js:10, 45-48` |
| 14 | `/whistle/` left alone by the worker | `public/sw.js:12, 61` |
| 15 | Static gate | `tools/check_whistle.py`; `package.json` `gates`; `.github/workflows/ci.yml` |
| 16 | Browser tests with a fake microphone | `tests/test_myturn.py`, `tests/fixtures/mic/*.wav`; `tests/conftest.py` (shared `pw` fixture, `whistle/` linked into test builds) |
| 17 | Unit tests picked up by vitest | `vite.config.js:37` |

## 4. What a learner sees

| Case | Single sound ("Your turn" beat) | Whole real word (after the letters are tapped) |
|---|---|---|
| Switch off | exactly today's screen | exactly today's screen |
| Switch on, microphone works | big mic button; tap, say it, tap Done (or it stops itself after 4 s); the teacher's sound plays, then your own voice; buttons **I said it right** / **Again** | same with 5 s; then the model runs. Heard the word: the letters light, a warm line, on to the next step. Anything else: the sounds one by one, then the word, then **Try again** (once) or **I said it right**. No red, no "wrong" |
| Permission denied / no microphone | one calm line, and the old "I said it" / "Again" buttons come back | same, the old "I said it" button comes back |
| WhatsApp or other in-app browser, no recorder, no Web Audio | the old screen, untouched (`my-turn` trace says why) | same |
| Model not downloaded, failed to download, corrupt, failed to start | not used for sounds | "hear yourself and choose" (teacher's word, own voice, **I said it right** / **Again**) |
| Device too slow (answer later than 6 s, start later than 20 s) | not used | same fallback; two slow turns switch the listener off for the visit |
| Made-up word | n/a | "hear yourself and choose" |
| Learner leaves the screen mid-turn | microphone released, take dropped | same |

The recording is in memory only: a Blob or sample array, dropped (URL revoked, arrays nulled, tracks stopped) when the turn ends. Nothing is written to IndexedDB, Cache Storage or the network. The model's answer is written to the session trace (`window.__engine.trace`, entry `heard`: word, text, result, ms, why) and nowhere else.

## 5. Exit tests (all automatic; run `python3 -m pytest tests/test_myturn.py`, `npm test`, `npm run gates`)

| Exit test | Where |
|---|---|
| Confirmed: the fake microphone plays the clip of "sat"; the real Whistle in the page hears "sat"; trace shows the teacher's clip first; praise; lesson goes on; only this site was contacted; no non-GET request; model in `sound-garden-whistle-v1` and nowhere else; no recording in IndexedDB | `test_word_confirmed` |
| Not confirmed (clip of "rat" where "sat" was asked): heard "rat" is `other`; no red element, no wrong/incorrect words; sounds s, a, t then the word; Try again once; then only I said it right; self-report closes | `test_word_not_confirmed_never_says_wrong` |
| Nothing usable: silence is `nothing`/`quiet`, not sent to the model | `test_word_nothing_usable` |
| Fallbacks, each leaves the lesson completable: permission denied; no microphone; no MediaRecorder (still works from samples); nothing to record with; WhatsApp user agent; model fails to load; device too slow (`?listenlimit=1`); MediaRecorder path | `test_fallback_*`, `test_no_mediarecorder_*`, `test_old_recorder_path_*` |
| Single sound: own voice played from a `blob:` URL after the teacher's sound; no `heard` entry; no `/whistle/` request; no whistle cache | `test_sound_turn_hear_yourself_and_choose` |
| Switch off equals today: old screens, no trace, no `/whistle/` request, the listening chunk not even loaded, no whistle cache, microphone permission still `prompt`; `?listen=0` beats a stored switch | `test_switch_off_is_today`, `test_listen_zero_*` |
| Grown-up switch: progress bar, "kept on this device", paragraph rewritten while on, files kept when off, delete removes the cache; failed download shows a clear message and Try again works | `test_grownup_switch_*`, `test_download_failure_*` |
| Offline after first load: network cut, new page, model from cache, word confirmed, no `/whistle/` request | `test_works_offline_after_first_load` |
| Size gate with the switch off | `node tools/size_budget.mjs` (608,293 against baseline 605,531 +10%) |

These prove the wiring. They do not prove accuracy on children.

## 6. Not done, not verified

- Accuracy on children, on phones, with local accents: not measured here (W0 in the plan is the gate for that).
- Speed on a cheap Android phone and on a Chromebook: not measured; the 6 s answer limit and 20 s start limit are guesses [estimate, untested]. The owner's two-device try-out below is the measurement.
- Real download speed over a mobile network: not measured.
- No My turn after the `read` step (multi-word text) and no machine note stored (another builder adds the answer record).
- Safari/iOS: not run. Raw capture needs `AudioContext`; if missing, MediaRecorder is used.
- Microphone processing (noise suppression, gain) is left at the browser defaults; whether turning it off helps children is untested.
