# M3 build spec: the weakness record (verified by running the code, 2026-11-30)

Source: PLAN-v6.md (the profile, M3a/M3b-1/M3b-2/M3b-3, learner rules 5.2/5.3, guess formulas 4.2 of v5, "local date") and critic-r4-build.md (the 15 `.record(` sites).
The plan was checked on paper only. Where it disagrees with the running code the code wins; every such case is in section 2.
Base: master after PR 3 (`content-sound-tags-correctness`). Branch `m3-weakness-record`. Scope: M3a (skills from the lexicon), M3b-1 (database), M3b-2 and M3b-3 (all
hooks) and the three UTC date sites of M3c. Not in scope: any grown-up screen, placement, helper, day limit, next-day warm-up, anything with the microphone.

## 1. What was verified in the running code

| Check | Result |
|---|---|
| Sites that call `ctx.record(` | 15 in 11 files, as the plan says (`session.js:130`, `attack.js:96`, `spell.js:36,79`, `l1mastery.js:69`, `check.js:42`, `levelcheck.js:39`, `warm.js:35`, `l1review.js:40,63`, `blend.js:56,61`, `l1oral.js:41,53,68`). All go through `ctx.record` (`session.js:103`). |
| Judged answers that never reach `ctx.record` | **Four in the Level 1 mastery check** (`l1mastery.js`): the letter-sound card (`letterSound`), the two tricky-word cards (`heartWord`, plain and in a sentence) and the "read" half of b/d/p/q (`gate`, no `record` call). Today they count toward the check but leave no Leitner card. They now call `ctx.log(...)` (events only), so the Leitner schedule is **unchanged**. |
| What a screen hands back today | `gate()` returns `{judged, correct, attempts}` (no pick, no position); a first-try timeout returns `judged:false`. `choice()` (`l1steps.js`) returns `{judged, correct}` and no pick. `spellWord()`/`spellLetter()`/`warmLetter()` return `{judged, correct}` only; their own `mark`s hold the pick. |
| `session.js` `record` | `if (!r.judged) return;` is the first line, so a first-try timeout left nothing. Now `ctx.log` runs first. |
| UTC day | `new Date().toISOString().slice(0, 10)` at `session.js:165`, `onboarding.js:236`, `screens/session/run.js:67`; no fourth (grep over `engine/app/src` and `src`). `prog.days` is only ever counted (`days.length`, `dayGarden`), never parsed as a date. |
| Database | `db.js` `VERSION = 1`, stores `settings`, `profiles`, `progress`, `cards` (index `profileId`). No `events`, no `skills`. Nothing deletes a profile except onboarding's "back" (`onboarding.js:27`, before any lesson). |
| Lexicon and options | `lexicon.json` + levels: 279 entries, `g` and `p` always the same length (0 mismatches). `options.json` + levels: 1,252 tap-gate items, 3,441 foils, **every foil has the same number of phonemes as its target**. 142 distinct letter-sound pairs appear in gate words; 195 in the whole lexicon (real + made-up). |
| Phoneme vocabularies | Lexicon `p` and options `p` are **different alphabets**: `cat` is `[k, a, t]` in the lexicon and `[k, ae, t]` in options; `box` is 3 sounds (`x` = `ks`) in the lexicon and 4 (`k`, `s`) in options; `ao-l`, `ng-k`, `kw` are one lexicon token and two options phonemes. 389 of 1,252 items differ in length. |
| `trace` marks | `gate-answer`, `gate-timeout`, `spell-word`, `spell-letter`, `warm-pick`, `l1-pick`, `selfcheck-answer`, `helper-judged` are the graded taps; `tools/events_audit.py` maps each 1:1 to an event. |
| Existing tests on this base | `npm test` 33 passed; `npm run gates` green; `size_budget` landing 100,891 / play 605,957 bytes gzip (master). |

## 2. Where the plan was wrong or unsafe against the code

