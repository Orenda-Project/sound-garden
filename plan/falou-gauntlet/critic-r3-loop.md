# Critic round 3: loop and feel

Read: B = `04-falou-teardown.md` (Falou). A = `PLAN-v3.md` (all 679 lines). I did not read PLAN-v1, PLAN-v2, or any critic-r1/r2 file.

Question for each person: after two weeks of the finished product each plan describes, which one keeps this person coming back and learning to read more?

## 1. Four people (A or B)

**(1) Mother in Quetta, 6-year-old who cannot read, cheap Android, weak data, reads little English.**
Answer: **A.**
- B needs a 160 to 289 MB download, shows a paywall before the first lesson, and is built for adults learning to speak English. It does not teach a 6-year-old to read.
- A is free, has no paywall, speaks its labels, and the play page is about 500 to 600 KB gzip.
- Risk: the first-visit size and the lesson 1 audio size are not measured. The plan only times "after first visit".
- Verdict: **A WINS** (only if the first visit loads on her data).

**(2) 9-year-old, behind in reading, easily bored.**
Answer: **B** for keeping him coming back. B teaches speaking, not reading, so it does not meet the second half of the question.
- In A, he picks "Older child (9+)", then starts at lesson 1 (letter sounds, cat and sat). Placement that could skip this is M4, which comes after M3 and is not in the first build.
- B has situations, short videos, word games, a daily loop and a streak. Its free tier has ads and a closable paywall.
- A's own list says it has no video and no game. The loop is tap, hear, praise, for weeks.
- Verdict: **A LOSES.**

**(3) Primary teacher, 45 children, one phone.**
Answer: **A**, but only once M8 ships.
- B has one learner per account and no class mode. A has M8: numbered profiles, a fast switch, a 3-word daily check, and a printed counts page.
- Gaps: the plan does not say how a teacher creates 45 profiles, how she tells "Child 17" from a real child without names on the phone, or how a classroom's noise affects "Listen with me".
- Verdict: **A WINS** (finished product only; before M8 neither helps her).

**(4) 30-year-old adult, cannot read English, embarrassed.**
Answer: **B.**
- A's only adult door is the card "Older child (9+)". An adult who taps it is told he is a child. The "A grown-up" card has no stated route for a learner. It leads to the supervising-adult area, which has a number sum.
- A's River voice, cat and sat, "Reader N" and "Let's start reading" are all child-shaped.
- A's wins for him are real: no red, no paywall, and spoken labels.
- B looks like an adult app and does not say "9+". But B has reading and a red X, and does not teach reading.
- Verdict: **A LOSES** unless the adult card is relabelled and an adult track is specified.

## 2. Biggest remaining gap, A against B, on the loop and feel

A's praise is not tied to speech. "I said it right" is the child's own tap. Nothing checks it, and it never changes what happens next. The warm close fires on the tap or tile result, not on sound. A child can say nothing and get the same close.

Falou checks every turn, and its pass gate makes speaking feel like it counts. A has no check of speech and no variety for a child who has already seen the same turn type for a week.

## 3. First 3 minutes of A, screen by screen (persons 1 and 2)

