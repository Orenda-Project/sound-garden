# Critic round 4: Sound Garden plan v4 (A) against Falou (B), on lesson loop and feel

Date: 2026-11-30
Read only: `04-falou-teardown.md` (B) and `PLAN-v4.md` (A, all 620 lines).
Question for each person: after two weeks with the finished product each one describes, which leaves this person further along in learning to read AND still using it?

---

## 1. Four people, one answer each

### Person 1: mother in Quetta, 6-year-old who cannot read, cheap Android, weak data, reads little English

**Answer: A.**
- B needs an Android download the teardown puts at 160 MB, and it teaches spoken English for adults, not letter sounds. On weak data and a cheap phone it likely never gets past install.
- A is free, its page is about 560 to 600 KB, it works offline after one visit, and it teaches one sound at a time with spoken labels.
- Her weak point: the Install label, the in-app bar and the grown-up area are English text. The plan never says which language the screens use before M5. This is a real hole, but it does not change the answer, because B is worse for her.

### Person 2: 9-year-old, behind in reading, easily bored

**Answer: A (narrow).**
- B gives him almost no reading. The teardown says Falou has "little grammar or writing" and lessons are scripted spoken situations.
- A teaches the letter sounds he is missing. But the plan says in its own words that it "will not hold a bored 9-year-old", and placement that would skip the boring part (M4) is not built. He starts at lesson 1.
- A wins only if he is still using it past week one. B has videos and streaks that would probably keep him in. If he quits A in week one, A still beat B on reading, but the question asks for both, so it is close.

### Person 3: primary teacher, 45 children, one phone

**Answer: A.**
- B is built for one learner per phone, with an account and a paywall. Forty-five children would get a few minutes each at most.
- A can serve a class only on paper. M8 (one-phone classroom) is direction depth, and "whole-class mode" has no screen spec at all.
- The plan asks for a 3-word daily check per child, which is 135 judgments a day on one phone. The plan does not time this. A wins by default, not by design. This is the weakest of the four wins.

### Person 4: 30-year-old adult who cannot read English, embarrassed

**Answer: A.**
- B shows a red X when speech fails. The teardown says its recogniser rejects correct speech, so he gets publicly marked wrong by a machine. B also asks him to read word meanings in English.
- A has no red and no shake. Wrong picks go grey. Speech is judged by himself ("I said it right"). The grown-up door gives a calm screen and a plain look.
- A's gap: the content is child-level (the same L1 words), and My turn asks him to speak into a microphone. The plan has no rule for an adult who says "Not now" and then wants to go on. A still wins on the reading goal.

---

## 2. The single biggest gap in A against B on lesson loop and feel

**A's loop does not vary and gives no reason to return.** Every turn is one of about five tap-or-build patterns, closed by a light and a praise line. There is no video, no game, no situation change, and no spoken full sentence with a score. B's loop changes setting every lesson, has spoken sentences that are scored, has videos and has a streak. By the second week, A looks the same as the first. The plan admits this for the 9-year-old, but it also decides the "still using" half of the question for all four people.

Second gap, the speaking step: in A, the child's voice is recorded and only the child judges it ("I said it right" is a self-tap). Nothing gives the child feedback on what they said. B scores every line.

---

## 3. Contradictions in the plan