1. **"All 15 sites" is not all judged answers.** Four mastery answers have no `record` call (above). Fixed with `ctx.log` (events only) so the Leitner schedule does not change.
2. **`m` from the lexicon `p` does not work as written.** The plan (4.2) says "from lexicon `p`" and the critic says "use the `cell` field". The `cell` label is not enough (a foil that differs in the first sound and the vowel is `onset+vowel`, two positions; `chain` foils differ anywhere) and lexicon `p` is a different alphabet from the option phonemes. The running rule: compare target and foil option phonemes position by position, map each differing phoneme back to its grapheme through the lexicon token width (`x`=`ks`=2, `qu`=`kw`=2, `ng-k`=2), and count a foil only when it differs in **exactly one grapheme**. 1,083 of 1,252 gate items give position evidence; the other 169 (heart-like words: come, does, who; and 40 where the two alphabets do not line up: att, lodd, ton) give none. Never a wrong number: no alignment means guess 1 = "this item says nothing".
3. **"101 skills" counts taught graphemes** (31 in Level 1 + 70 in Levels 2-4 = 101 with a sound in `g2p`). A word can use a grapheme with another sound (`s` in `as` is `z`; `a` in `was`), so the skills the answers touch are letter-**sound pairs**: `s:s` and `s:z` are two skills. 195 pairs occur in the lexicon. `x:ks` and `qu:kw` are one skill each (the lexicon already writes them as one token).
4. **`window.__engine.inSitting` (M3b-1) would stick.** The close button (`session.js:88`) and browser Back leave a sitting without running its end. A held-back `versionchange` would then never let the other window upgrade. The running rule: a sitting is on screen when `.sitting` is in the DOM; `db.js` waits 2 s at a time while it is.
5. **Tile guess `1 / C(n-k+r, r)` rarely applies early.** The tray adds extras only from sounds already met that are not in the word (`spell.js:58`). L1.02 has no extras (`sat`: n = k = 3, guess 1, no evidence) so early tile builds say nothing; that is correct, not a bug. A `ship` build (tray 5) gives 1/3 per sound; tests cover both.
6. **`hinted` is not in the plan.** `warm.js`, `spell.js`, `choice()` score a right answer as wrong in Leitner when the app pointed at it (`teacher.consumeHinted()`; and the `&&` short-circuits). The event keeps the real pick and `hint:1`; the learner gives a right-after-hint weight 0 (tuning `hintedRight`).
7. **`recordings`, `born` on cards, `aiTrust`, `ai` and `self` from M2** are not built: no microphone work here. `self` exists only for the existing "I read it right" button (`levelcheck.js` `selfCheck`), recorded and never counted.
8. **Event id.** The plan's string id `<pid>:<t>:<seq>` is replaced by an auto-increment number (`keyPath: 'id', autoIncrement`): no clash between two windows, no dependence on the clock. Events are ordered by it.
9. **`rolled` store (new).** The plan's roll-up folds old events "into counters", but a skill record is a cache that can be rebuilt; the folded history needs its own home or a rebuild would forget it. `rolled` holds one folded skill state per learner and skill; `rebuildSkills` starts from it.
10. **Oral first-sound pick.** The plan counts it as tap evidence for the first sound. It is hearing without print. It is recorded (with the skill) and counts at weight 0 (`TUNING.weight.oralTask`) until replayed on real logs.
11. **The Level 1 "x and qu" rule**: no code needed beyond the lexicon (it already has `x:ks`, `qu:kw`); `q` in the letter cards maps to `qu` (`letterSkill`).
12. **`gate()` first-try timeout.** `judged:false` for a first-try timeout; the event is written anyway (`to:1`, no pick).
13. **Hot-fix wording.** Page code reaches a phone on its next load (the worker serves `index.html` network-first); only worker changes wait. Nothing here changes the worker.

## 3. The record

### 3.1 Skill
`"<grapheme>:<sound>"` from the lexicon entry of the item, per grapheme (`c:k`, `sh:sh`, `x:ks`, `qu:kw`, `s:z`). Heart words (irregular on purpose) and syllables have none. Letter cards use `g2p` (`q` is `qu`).

### 3.2 Event (`eventSchema 1`, store `events`, `keyPath id`, auto-increment, index `pid`)
```
{ id, pid, t, day, ss, sit, st, it, kd, wk?, ev, n, ok, to?, hint?, rt?, pk?, pw?, ps?, nc?, pl?, sk, mx?, mu?, np? }
```
`day` local; `ss` one sitting run; `ev` `tap | tile | heard | self`; `n` 1 = first try, 2+ = a later try (kept, weight 0); `pk` what was picked; `pw` what kind of option
(`target`, a foil cell like `onset` / `vowel` / `onset+vowel` / `chain`, `letter`, `tile`, `phoneme`, `word`); `ps` position of the picked card, 0-based as drawn; `nc` cards or tray tiles;
`pl` the tiles in the slots; `sk [[skill, guess]]` every skill the item tests with the chance of being right by luck (1 = says nothing); `mx [[skill, instead]]` only when a wrong pick
points at exactly one skill (what sound/letter was chosen instead); `rt` ms from "can tap" to the tap (0 when the child tapped during the spoken prompt; tiles and letter cards are live
during it). Field-by-field comment: top of `engine/app/src/evidence.js`.

