# Round 2: window student, scored on the real shipped path (2026-12-03/04)

Nothing here was heard by a child. Every number is an automatic score against speechocean762 expert marks (64 held-out Mandarin-speaking test children reading sentences, sounds cut by a forced aligner). Read `CRITIC-1.md` first: its four demands are answered below.

## What changed since round 1
- **The padding problem is fixed by construction.** Round-2 students (`gauntlet/student2.py`) put every clip, tight and unpadded, into one fixed 1.0 s window (centred, zeros around it, 101 mel frames) with a validity mask for pooling. Training, scoring and the browser all do exactly this. Round 1 trained on batches padded to the longest clip and exported a different graph.
- **Student picked on validation only** (best validation accuracy: `w_dist_T1` 0.570, `w_wide_direct` 0.563, `w_direct` 0.554). `w_dist_T1` = 122,587 parameters, distilled online from teacher T1. ONNX 494,839 bytes. Test was not used to choose it.
- **Shipped path = scored path, proven.** `gauntlet/repro_200.py`: 200 random test clips through the JS front end (node 20) then onnxruntime, batch 1, versus the evaluation scores: max probability difference 3.3e-4, top-1 agreement 200 of 200. PASS (limit 1e-3). Round 1 failed this check (17% different top sound).
- **Everything below was then re-scored on that shipped path for all 26,753 val + test clips** (`gauntlet/score_shipped.py`: one tight clip, JS featurizer, ONNX, batch 1). Eval-path and shipped-path top-1 are identical to the decimal (60.4%).
- Thresholds: per sound, from validation speakers only (20 official-train children/adults never trained on). Test is read once, nothing re-picked after seeing it.

## Pre-registered rules (fixed in `evalcore.py` before the shipped run)
- P90 point: threshold accepts about 90% of correct validation clips (bar table).
- **Confirmable list** (chosen on validation only): sound is in iff, on validation, at least 30 correct clips, at least 100 close-partner trials, close-partner accept at most 10% and any-other-sound accept at most 10%, with threshold = 30th percentile of correct validation scores.
- Test-time safety gate on that list, written before looking at the shipped table: (C2) speaker-bootstrap 95% upper bound of close-partner accept at most 10%; (C3) at least 50% of correct clips accepted, so it fires.
- Two meanings of "wrong", always side by side: (a) a correct clip of a DIFFERENT sound asked as this sound (a discrimination test, not a mispronunciation test); (b) experts' own marked phones asked as their own sound: strict (mean score under 0.5) and in-between (0.5 to 1.79). Intervals: 1,000 resamples of the 64 test children, thresholds held fixed.

## Bar table, shipped path, P90 point
| metric | value [95% speaker bootstrap] |
|---|---|
| top-1 over the 38 sounds with test data | 60.4% [59.0-61.8] (10,723/17,747) |
| correct sounds accepted | 91.3% [90.5-92.0] |
| (a) any other sound accepted | 9.8% [9.4-10.1] |
| (a) close partner accepted | **38.6% [37.8-39.4]** |
| (b) expert-wrong (under 0.5) accepted | **30.2% [25.0-36.4]** (107/354) |
| (b) in-between (0.5-1.79) accepted | **65.0% [61.9-68.1]** |

Round 1 shipped path was 57.2% top-1. The student now reaches the old 58% bar on the real path, but at a "accept 90%" setting it cannot tell a mispronounced sound from a right one (30% of marked-wrong and 65% of in-between sounds pass). That is unchanged and is why it must never say "wrong".

## Confirmable list (chosen on validation, then tested)
List of 10: **ey, ay, aw, sh, v, h, b, p, w, y**. All ten pass C2 and C3 on test.

Whole list on test (thresholds at 30th percentile): correct accepted **71.5% [68.3-74.5]**; any other sound accepted 1.2% [1.1-1.3]; close partner accepted 4.2% [3.8-4.7]; (b) expert-wrong accepted 1.6% [0.0-5.7] (1/63); **(b) in-between accepted 26.8% [21.0-32.4]** (63/235).