Person 1 (the plan's own milestone order):
1. **Landing.** Garden picture, big Play button with an icon, small Install button "if the browser offers it". NOT SAID: what the garden shows; whether Play has text; what a tap does before the page loads; load time on weak data.
2. **"Who is reading?"** Three cards with faces: "A child", "Older child (9+)", "A grown-up". NOT SAID: what the faces look like; whether a tap or a press-and-hold speaks each card (the plan says "data-say" but no gesture); where "A grown-up" leads for a learner.
3. **Avatar picker** ("existing"). NOT SAID: how many avatars, what they look like, whether anything speaks, which button continues.
4. **Lesson 1 starts** ("existing"). NOT SAID: first screen, first sound, first clip, number of turns, time taken. The three minutes are not budgeted.
5. **Turn** ("hear a sound, tap it; or read-and-pick. Close as 3.2"). NOT SAID: how many options, which letters or pictures, what is spoken. The close in 3.2 is M2, but this walk is M1b, so at M1b the turn has no close.
6. **"My turn"** (M2 only). The pre-screen is "Sprig would like to hear you". The plan says to confirm the Sprig listening pose exists; it is not confirmed.
7. **End of lesson.** "Existing celebration" plus "a row of word cards read today". NOT SAID: what a word card shows.
8. **Home.** Garden; the next node pulses. NOT SAID: what the node is labelled.

Person 2 (same, but step 2 is "Older child (9+)"):
- Creates a Track B profile "Reader N" with no avatar step. NOT SAID: what the Track B screens look like beyond the text "Let's start reading."
- No mascot in lesson 1. NOT SAID: what replaces Sprig.
- Lesson 1 is the L1.01 level (cat and sat). NOT SAID: the first words. No placement until M4.

## 4. Contradictions (plan against plan)

1. **Summary, "The first tap is a sound. No questions."** The first tap is Play, then a "Who is reading?" question, then an avatar choice. M4 adds placement questions.
2. **Summary, "every turn closes warmly: letters light, word plays, praise line."** Table 3.2 says letter pick right is only "letter turns teal; its sound plays". Build-with-tiles right is "slots turn teal; word plays", with no letters lit and no praise.
3. **Summary (line 47), older child "gets a short tap-and-tile check".** M1b's older-child card builds no check. The check is M4, after M3.
4. **Section 4.1 still gives heard evidence "guess 0.05, slip 0.10".** Section 1's change table (line 169) says those guesses were replaced by "guesses until the S2 replay".
5. **Story count.** Sections 1.1 and 2 and the M1a facts say 111 stories. M6a's index has 110 (L1.02 excluded). The number printed to users will be 111, but the app can play 110.
6. **Gesture.** Press-and-hold speaks an icon label (summary; 3.1 step 1; 3.3). Press-and-hold for 3 seconds opens the grown-up area (3.3). One gesture, two meanings.
7. **Change table line 16** says placement is "so an older child reaches their level on day one". M4 comes after M3 (several sessions). It is not day one.
8. **"Owner decision 3" (M4) and "lead ruling 9" (change table)** are cited but never defined in the plan. A reader without the history cannot check them.
9. **Gate "a real child uses the build on the named phone before it is done".** No phone is named yet (section 1.3 says the owner has not sent one). The gate cannot be met as written.

## 5. What a child or a non-reading parent would not understand

- **"Install"** on the button is English text. The iPhone sheet is pictures, but the Android and Chromebook button has a word only.
- **The grown-up sum** is a two-digit multiplication in digits, never spoken. A non-reading parent who wants to share the QR card or open settings is stopped by it. The plan does not offer a way past.
- **"Track B", "Reader N", "pseudo", "Arpabet", "pL"** are internal words. Track B and Reader N are shown to the child or adult. The plan does not say whether they appear on screen.
- **Listen with me**: first use is spoken, but "Same", "Not the same" and "Something else" (question-mark icon) are text on the screen, and the listener must read them.
- **"Flowers to water", "Sounds to practise", "Practice. Read and check yourself."** Metaphors and text labels for a 6-year-old. Spoken on press-and-hold, but a child does not know to press.

## 6. Person 2: is the plan's list honest and complete?

The plan's list (M4): no videos, no competition or game, stories average 70 words with only 55 adult texts, Level 1 and 2 words are short, flat child-like pictures, a garden landing. These are honest.

Missing from the list:
- **The day limit** (M3c): two new-sound sittings a day, then the gate is closed. A bored 9-year-old hits a closed gate on a good day.
- **No finish line.** He cannot see how far he is through 43 sounds, 108 lessons, 111 stories.
- **Placement is not day one.** Before M4 he starts at cat and sat, which the plan itself says removes "weeks". Nothing removes those weeks before M4.
- **Flowers may read as homework.** A 2-minute helper round, labelled "water", with no reward but a flower standing up.

**One cheap thing that helps most:** a progress line on the existing end-of-lesson screen, read from the progress data the app already keeps (for example "Lesson 5 done. Next: 3 more sounds"), with the next three lessons named. No new art, no new engine, and it gives him a finish line.

## 7. Verdict lines

- Person 1 (mother, 6-year-old): **A WINS**
- Person 2 (9-year-old, bored): **A LOSES**
- Person 3 (teacher, 45 children): **A WINS** (after M8 only)
- Person 4 (adult, embarrassed): **A LOSES**
