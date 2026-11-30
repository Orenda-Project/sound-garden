# Critic round 2: diagnosis, practice and listening (Sound Garden, PLAN-v2)

Critic: reading-specialist critic, did not write the plan. Date: 2026-11-30.
Read: PLAN-v2.md (whole), 04-falou-teardown.md (whole), 02-course-and-sound-out-review.md (whole). I did not open PLAN-v1 or any critic-r1 file.

## What I could fetch (the bars)

**Amira Learning**
- https://www.amiralearning.com/ : fetched. Says Amira "listens for what was read correctly, skipped, or changed"; "analyzes sounds, not meaning". Does NOT explain how it finds an unlearned letter-sound pattern. Tutor "responds in the moment" but does not say how it picks the next activity. Lists 50+ studies, 7 independent studies, a Columbia claim with no effect size. No price, device or internet requirement stated. Sold through school districts, "rather than by families".
- https://amiralearning.com/how-it-works : fetched. Says "Custom models detect reading errors, fluency and dyslexia risk from what was heard". "Phonics & Word Recognition" component finds "gaps in sound-spelling links". A reinforcement-learning "Decide" step picks the next move. Says "90+ scaffolds" and "65+ research studies". Names NO error categories (it mentions "error types" in miscue analysis only). Does not explain the detection rule, the RL reward, or which scaffold fires when.
- https://evidenceforessa.org/?p=665 : not fetched directly (the Evidence for ESSA program URL I tried returned 404). A search result reports "Moderate" rating, 2 studies, 15,602 students, effect size +0.15. Use that page to confirm.
- The +0.64 figure (178 students, grade 1-4) is from the predecessor program, Project LISTEN, per a search result. The teardown presents it as Amira's own. Do not use it as Amira evidence.
- Louisiana WWC-reviewed quasi-experimental study (79,084 students): differences of +1 to +4 percentile ranks. Reported by amiralearning.com/how-it-works (vendor page); WWC page not opened.

**Google Read Along**
- https://readalong.google/ : fetched. Speech help on the word ("pronunciation assistance when they need help"). Does NOT say it adapts to sounds or words the child has not learned; only Classroom gives teachers accuracy and speed insight. Android app "runs offline"; web offline not stated. No login needed for app or web. Voice is sent to Google servers in limited cases for real-time recognition (not stored). Its studies (Sattva report, pilot ASER report) were not checked; only titles seen.
- https://blog.google/technology/ai/bolo-literacy/ : fetched. "Works completely offline on low cost phones" (Google's claim). The 64% improvement figure has no sample size, control group or design on the page. "800,000 children" is total usage, not a study sample. Does not say how a misread word is detected or whether the app identifies unlearned sounds.

**Teach Your Monster to Read**
- https://www.teachyourmonster.org/ (redirect from teachyourmonstertoread.com) : fetched. Free to play on computers. Only research claim: "designed with leading academic experts"; no study named. Needs an account in practice ("Get started", "Player management"), not stated as mandatory. Offline not stated.
- https://www.teachyourmonster.org/?p=917 : fetched. Confirms: "Graphemes that a child is struggling with will be repeated in the mini games more often." No parent or teacher view of learned sounds on the page.

**Not reached:** Evidence for ESSA page (direct), WWC Amira review page, Google Read Along pilot reports, Reddit/Play Store pages, any Amira independent study PDF.

## The short answers

**1. Finding which letter-sound patterns a child has not learned**

- A vs Amira, on method: **A LOSES.** Amira hears the child's own voice and checks sounds directly (screener, phonics component, miscue analysis). A finds gaps only from taps, where a child can guess right about half the time on some sounds and the plan admits tap evidence cannot show whether a child can say a sound. Amira's internals are hidden and unvalidated at phoneme level, so the gap is smaller than it looks, but Amira's design is the stronger one.
- A vs Amira, for this child (free, offline, no login, cheap phone, no school device): **A WINS.** Amira is a school product that needs fast internet and an English-speaking school. It cannot be used by this child at all. This win is about access, not about A being good.
- A vs Read Along, on method: **A WINS.** Google's own page says Read Along does not adapt to unlearned sounds. It helps a child on the word but does not find the gap. A's gap-finding is untested with real children, so "wins" means "the other one does not do it".
- A vs Read Along, for this child: **A WINS.** Read Along is free, offline on Android and needs no login, so it fits the child well. But it cannot do the job asked here (find unlearned sounds). A wins on the job; Read Along wins on speech.