| sound | threshold | correct clips it hears (test) | close partner accepted (95% upper) | any other | expert-wrong (under 0.5) | in-between band | tier |
|---|---|---|---|---|---|---|---|
| h | 0.721 | 73.4% (350/477) | 0.2% (0.5) | 0.1% | 0/6 | 5/8 | strong |
| w | 0.625 | 65.4% (441/674) | 0.8% (1.3) | 0.1% | 0/9 | 1/9 | strong |
| ay | 0.206 | 73.9% (422/571) | 1.7% (3.2) | 1.5% | 1/12 | 7/34 | strong |
| b | 0.326 | 66.0% (237/359) | 1.9% (2.8) | 0.3% | 0/2 | 5/16 | strong |
| sh | 0.552 | 85.6% (131/153) | 1.9% (3.3) | 0.2% | 0/6 | 3/12 | strong |
| y | 0.260 | 74.1% (203/274) | 2.6% (3.4) | 0.6% | 0/2 | 1/7 | strong |
| p | 0.136 | 71.1% (167/235) | 5.8% (7.1) | 1.3% | 0/6 | 10/17 | ok |
| v | 0.092 | 70.3% (213/303) | 6.7% (8.0) | 3.3% | 0/1 | 18/49 | ok |
| aw | 0.083 | 88.4% (122/138) | 7.1% (8.5) | 2.6% | 0/5 | 4/14 | ok, thin (138 clips) |
| ey | 0.320 | 68.2% (176/258) | 7.4% (9.1) | 1.6% | 0/14 | 9/69 | borderline (upper bound 9.1; validation 9.6) |

"Strong" = close-partner upper bound at most 5%. Cross-check, not used for selection: all 10 also appear in the validation-picked list of `w_wide_direct` (12 sounds) and of teacher T4 (19 sounds), so the list is not a quirk of one model. Full 43-sound table with reasons: `export2/thresholds.json`, raw tables on spark `out/R2_shipped.md`.

Not on the list, with the honest reason: `f, dh, ow, g, k, m, ao, l, r, n, ng, d, t, z, s, a, e, i, o, u, uh, iy, uw, er, th` fail the validation rule (close partner or any-wrong over 10% on validation, or too few close-partner trials); `oy, aa-r, eh-r, ch, j, ks, kw, ng-k` have fewer than 30 correct validation clips and no usable test. So `j` and `ch`, which round 1 listed, drop out: they have no test clips and the validation rule cannot qualify them. 25 sounds stay unchecked. CRITIC-1's 20 "usable" sounds that are not on this list (o, ow, ao, m, n, ng, f, dh, d, k, g, j) are out because the validation rule is stricter than round 1's test-picked rule and `j` has no test clips; none of them was shown to be bad, they are just not qualified. `ng`, `d`, `n`, `m`, `ao` sit at 13 to 22% close-partner on test.

## Honest verdict
**Round 2 stands for a narrow claim and does not stand for a general checker.**
1. The CRITIC-1 defect is fixed and proven: shipped output equals scored output (3.3e-4), and the shipped-path re-score reproduces 60.4% top-1.
2. For **10 sounds** it can say "I heard that sound" and almost never when a different sound was said (close-partner accept 0.2% to 7.4%, upper bounds all at most 9.1%), firing on about 7 of 10 correct tries.
3. It **cannot say "right" or "wrong"**. On those same 10 sounds it still accepts 27% of in-between (accented) clips, and for each sound there are fewer than 30 expert-wrong examples (a few have 0 to 14), so no per-sound mispronunciation rate can be claimed. The "(b) strict 1.6%" is 1 of 63 pooled clips; its interval reaches 5.7% and it says nothing about distorted sounds.
4. Condition not tested at all: a child holding one isolated sound for 0.5 to 2 s on a cheap Android phone in a noisy room, Pakistani learners with Urdu or regional first languages. Train/test clips are 60 to 250 ms cuts from running speech. The 1 s window crops or centres but never saw a held sound. Treat the numbers as an upper bound.
5. Sound choice used validation, but thresholds on val are small for `aw` and `sh` (about 40 to 50 correct val clips each).

What would change the verdict: the recording set in CRITIC-1 section 6 (about 40 Pakistani children, 3 to 4 cheap phones, each sound held 3 times, blind labels, 50+ wrong clips per sound, 30+ children never used for tuning), scored through the shipped ONNX path. Until then the feature stays behind a default-off switch and shows only a quiet positive.

## Files
Spark `~/kamal/sound-garden-listen/gauntlet/`: `out/R2_shipped.md/.json` (shipped path), `out/R2_eval.md/.json` (eval path: w_dist_T1, w_wide_direct, T4), `out/R2_pre.md`, `out/shipped_w_dist_T1.npz`, `out/export2_w_dist_T1/`, `scripts/score_shipped.py`, `scripts/repro_200.py`.
Repo here: `gauntlet/score_shipped.py` (new), `export2/` (ONNX 494,839 B, `mel_config.json`, JS front end, `thresholds.json`, `INTEGRATION.md`). No audio and no model checkpoints are copied; nothing committed or pushed.