| Source | `ev` | Skills `sk` (guess) | Wrong pick points at |
|---|---|---|---|
| read-and-pick `gate()` | tap | each grapheme, `1/(1+m)`, `m` = foils that differ in exactly that grapheme | the one grapheme a one-grapheme foil differs in |
| letter card (`warm`, `spellLetter`, b/d/p/q pick, mastery letter) | tap | the letter's skill, `1/cards` | the target letter's skill (instead = letter or sound id) |
| tile build (`spellWord`) | tile | each grapheme, `1 / C(n-k+r, r)` | the skills of the wrong slots (instead = tile placed) |
| `choice()` picture/sound cards (oral, name/sound, tricky words) | tap | oral first sound: 1 skill, `1/3`; others none | oral first sound only |
| grown-up helper (`blend.js:56`, opt-in) | heard | every grapheme, 0.1 | none |
| "I read it right" (`selfCheck`) | self | every grapheme | never counted |

### 3.3 Skill record (`skills`, `keyPath id = "<pid>|<skill>"`, index `pid`; a cache) and `rolled` (same key, holds folded state of pruned events)
`{ id, pid, skill, skillSchema 1, prior 'p1', pL, by{tap,tile,heard,heardWeak}{n,k}, real{n,k}, madeUp{n,k}, self{n}, retries, days[last 10], firstDay, lastOkDay, proof{madeUp,tile,heard}, heardMiss[], mix{instead:{n,day}}, rts[last 9], taughtDay, migrated }`.
Three version names: database `VERSION` (2), `eventSchema` (1), `skillSchema` (1) + `TUNING.version` ('p1').

### 3.4 Learner rules (`engine/app/src/learner.js`, pure; every number in `TUNING`, each marked `[assumed]` or `rule`)
- First tries only. Retries counted as `retries`. Timeouts nothing. `self` nothing.
- An item with guess at or above the cut (taps 1, tiles 0.5) says nothing. Otherwise a Bayesian update with the stored guess (prior 0.2, learn 0.1, slip 0.1 all `[assumed]`).
- A wrong pick lowers only the skill in `mx`; two-grapheme misses lower none. A right pick raises every skill with evidence.
- Real words and made-up words counted apart (`real`, `madeUp`).
- **Still growing**: at least 5 first tries with evidence, on at least 2 local days, and `pL < 0.6` (or a person heard a miss on 2 days).
- **Knows it**: a right first try that is a made-up word, a tile build or a person-heard read, on a later local day than the sound was taught (or first seen), and `pL >= 0.6`. Real-word taps alone never. (`pL >= 0.6` is my addition: without it one lucky made-up tap could do it.)
- **Not met**: everything else, with a `why` (`unseen`, `few-tries`, `one-day-only`, `no-made-up-or-tile-proof`, `no-later-day-pass`, `not-yet-sure`).
- Patterned tapping: in one sitting, 14 of the last 20 first-try taps in one position and under 60% right: that sitting's taps count nothing (weight 0, mix-ups still noted).

## 4. Changes (file and place)