1. **My turn "in every lesson" vs "after the blend step and after one story line".** The summary and the M2 milestone say every lesson. The M2 detail says My turn only appears after a blend step or a story line. Lessons with neither never get My turn.
2. **"Speak from minute one: same as Falou, from M2".** My turn is not in minute one (see 1). Before M2 nothing is recorded. The parity claim in the mechanic table is not true.
3. **Day cap of 2 new sounds.** The summary, open question 4 and the "Where we lose" table say Track A meets at most 2 new sounds a day, citing Sound Out decision 14 ("capped at 2"). M3c allows any sitting with 3 or 4 new sounds to start the day under "both tracks", so Track A can meet 4 new sounds in one day. The cap is not 2.
4. **`.record(` call sites: "15 in 11 files".** The list in 1.1 names 10 files (session, attack, spell, check, l1mastery, l1review, warm, levelcheck, l1oral, blend). The count of calls (15) is right; the file count is 10.
5. **Grown-up door: hold or tap?** The summary says "holding the grown-up icon for 3 seconds" and "at half a second, then opens". Section 3.3 says "tap the grown-up icon" and "at 3 seconds the grown-up area opens". The summary's "opens at half a second" contradicts its own "3 seconds".
6. **Spoken line.** Summary: "For grown-ups, keep holding". Section 3.3: "For grown-ups. Keep holding." (small, but the check_words scan needs one exact string).
7. **Which screen is "A grown-up" on?** The summary says "on the first screen". Section 3.1 has Landing as screen 1 and Who is reading? as screen 2.
8. **First tap.** The summary says "One picture question first ... Then a sound." Section 3.1 has the Landing Play button first. Section 14 item 6 says "the first tap is a sound" was dropped. The summary still says it.
9. **"No typing".** The summary says "no typing". M8 lets a teacher type a nickname per child.
10. **Start check: when and who?** The "What changed" table says "the same 20-word check at the start ... shown only to the adult". M4 says it is "offered to every learner after their third lesson". M9 says the adult is offered it 28 days after the start check. So: is it at the start or after lesson 3, and does the child or the adult take it?
11. **4-week check placed under M4/M5.** Section 0 says "a before-and-after 20-word check after 4 weeks (M4/M5)". The milestone that owns it is M9. M5 only shows the start check.
12. **"I can read some" on "all three cards".** Section 3.1 lists three cards and no fourth option. M4 says the option is on "all three cards", which is unclear: a button on each card, or a fourth card?
13. **Flowers on the day-limit screen.** Section 3.3 gives the day-limit screen (M3c) a "Flowers" button. Flowers arrive in M6b.
14. **"Last lesson of Level 4".** The M2 exit says the progress line shows "Last lesson of Level 4" at L4.16. But M1b says L5 to L7 exist and are labelled. A progress line that names the next three lessons cannot end at L4.16.
15. **Install placement.** The summary puts Install under "What the grown-up will see". Section 3.1 and M1b put it on the landing screen for everyone.
16. **Track B has no mascot, but My turn uses Sprig.** The summary and M1b say Track B has no mascot. The My turn pre-screen says "Sprig would like to hear you" and shows the Sprig pose if one exists. Track B learners would see Sprig.
17. **"About 2 minutes" for the helper.** The summary states "about 2 minutes of teaching". M6b steps (a) to (d) include a 4-round contrast pair and two built words. The M6b figure is labelled as an estimate; the summary is not.

---

## 4. First 3 minutes of A, screen by screen, for persons 2 and 4

Marked **[NOT SPECIFIED]** where the plan does not say what is on screen.

### Person 2 (Older child, Track B)

| # | Screen | What the plan says | Not specified |
|---|---|---|---|
| 1 | Landing | Garden picture; Play button (icon + word); Install only if offered; labels speak on a short hold | What the garden picture shows. Exact word on Play. Whether anything speaks without a tap. **[NOT SPECIFIED]** that a short hold is how labels speak, and how he would learn that. |
| 2 | Who is reading? | Three picture cards with labels; "Older child (9+)" has a child-neutral face | Picture for each card. Whether the question is shown or spoken. Whether a tap or a hold picks a card. How to go back after a wrong pick. Who taps. **[NOT SPECIFIED]** what "(9+)" means for an 8- or 10-year-old. |
| 3 | Calm screen | "Let's start reading."; profile "Reader N", no avatar | Layout. Continue button. Whether "Reader N" is shown. Whether the "Works with no internet. No account. Nothing leaves this phone." line appears (it does on the grown-up calm screen; not stated here). |
| 4 | Lesson 1, Track B | "Mini-lesson for Track B" | **[NOT SPECIFIED]** what the mini-lesson is. Whether it starts at L1.01 or L1.02. Which turn type comes first. Whether a sound plays on its own. Spoken prompts. |
| 5 | First turn | Closed per 3.2 (right: letters light; wrong: card greys) | Shape of the grey card. Whether "Let's look again, sound by sound" is spoken. Light timing in ms. |
| 6 | Blend or My turn | My turn only after a blend step or a story line | Whether Track B lesson 1 has either. If not, **there is no speaking step in the first 3 minutes** and the "speak from minute one" claim is empty. |
| 7 | End of lesson | Existing celebration; word cards; progress line | Celebration design. Progress line examples start at "Lesson 3". **[NOT SPECIFIED]** what it says after the first lesson. |
| 8 | Home | Track B shows a "list" | **[NOT SPECIFIED]** the list layout, locked lessons, or how a plain-look node looks. Only "next lesson node pulses, labelled with its letters" is given. |