**2. Giving the child the right next practice**

- A vs Amira, on method: **A LOSES.** Amira chooses the next move with a live reinforcement-learning step across 90+ scaffolds. A uses one fixed six-step helper for any "still growing" sound, with one branch (step back). Amira is more adaptive, though its rule is hidden.
- A vs Amira, for this child: **A WINS.** Same reason as in question 1. Amira cannot be used here.
- A vs Teach Your Monster, on method: **A WINS.** TYM does confirm that struggling sounds repeat more often in mini games, which is a real but thin adaptation. A's helper teaches (cue, contrast pair, build, read, story, step back). TYM only repeats.
- A vs Teach Your Monster, for this child: **A WINS.** TYM needs an account and may need the internet. A is free and offline. Caveat: A's helper has never been used by a real child.

**3. "Listen with me" (a person marks words read wrong)**

Is it sound assessment practice? **Partly.** A trained person marking reading errors is a classic method (running record). But the plan's version uses a listener who reads little English, marks a whole word "same" or "not same", and then spreads that one mark to every sound in the word. That is not sound-level assessment. It is a word-level screen.

Errors an untrained listener with little English will make:
- Cannot tell which sound was wrong. A child who says "cot" for "cat" gets every sound of "cat" marked unsure, including the /k/ that was right.
- Hears the teacher audio and compares sounds they may not hear well (the plan admits a listener "may miss a vowel").
- Lenient: a sibling who taps nothing. Harsh: a parent who marks correct Urdu-accented English as wrong.
- Cannot judge self-correction ("cat, no, cut") and may count it as an error.
- No second listener, so no agreement check. No known-text calibration before real use.

