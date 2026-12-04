# CRITIC-1: independent check of spike-checker round 1 (2026-12-03)

I built nothing. I read the builder's files and re-ran everything from the raw files on spark. CPU only, no GPU used, nothing of the builder's touched. My scripts and outputs are in `~/kamal/sound-garden-listen/critic/` on spark (`leak.py`, `nums.py`, `nums2.py`, `nums3.py`, `onx.py`, `onx_full.py`).

## Verdict in one line
**ROUND 1 DOES NOT STAND as written.** The leakage story is clean and the table numbers are real, but the numbers belong to a different model path than the one that was exported. The file the website would load is worse than the report says.

**Single biggest problem:** the exported ONNX file does not give the same answers as the model that was scored. The report scored the student on clips zero-padded together in batches. The website would feed one tight clip. On 200 test clips the two paths pick a different top sound 17% of the time, and 69% of clips move by more than 0.05 in probability. On all test children the shipped path gives **57.2% top-1** (not 60.9%), which is below the old 58% bar. "ONNX matches torch within 1.1e-5" was true only for the 5 validation clips with dropout fixed, and those were not clips that expose this.

## 1. Leakage: clean
Done independently from the files on spark, not from LEAKAGE.md.
- I read the dataset's own `train` and `test` parquet files. No speaker is in both. Official test = 64 children (age 15 or less) and 61 adults.
- `pack_real` test rows = exactly those 64 children. Train rows: 105 speakers, val rows: 20 speakers, all official-train. Overlap of train or val with any test speaker (child or adult) = 0. No adult test audio is cut.
- The speaker lists the scripts use (`speaker_lists.json`) agree with the pack files.
- I hashed the audio of all 19,879 test cuts and compared with every other pack used in training: real train and val, Kokoro train and val, Set A, voice-converted. Exact audio matches = 0 in all.
- Voice-conversion target voices: 8 children (0006, 0054, 0104, 1092, 1197, 5424, 8585, 9034), all official-train, none in val or test, plus the Taleemabad voice. Kokoro and Set A voices are TTS, no real child ids.
- Distillation used no extra unlabelled audio. It was online: the teacher scored the same augmented training clips (real train, Kokoro train, Set A train). Nothing from test.
- `prove_no_leak.py` re-run: PASS (105 train, 20 val, 19,879 test items).
- Small notes, not leaks: 52 sentence texts appear in both train and test (normal for this dataset, different speakers). The student also trained on Kokoro and Set A (ElevenLabs), the teacher T1 on real phones only, so "student distilled from T1" is not purely real-child data.
- Model choice used the test children: the "best student" and the 28-sound list were picked after looking at test. Thresholds themselves came from val only.

## 2. Headline numbers: they match
My own script, from `out/*.npz` and the labels, thresholds from val speakers (10th percentile of correct val clips per sound):

| | top-1 | accept correct | any wrong accepted | close partner accepted | expert-wrong accepted |
|---|---|---|---|---|---|
| T1 teacher | 68.6% | 90.9% | 4.7% | 23.4% | 23.3% (84/360) |
| cnn_dist_T1 (eval path) | 60.9% | 91.3% | 8.3% | 34.2% | 30.6% |

Exact match to ROUND-1.md. 95% intervals from resampling the 64 speakers (2,000 draws), student: top-1 59.5 to 62.5; any wrong 8.0 to 8.5; close partner 33.6 to 34.7; expert-wrong 23.9 to 37.0. Teacher top-1 67.2 to 70.0. These are narrow because the trials are pooled over thousands of clips; they cover speaker luck only, not the model path problem, the choice of sounds, or the move to a new kind of child and recording.
Other notes:
- "Top-1 over 43 sounds" is really over 38. Five sounds have zero test items (aa-r, eh-r, ks, kw, ng-k) and oy has 5. Top-1 averaged per sound (not per clip) is 57.5% for the student.
- "Any wrong accepted" pools 751,842 trials, most of them easy (asking for `sh` on a `b` clip). It looks good and means little. The close-partner number is the honest one, and nothing meets the target there (best 23.4%).
- Close-partner pairs (`NEAR` list) were fixed by the builder before the run; that is fine, but note they are the builder's guess at confusable pairs, not measured confusions.