Also not specified for both persons: the browser's own microphone prompt and install prompt are in English. The plan does not mention them.

### Person 4 (A grown-up)

| # | Screen | What the plan says | Not specified |
|---|---|---|---|
| 1 | Landing | Same as person 2 | Same gaps. An adult who cannot read will not know to hold. |
| 2 | Who is reading? | Card "A grown-up who wants to read" speaks (M1b) | Card picture. Visible text on the card. Summary places this on "the first screen". |
| 3 | Calm screen | "Welcome. Let's start with the first sound."; "Works with no internet. No account. Nothing leaves this phone."; a mini-lesson | **[NOT SPECIFIED]** whether these lines are spoken (an adult who cannot read needs them spoken). Mini-lesson layout. Continue button. |
| 4 | Lesson 1, Track B | Same as person 2 | No adult content. Same L1 words. |
| 5 | First wrong pick | "Let's look again, sound by sound" (text) | Whether spoken. He cannot read it. |
| 6 | Blend, if present | "Not yet": teacher models | Whether "Not yet" is spoken. |
| 7 | My turn, if present | Pre-screen: "Sprig would like to hear you. Your voice stays on this phone."; OK / Not now | **[NOT SPECIFIED]** what Sprig looks like on a Track B screen (Track B has no mascot). What "Not now" does and where he goes next. Whether the text is spoken. The English browser mic prompt. |
| 8 | Grown-up gate message | 3.2 exit mentions ".gu-msg, the grown-up gate message" | **[NOT SPECIFIED]** that this message exists as a screen, what it says, and when it shows. |
| 9 | End of lesson | Same as person 2 | Same gaps. |

---

## 5. "Where we still lose, and why we accept it": honest and complete?

**Partly honest. Not complete.**

What is honest: no sound-level evidence from the child's voice; a second person is needed for the strongest evidence; no outcome evidence; accent risk; variety for older children; speed for fast learners; real text after Level 4. The plan also says "access wins are not proof our method is good".

What is missing:
1. **Retention.** The question is "still using". The table has no row for it. A has no reminder, no streak, no variety, and the plan says nothing about how a child comes back on day 8. This is the biggest omission.
2. **Adult content.** Adults get child-level words. Only 55 adult texts exist. Falou's adult situations are not listed as a loss.
3. **Embarrassment.** No row for a shy adult, or a child, asked to speak aloud into a microphone, or for a teacher's 45 children to take turns on one phone.
4. **Language of the interface.** All labels are English until M5, and Urdu is only a "proposal after native review". No row for a parent who reads little English.
5. **The one-phone class (M8).** The class workflow is undefined and the daily load is untimed. No row says so.
6. **Cheap phones and weak data.** S0 is a target, not a measurement. No row says what a family gets if the first visit fails on 3G.
7. **Day limit.** The plan presents "protects next-day memory" as a reason. The only source is a lead decision. The row reads as settled. It is not evidence.
8. **Teach Your Monster "works alone"** rests on a source the plan says could not be re-checked in round 3.
9. **Amira's "15,602 students"** is not in the teardown. It comes from a search result the critics did not open. It is flagged, but still used in the bar.
10. **River's voice vs children's accents.** Not listed as a loss.

---

## 6. Verdict lines

- Person 1 (mother, Quetta): **A WINS**
- Person 2 (9-year-old, bored): **A WINS** (narrow; depends on him still using it after week one)
- Person 3 (teacher, 45 children, one phone): **A WINS** (by default; M8 is not specified)
- Person 4 (30-year-old adult, embarrassed): **A WINS**
