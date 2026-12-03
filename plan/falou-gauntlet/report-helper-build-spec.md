# Report and practice helper: build spec (M5 thin view + M6b helper)

Source: PLAN-v6 sections 1.1, 1.2, 3.5, 5.3, M5, M6b. Where the stores and the code differ from the plan, the code wins and this page says so.

## What is built
1. **Grown-up report** (lazy chunk, reached from the existing grown-up hub, behind the existing sum gate). One screen per chosen learner.
2. **Practice my sounds** (lazy chunk): a tile on Home that exists only when at least one sound is "still growing", and a short session.

No change to: database version or stores, `public/sw.js`, lesson content, audio, the listening model. Extra data (trust per sound, helper runs, step-backs) lives in the existing `settings` store under the keys `aiTrust:<pid>` and `helper:<pid>`.

## One profile, filtered (helper/profile.js, pure)
`buildProfile({events, rolled, taught, trust})` folds the events with `learner.js` (same rules, same TUNING) after one filter, the provisional-evidence rule (PLAN 3.5):
- a machine event is `ev:'heard'` with `src:'machine'`.
- A machine **right** reading is positive evidence (kept), unless that sound's trust is 0.
- A machine **misreading** is a note. It is kept only for a sound that the learner's own taps or tiles also missed (a non-machine `mx` on that sound), on 1 day (trust 1) or 2 days (trust 0.5), and only for those sounds. Otherwise it is dropped from the profile. Deviation from PLAN 3.5(b): "the same misreading heard again on another day" does not confirm by itself, because the stored event does not say which sound the model heard changed; a machine-only repeat stays a note.
- So a machine-only note never makes a sound "still growing", never starts the helper, never reaches the report.
- "It was right" on a sound: deletes that sound's machine misreading events from `events`, halves its trust (1 to 0.5, then 0), rebuilds the skill records. Tap and tile evidence is untouched.
Result per taught sound: state (knows it / still growing / not met yet), counts (right of tries, days, real and made-up apart), the mix-ups from taps and tiles (wrong option, with how often), whether machine evidence is counted, one plain reason.

## Report (helper/report.js)
Learner picker (only when 2+ learners). Two or three sentences first (fixed templates). Then three groups; each sound: letters, one example word with its clip (speaker button), counts ("right 7 of 9, on 3 days"), "Real words 5 of 6 · Made-up words 2 of 3", one reason, "It was right" when machine evidence is counted. Kind words only (a unit test scans every template for banned words). Empty state for a learner with no answers. "Share" opens a read-only box with the text and a Copy button; nothing is sent.

## Helper (helper/plan.js pure, helper/run.js screens)
- **Sounds**: still-growing sounds only, sounds with a recorded mix-up first (most picks, then lowest estimate), at most 2 per session.
- **Steps per sound** (a step with no clip or no material is skipped): (a) hear the sound again (`ph:` clip); (b) contrast pair: the sound and the one the learner picked instead (latest, most frequent recorded wrong option; a letter or a sound id mapped to a taught letter), through the existing "What does it say?" screen; (c) build 2 (one sound) or 1 (two sounds) words with tiles (existing `spellWord`); (d) read 2 or 1 words (existing read-and-pick `gate`); (e) at the end, if a course story uses that sound and only taught patterns and has audio, offer it (existing `read`).
- **Words**: lexicon words (real first, then made-up) with a whole-word clip whose every grapheme is taught (same splitter and taught set as Practice and Sound it out), containing the sound. Taught = what the learner's passed sittings taught.
- **Writes**: every turn goes through the same `weakness.log` and Leitner `review` as lessons; the runner copies the sitting shell (`.sitting`, header, close, progress bar) so styles and screens are the same.
- **Step back**: a sound that had helper rounds on 2 earlier days and is still growing is practised through the sound taught just before it in the lesson order; the step-back is stored and the report says "We went back to 'c' first."
- A session records `{day, skill, n, right}` per sound in `helper:<pid>`.

## Not changed for the learner
Home is rendered as before; the tile is added after render, only when a still-growing sound exists. Nothing else on any learner screen changes.

## Tests
Unit (vitest, tests/js/helper.test.js): grouping, machine filter, reasons, sentences, banned words, sound picking, contrast choice, word choice, story choice, step-back, steps. Browser (tests/test_helper.py): a learner whose record has one repeated wrong option on 2 days gets the tile and the contrast; the report groups; machine-only evidence shows no tile and no report line; "It was right" removes it; no tile and unchanged Home when nothing is still growing; layouts at 360x640, 412x915, 800x1280, 1440x900, 640x360 (no overflow, targets 44 px).