| File | Change |
|---|---|
| `engine/app/src/localday.js` (new) | `localDay(date)`: the phone's own calendar day. |
| `engine/app/src/evidence.js` (new, pure) | `buildEvents`, `gateLayout`, `tileGuess`, `letterSkill`, `wordSkills`. |
| `engine/app/src/learner.js` (new, pure) | `TUNING`, `emptySkill`, `applyEvent`, `foldEvents`, `classify`, `patternedSessions`. |
| `engine/app/src/weakness.js` (new, lazy chunk) | `log`, `rebuildSkills`, `afterSitting` (taught day + pruning), `init` (backfill once per `skillSchema.TUNING.version`), `view`; test hooks on `window.__engine.weakness`. |
| `engine/app/src/db.js` | `VERSION = 2`; `onupgradeneeded` branches on `oldVersion` (`<1` the four old stores, `<2` `events`, `skills`, `rolled`); `onblocked` shows a plain "Please close the other Sound Garden window." + Try again; `onversionchange` waits for the sitting to end; a `VersionError` reloads once; helpers `byPid`, `byPidFirst`, `countPid`, `addMany`, `putMany`, `write`. |
| `session.js` | lazy import of `weakness.js`; `ctx.log` + `runId`; `record` calls `ctx.log` first; `afterSitting` after the progress save; `localDay()`. About 8 changed lines; none inside the step loop. |
| `onboarding.js`, `screens/session/run.js` | `localDay()` (the other two UTC sites). |
| `gate.js`, `screens/spell.js`, `screens/warm.js`, `screens/l1steps.js` (`choice`) | the result carries `picks` (`{n, id/w/pl, cell, pos, rt, ok}`), `nc`, `hint`. |
| `screens/l1mastery.js` | four `ctx.log` calls for answers that never had a Leitner card. |
| `screens/blend.js`, `screens/levelcheck.js` | their hand-made results carry a pick so they are not "np". |
| `main.js` | `weakness.init()` in idle time after boot (lazy). |
| `vite.config.js` | vitest also reads `tests/js/**/*.test.js`. |
| `tools/check_db_version.py` (new), `.github/workflows/ci.yml` | the version never goes down: compare with `origin/master`; CI fetches the ref and uses `--require`. |
| `tools/events_audit.py`, `tools/engine-compat/tools/drive.py` | the 1:1 marks-to-events audit; `drive.py` runs it at the end of every walk. |
| `tools/make_db_v1_fixture.py`, `tests/fixtures/db-v1-live.json`, `tests/play.py` | capture and replay of a real version-1 database. |
| nine driver/helper scripts (`tools/sg_lib.py`, `make_gifs.py`, `engine-compat/tools/drive*.py`, `check_nav.py`, `check_failed_check.py`) | they opened the database as `indexedDB.open('sound-garden', 1)`, which now throws `VersionError` on a version-2 database; they now open it without a version. (`make_gifs.py` line 34 seeds a fresh version-1 database on purpose and is left.) |

## 5. Storage

Measured in Section 6 of the PR (bytes per event, events per sitting). Bound: at most `KEEP + BATCH` = 2,000 events per learner on the device; older ones fold into `rolled` (one small record per skill)
500 at a time, idle, after a sitting, in one transaction with the delete (all or nothing). `navigator.storage.persist()` is not called here (a permission prompt on some browsers; owner's call).

## 6. Exit tests and how each runs

| # | Test | Runs as |
|---|---|---|
| 1 | Upgrade over a real v1 database: profiles, progress, cards, settings, stores' schema identical afterwards; Home shows every passed sitting open; `events`/`skills`/`rolled` exist | `pytest tests/test_db_upgrade.py::test_upgrade_keeps_the_garden_and_progress` (loads `tests/fixtures/db-v1-live.json` into a version-1 database, opens the new build) |
| 2 | Backfill: zero-count `migrated` skills for the sounds of passed sittings, taught day set; rebuilding twice is identical; clearing the store and rebuilding brings it back | `test_backfill_makes_zero_count_skills_...` |
| 3 | A passed sitting with no `at`: no throw, taught day null, progress untouched | `test_a_sitting_without_a_time_stamp...` |
| 4 | Two windows: an old window holding version 1 open shows the notice in the new one and loses nothing; a window upgrading to 3 waits while a sitting is on screen | `test_an_old_window_holding_version_1...`, `test_a_newer_window_can_upgrade...` |
| 5 | The version never goes down | `tools/check_db_version.py --require` in CI; `test_the_version_never_goes_down` plants a lower version in a scratch repo |
| 6 | Every graded mark is one event, retries included | `tests/test_weakness_events.py` (L1.02 A, B, X with deliberate misses) and `tools/events_audit.py` inside `drive.py` full walks |
| 7 | The event says what the child did (wrong card, its cell, position, sound pointed at, retry, tile build, made-up words) | `test_a_wrong_pick_is_kept...` |
| 8 | Learner rules | `tests/js/learner.test.js`, `tests/js/evidence.test.js` (`npm test`) |
| 9 | Local day: 02:30 in Karachi on 2 December is 2 December in the event, in `progress.days` and in the sitting | `test_local_day_is_the_learners_day_not_utc` (Playwright `timezone_id`, fixed clock) |
| 10 | Pruning keeps the skills and the bound | `test_pruning_rolls_old_events...` |
| 11 | No new network call; no change to the screens | the request list of the played sittings; the existing `drive.py` assertions |