## 3. What "wrong" means
Three different meanings are mixed in the report:
- (a) **Wrong sound**: a correct clip (expert score 1.8 or more) of another sound, asked as this sound. This is what "4.7% / 8.3% / 10%" measure. It is a test of telling sounds apart, not of catching a child's mistake.
- (b) **Expert-marked wrong**: mean of 5 experts under 0.5 on a 0 to 2 scale. Only 360 of 19,879 test cuts (1.8%), and 6 of the 28 confirm sounds have 3 or fewer (o, f, j, b, g, y). This is the number that says "accepted about 31%".
- (c) **In between** (0.5 to 1.79): 1,618 test cuts, thrown out of every table. This is where real accented or half-right child sounds live.

Reconciling 31% and "at most 10%": they are different operating points and different wrong sets. At the 90%-accept setting, the student accepts 30.6% of (b). At the shipped "confirm" thresholds (only 61.7% of correct sounds accepted across the 28) it accepts **7.6% of (b)** (21 of 275). But also accepts **21.5% of (c)** (240 of 1,115) on the report's path. A child's mispronunciation looks like (c) far more often than (b) or (a): a distortion between two sounds, not a clean other sound. So "10% wrong" is not what a mispronouncing child will see.

**Every one of the 28 has fewer than 30 expert-wrong examples in test** (the most is `i` with 27; `b`, `g`, `y` have 2; `o` 3, `f` 3, `j` 3, `ng` 4). So no sound's mispronunciation rate can be trusted at all. The "10%" only means something as (a), a different-sound test.

## 4. Thresholds
- Tuned on val speakers only (20 speakers, 10 of them adults). I confirm that by reading `handover.py` and `eval_bar.py`. Test was not used to set a threshold.
- BUT the 28-sound "reliable" list was picked by reading test results (rule needs test close-partner 10% or less). I tested how much that matters: choose sounds on a random half of the test speakers, check the other half, 300 times. About 94% of picked sounds still hold, so selection bias is mild. Still, the line is razor thin: `iy` is in at 10.0% (145/1451), `uw` out at 10.4%, `v` out at 10.03%. With speaker-resampling the upper 95% bound exceeds 10% for 7 of the 28 sounds on the report's own path: u 10.2, iy 12.8, ay 11.9, er 10.5, l 10.5, r 11.7, t 11.3.
- Val is small per sound: `j` has 26 correct val clips, `aw` 42, `u` 52, `sh` 50, `o` 55 (thresholds for these are shaky).
- Accept-correct on test across the 28 runs 40% (`i`) to 97% (`h`); 6 sounds accept under 50% (i 40, u 42, d 44, iy 46, n 46, ao 48). Pooled over the 28: 61.7%.
- `INTEGRATION.md` per-sound table (thresholds.json) matches my recomputation to within 0.0013 on every sound. Consistent, on the report's path only.

## 5. The exported student
- ONNX file on spark = file in the repo (same md5). Size 495,286 bytes: correct. Speed: 0.45 ms median per clip, 1 thread, onnxruntime on spark CPU (95th percentile 0.9 ms): correct.
- **JS front end is fine.** Node 20, 200 test clips, all frames (not just the first): same frame count every time, largest difference to torch 9.5e-6, ONNX probabilities from the JS mel vs the torch mel differ by at most 4.8e-7, same top sound 200 of 200. Speed in node here 6 to 8 ms per 300 ms clip (report says 15 ms; fine). Not tested in a real browser.
- **ONNX vs the scored predictions: they do NOT match.** On 200 random correct test clips: top sound agrees 83%, largest probability difference 0.60, median clip max difference over 0.05 in 69% of clips; 55 of 5,600 yes/no confirm decisions flip.
- Likely cause (not proven): the model was trained and scored on zero-padded batches with masked pooling, but the export mean-pools over all frames of a tight clip and the convolutions see clip edges differently. The fix is to export with the same padding and length mask, or retrain on tight clips.
- Full val+test run on the shipped path (tight clip, torch front end, ONNX):
  - thresholds retuned on val: top-1 57.2%, any wrong 9.9%, close partner 36.4%, expert-wrong accepted 32.5%
  - the shipped thresholds.json: across the 28, accept-correct falls from 61.7% to **56.7%**; `i` accepts only 11% of correct clips and `u` only 19% (they would almost never fire); and **4 sounds break the 10% close-partner limit: iy 20.3%, ay 12.0%, er 11.2%, l 12.0%**.

