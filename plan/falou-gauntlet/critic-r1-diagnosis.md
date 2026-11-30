# Critic round 1: diagnosis, practice and story path (against PLAN-v1)

Date: 2026-11-30. Critic: a reading specialist who did not write the plan. Harsh on purpose.

## What I could fetch and what I could not

Fetched (with the question I asked of each):
- https://amiralearning.com/how-it-works: Amira's miscue, phonics and intervention claims. Result: vague. Error categories are named but not defined. "Best next instructional move" is not explained. 90+ scaffolds are listed with no detail on selection. Mastery is described per skill, not per sound.
- https://evidenceforessa.org/?p=665: Amira's independent rating. Result: "moderate", 2 studies, 15,602 students in total, average effect +0.15. One randomised trial of 178 students in grades 1 to 4 gave +0.64 on WRMT. A large Texas matched study gave +0.26 (K) and +0.06 (grade 1) on DIBELS.
- https://amiralearning.com/rethinking-dyslexia-screening: screener claims. Result: "7 proven domains" but none named. ">0.8 sensitivity and specificity" is a vendor claim with no sample or cut score.
- https://readalong.google/: Read Along. Result: pronunciation help on words is confirmed. Detection of which sounds a child struggles with is NOT on the page. Teacher view shows accuracy, speed and comprehension per student. Offline is confirmed for the Android app only.
- https://blog.google/technology/ai/bolo-literacy: Google reports 64% of children "showed an improvement" in a pilot. No sample size on the page. No mention of targeting sounds.
- https://www.teachyourmonster.org/?p=917: Teach Your Monster. Result: graphemes a child struggles with "will be repeated in the mini games more often" (confirmed). No adult strongest/weakest view on this page. The teardown's claim of a Stats tab was NOT confirmed by me.

Read from the repo: PLAN-v1.md, 04-falou-teardown.md, 02-course-and-sound-out-review.md.

Not fetched or not reached: Amira's research/efficacy page; Read Along help or FAQ pages (the offline line came from the main page's quoted FAQ); any Falou primary source beyond the teardown; the Evidence for ESSA page for a second product check.

## Answers

**1. Finding which letter-sound patterns a child has not learned: A as planned, or Amira? A, or Read Along?**
- Amira listens to the child read aloud and reports miscues and sound-level patterns. The plan has no spoken channel at all; M-E "my turn" is never marked, so the plan cannot see what the child actually produced.
- Read Along does not claim per-sound detection on its own page, so A is at least more explicit than Read Along on this one point, but A has not been shown to work either.
- Verdict line: **A LOSES** (against Amira). Against Read Along, A has an explicit per-sound model but no evidence it works.

**2. Giving that child the right next practice: A, or Amira? A, or Teach Your Monster's "repeat the missed sounds"?**
- Amira offers a large library of scaffolds (90+ claimed), but its selection logic is not public. A has about 31 skill hints and about 25 confusion-pair hints for L1 (plan table), all unbuilt.
- Teach Your Monster really does repeat struggling graphemes more often in games, and it ships. A's drill plus story plus hint is more specific on paper (it drills only the weak sound and gives a reason), but nothing is built or tested with a child.
- Verdict line: **A LOSES** (against Amira, on breadth and evidence). Against Teach Your Monster, A is better specified on paper but not yet better in use, so the honest call is still a loss on what exists today.