What the plan guards: the ear button (listener hears the teacher's word before judging); a separate "heard" evidence type kept apart; guess and slip numbers marked as "assumed"; the replay check (target 7 of 10 sounds agree with tiles, reported not gated); a line that "listeners are lenient or harsh".

What it does not guard: the whole-word spread to every sound (a design flaw, not just a risk); accent-based false "not the same"; inter-listener agreement; calibration on a known text; the claim that this is "the strongest evidence in the record" (no source; the plan's own risk section says the listener can be wrong).

**4. The three most likely wrong calls the learner model makes on a real child**

1. **Position bias on taps.** A child who always taps the top-left or first card gets about half the answers right by luck. The model assumes a uniform guess rate per item (0.25 or 0.5). A patterned child is judged on luck. Guarded? **Partly.** Per-item guess rates are good, but there is no check for repeated picks in one place. The plan does not detect response bias.
2. **Memorised real words counted as sound knowledge.** A child who has memorised "cat" and "sit" passes real-word taps and looks like they know /k/ and /i/. Section 4.3 rule 3 only shows a note to the adult ("may be remembering words"). It does not stop the sound from becoming "knows it". Guarded? **No**, not as a rule. Only as a line of advice.
3. **The whole word marked unsure after one "not the same".** A child who reads "cot" for "cat" has every sound of "cat" marked unsure, including the correct /k/ and /t/. The learner model then pulls the wrong sounds into "still growing" and into the helper. Guarded? **No.** It is the listener design, not a tuning issue.

(Also worth watching: copy-by-shape in the tile build if the target word is visible during step (c). The plan does not say whether the word is hidden.)

**5. Is the six-step helper real teaching?**

Partly. Explicit cue, contrast pair, build, read, short story and step back is a real explicit-teaching sequence, close to the course's own reteach rule. A skilled tutor would still do these things it does not:
- Respond to what the child actually said or did (a tutor says "you said the sound of 'u' there, this one is 'a'"). The helper only offers taps. There is no speech, so no correction of the child's own error.
- Check production: whether the child can say /a/. Recognition only.
- Go back to the oral step (hearing sounds in words, onset and rime). The course has this ladder; the helper starts at the letter.
- Re-model the same sound with a new example right after a miss. Step (f) jumps back a whole sound instead.
- Give specific praise and stop when the child tires. The plan has a 3-minute cap only.

**6. The path from sounds to reading stories: where it breaks**

- **Step (e) falls down for the sounds that need it most.** It needs a story where every word is decodable and the sound appears at least 4 times. Thin sounds (v, y, z, zz, qu, ff) have no story until M9, so the helper cannot finish for exactly those sounds.
- **The 111 stories are short** (about 24 words at L1, 66 at L2). The plan does not say how a child moves from these to real text.
- **The off-ramp is a link list.** After L4 the plan points to outside books that "use all the letter patterns". That is not a path. It is a handoff to text the child cannot yet decode, with no support.
- **Comprehension is literal and tap-only.** 222 questions, picture or word choice of 3. No check of understanding beyond that.
- **Fluency is not measured.** "Read to me" plays the story with words lit, but nothing checks the child read it. The course asks for WCPM and expression; the plan has neither.
- **The checker depends on a table the owner has not confirmed** (taught_pairs.json, 30 minutes of owner time). Until then, every story leak check is unproven.

**7. The single biggest remaining gap against the best bar**

The best bar for finding which sounds a child lacks is Amira's: it hears the child's own reading and checks sounds directly. A has no sound-level evidence from the child's own voice. Its "heard" evidence is a whole-word mark by a listener, and its "tapped" evidence is recognition with guessing. So A cannot tell a child who cannot say /a/ from one who cannot recognise it. Fixing this within the child's constraints (no speech gate, no cloud audio, no account) is the hard part. The plan has no answer yet.

**8. Claims that go beyond the evidence**

- "Amira's page names error categories" (PLAN-v2 section 2). The Amira page names none. It mentions "error types" in miscue analysis and "90+ scaffolds". PLAN-v2 says it "does not define them", which is the right part. The "names error categories" part is wrong.
- "The 0.64 RCT on 178 readers" (teardown). That was Project LISTEN, the predecessor of Amira, per a search result. It is not Amira's current evidence.
- "Missed sounds come back more often (confirmed on its page)" for Teach Your Monster. Confirmed now (?p=917), so this one is fine.
- "Listen with me is the strongest evidence in the record" (PLAN-v2 section 0). No source. It is a person's word-level mark from a listener who may miss vowels. Call it a plausible method, not the strongest evidence.
- "Read Along is offline" (teardown). Only the Android app is stated as running offline; web is not. PLAN-v2 says Android only, which is correct.
- "Read Along: any cloud audio refused" set against Read Along as the model. Read Along itself sends voice to Google servers in limited cases. Say so in the plan; do not call Read Along purely offline.
- "Guess rate 0.05 and slip 0.10" for heard evidence. Marked "assumed". Fine, but the plan's risk note should say these numbers are guesses until the replay.
- "The Falou claim that users cannot drill only the misses" is one review. The plan says so. Fine.

## Verdict lines (questions 1 and 2)

Question 1, finding unlearned patterns:
- A vs Amira, method: **A LOSES**
- A vs Amira, fitness for this child: **A WINS**
- A vs Read Along, method: **A WINS**
- A vs Read Along, fitness for this child: **A WINS**

Question 2, next practice:
- A vs Amira, method: **A LOSES**
- A vs Amira, fitness for this child: **A WINS**
- A vs Teach Your Monster, method: **A WINS**
- A vs Teach Your Monster, fitness for this child: **A WINS**

The fitness wins say that the other product cannot be used by this child or does not do the job. They do not say A is good.