## 6. How far these numbers travel
Test = Mandarin-speaking children (ages mostly 6 to 15) reading scripted English sentences, sounds cut from words by a forced aligner (cuts of 60 to 250 ms taken from the middle of running speech, with neighbours' sounds bleeding in, and the label is the *dictionary* sound, not what the child said). The site plays a lone sound and asks the child to say one. Differences that matter:
- Context: a sound cut from "bear" carries clues from the sounds around it. A held sound has none. Models trained on cuts may lean on those clues; nobody has tested it.
- Length: held sounds run 0.5 to 2 s; training cuts are under 250 ms. Untested.
- Child, language, phone: Mandarin L1 vs our learners (Urdu or regional L1, not tested at all); a studio-ish headset vs a cheap Android phone mic in a noisy room.
- The builder's own small test on the Taleemabad letter files already shows the drop: teacher top-1 50% (vs 68.6%), student 48% (vs 60.9%), student close-partner accepted 38% and any wrong 13% (42 clips, noisy, but all in the bad direction).
- I will say it plainly: the numbers are an upper bound for "a child says one isolated sound on a cheap phone". I would expect worse, by an amount I cannot measure from this data. Treat the 28-sound list as "worth testing", not as a measured accuracy.

**What recording set would answer it:** about 40 Pakistani children (ages 6 to 12, mixed home languages) on 3 or 4 cheap Android phones in real rooms, each saying each of about 37 sounds as the site would ask (held, 3 tries), with the site's own sound played first. Plus deliberate wrong tries of each confusable pair. Two or three listeners label each clip blind (right / wrong / unsure), with at least 50 wrong clips per sound and at least 30 children not used for any tuning. Test the shipped ONNX path on these clips, not the Python path.

## 7. Per-sound verdict (28 "confirmable")
Test used: shipped path near-partner rate, speaker-resampling upper bound, the report's-path rate, how often it fires on correct sounds. "Usable" means a quiet "nice, that was it" behind the switch, never a "wrong". Reminder: every sound has under 30 expert-wrong examples, so "usable" is about telling sounds apart only.

Usable behind the switch (20): **o, ey, ow, aw, ao, m, n, ng, sh, f, dh, h, b, p, d, k, g, j, w, y**.
- Weak but fine: `o` only 176 test clips and 3 wrong ones; `j` threshold from 26 val clips; `ao`, `n`, `d`, `ng` fire on only 40 to 48% of correct sounds (quiet, not harmful).
- `h` and `sh` look best (96%, 92% fire; near 7% and 4%).

Not trustworthy yet (8):
- `iy`: 20% close partner accepted on the shipped path (10.0% on the report's path, already at the line).
- `ay`: 12.0% shipped; only 401 close-partner trials; any-wrong 7.3%.
- `er`: 11.2% shipped; only 160 close-partner trials (upper bound 17.8%).
- `l`: 12.0% close partner, 5.8% any wrong, on the shipped path.
- `r`: report's-path upper bound 11.7%; borderline, not proven.
- `t`: upper bound 11.3 to 11.4% on both paths; borderline.
- `i`: on the shipped path it fires on 11% of correct sounds, so it is silent in practice.
- `u`: fires on 19% shipped; thin.

The other 15 sounds the report did not confirm (a e uh z uw s v ch th and oy aa-r eh-r ks kw ng-k) stay unchecked: I agree.

## What must change before round 2 counts
1. Fix the export so shipped output equals scored output; re-score the ONNX path itself. Report only that.
2. Say "different-sound test" for the 10% claim, not "wrong sounds"; report the 0.5 to 1.79 band and the expert-wrong counts per sound next to it.
3. Choose the confirm list on val speakers (or a second held-out set) and report test once.
4. Collect the isolated-sound recording set above before any claim about children on the site.