**3. Would the learner model make wrong calls on a real child? The three most likely.**
a. **Calling a sound weak from two wrong taps.** The plan says weak = BKT pL under 0.6 with 5 or more tries, OR a confusion pair picked 2 or more times in 7 days. The OR clause skips the 5-try floor. A child who taps wrong twice on a bad day is flagged. **Not guarded.**
b. **Guessing on four-option taps.** The 2x2 grid is {target, first-sound change, vowel change, both}. A child who hears only the vowel right is left with two options (target and first-sound change), so a one-cue guess is 50%, not the 25% the plan's BKT prior uses. Lucky taps will push pL up too fast. **Not guarded.**
c. **Blaming the wrong sound in a word with several patterns.** The plan gives full credit or blame to the focus skill and the changed-position skill, and a small update to the rest. Digraphs and vowel teams ("ship", "thin", "rain") depend on how lexicon align pairs are split, and no test checks that. **Partly guarded** (heuristic, untested).
- Same-sitting mastery: the plan only calls a sound "learned" after the next-day pass (M-B). That guards it on paper, but M-B is not built, and the S2 simulation (top-3 match 80%) uses simulated children drawn from the same model. That is circular, not a test.

**4. Is the helper real teaching or more of the same question?**
- Mostly more of the same question. The drill is more tapping. The story is the one real teaching act: reading connected text. The hint is one line of text.
- A skilled tutor does what the helper cannot: listens to the child's own sound and corrects it on the spot; models mouth position for a hard sound; blends with the child and fades help; picks the next step from what the child just did; stops when the child is tired; brings back a sound the child already has to rebuild confidence.
- The plan has no listening during the helper and no modelling of how to make the sound. Verdict: partly real (the story), partly the same question (the drill).

**5. Is the story library plan enough to get a child from sounds to actually reading stories? Where does the path break?**
- It breaks in four places.
  1. It stops at Level 2. The plan builds stories for L1 (124) and L2 (80) only. Levels 3 and 4 (long vowels, the full code) have no new stories, so a child who finishes L2 has nothing new to read.
  2. Stories are one short paragraph (20 to 40 words in L1). The course's existing 111 stories average about 70 words. Nothing close to a book is planned.
  3. There is no off-ramp to real text. The course's own rule is to move to real text once a child decodes about 90% of a passage. The plan never does this.
  4. Comprehension is absent from the plan. The course has 2 literal and 1 "think" question per story; the app does not grade them. The plan adds no questions.
- Also: the story is picked by a 25% threshold of weak-sound words, which is "to tune in playtest", so the choice rule is itself untested.

**6. The single biggest remaining gap against the best bar.**
- The plan's learner model sees only taps, and its guess rate is wrong for its own design (see 3b). It has no evidence from what the child actually says or reads aloud. Amira's bar is oral miscue analysis; the plan refuses speech as a gate and defers the witness. So the diagnosis cannot see the child's real errors. Add to that: zero real children have used the app.

**7. Any claim in the plan that goes beyond the evidence.**
- "Amira ... error classes tied to small targeted fixes" (section 2). Amira's page does not define its error classes or fixes. The bar is vaguer than the plan says.
- "Amira ... its live speech scoring of each miscue (we cannot match it on cheap phones)". The page says it captures error types; it does not say "live scoring of each miscue". The teardown infers this too.
- "Falou users complain they cannot drill only the misses." This rests on one JustUseApp review quoted in the teardown. The plan states it as a pattern.
- "Better for trust (no false 'wrong')" and "Better" ticks in the section 2 table. These are asserted, not shown.
- "Teach Your Monster ... strongest/weakest view for the adult." Not confirmed on the page I fetched.
- "S2: top-3 agreement at least 80%". Simulated children from the same model cannot validate the model.
- "Guess 0.25 for 4-option taps" (M-B). Wrong for the 2x2 design (see 3b).
- "No open model reliably judges young South Asian child speech (PEDBench)". I did not check this source.
- The Read Along row: the plan says "kind voice, offline". Offline is confirmed for Android only, and the plan does not claim otherwise.

## Summary for the owner
- Diagnosis from taps alone is the weakest part. Fix the OR rule and the guess rate first; both are cheap and both can cause a wrong call on day one.
- The helper is half real. Add a listening step before calling it teaching.
- The story plan stops at L2 and has no off-ramp to real text. Add L3 and L4 story work and a path to real text, or say plainly that the app ends at L2 for reading.
- Trim the bar text: Amira's error classes and "live scoring" are not on the pages the plan cites.
