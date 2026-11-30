# Critic round 1: lesson loop and feel

Judged: A = PLAN-v1.md (planned). B = Falou as it exists (04-falou-teardown.md).
Live site check: I could fetch the HTML and JS files of https://orenda-project.github.io/sound-garden/ but I could not render it. The browser tools failed to connect. So I did not see the real screens. Anything I say about what is on screen comes from the plan text and the JS file names only.

## Three people, one at a time

### 1. Mother in Quetta. Child is 6, cannot read. Cheap Android, weak data, reads little English.

Answer: **A** (as planned).

- A works offline, has no paywall, and keeps the first page small. B asks for a 160 to 290 MB download, and offline mode is locked behind a subscription.
- A has no speech gate. B makes the child pass a speech check to go on, and that fails on a child's voice with no reason shown.
- A still speaks English on every label. The plan does not say how she finds "I can read some" or "Water this flower" if she reads little English. Even so, B is worse for her.

Verdict line: **A WINS**
Caveat: A's first screen must work with pictures and sound only. The plan does not say that.

### 2. Nine-year-old, behind in reading, easily bored.

Answer: **B** (as it exists). A loses this one.

- B gets him speaking in the first minute and every turn ends in a clear pass or fail. That is what holds a bored kid.
- A's content is a garden, flowers and decodable stories of 8-word sentences built from the sounds he knows. A nine-year-old reads that as baby stuff. Falou's situations (airport, job interview) at least look like an older person's world.
- A's drills are tap-only. A 4-choice tap is right by luck 25% of the time, so there is no real challenge. He will be bored or will guess.
- B does not teach decoding well, so he learns less to read. A would win on learning if its stories were age-right. The plan does not say they will be.

Verdict line: **A LOSES**

### 3. Primary teacher, 45 children, one phone.

Answer: **A** (as planned).

- B has nothing for a class. It is one learner per phone, paid, and about 289 MB on iOS.
- A plans a "teacher mode" (sounds and stories through the phone speaker), printable packs and a paper tally sheet. That fits a room of 45.
- But teacher mode, the packs and the class route all sit in M-G, the last milestone (4 to 6 sessions). In two weeks she will probably get nothing new. The plan does not promise an earlier date.
- The grown-up view (M-F) is per child, on the phone. The plan does not say how she moves between 45 children on one phone.

Verdict line: **A WINS**
Caveat: only if M-G, or at least teacher mode, lands inside two weeks. The plan does not commit to that.

## Single biggest gap on the lesson loop and feel

The loop does not close. In B, the child says a word, gets a pass or fail, and moves on in a few seconds. That is a loop with a clear next step. In A, "my turn" is optional. Nothing is marked. The child taps "I said it right" or "Again", and nothing changes on screen. There is no moment where the app shows the child was heard or was right. Immediacy is there on paper. Feedback and the next step are not. The plan calls this a feature ("no machine ever says wrong"), but it also removes the win moment that Falou builds. A needs a visible, warm close for each turn (a sound lights up, a flower grows, the word is read back) that does not judge.

## Five places the plan is vague or promises a feeling without the screen

1. **"Every lesson ends in a win."** No screen is described. Is it a sticker, a sound, a count, a picture of a flower? What does the child see after the last word?
2. **"Sprig offers 'water this flower'" and "Home shows up to 3 flowers."** No layout. Where on Home, what a flower looks like, what it does when tapped, what it looks like when it is done.
3. **"Garden grows a flower per day practised and never resets."** What does a skipped day look like? How big does the garden get? Does a lost week look sad? The plan says "no loss" but shows no screen for it.
4. **"Read with tap-a-word help and read-to-me."** What does a tap show (a picture, a sound, a meaning, nothing)? Is "read-to-me" a recorded clip or a voice? Which voice?
5. **"After 2 tries it is shown and moved on."** What is shown? Is it the word, the sound, a picture, or the letters lit one by one? The plan says "a clear reason" but gives no example on a screen.

Also vague: "a small cheer" for the silent witness, and "a garden situation per sitting" (no example for one sitting from start to end).

## What a child or a non-reading parent would not understand, or would find boring

- **Labels a parent cannot read.** "Knows it / still growing / not met yet", "Advance / Practise / Re-teach", "I said it right", "Listening helper", "Witness". A mother who reads little English cannot use any of these. The plan has no picture-only path.
- **"Made-up words" and "pseudo" words.** A 6-year-old will think "dup" is a mistake. The plan calls them "real reading, not memory" in the grown-up view, which a child never sees. Say how they are shown to a child.
- **"Come back tomorrow" and "two new sounds today".** A 6-year-old has no sense of tomorrow in a rule. It needs a picture (a sun, a closed gate).
- **"Water this flower", "a lost hat", "market stall".** Fine for a 6-year-old. Babyish for a 9-year-old, who is the second person above.
- **Decodable stories of 8 words or fewer per sentence.** Boring for a nine-year-old. Hard to call "a story" for anyone.
- **Internal words in the plan.** BKT, Leitner, grapheme, CVC, foil, Arpabet, pL. These are for the builder. They must not reach any screen. The plan does not say that they stay off screens.

## Things about getting more students that would not bring one new student

- **101 pattern pages on GitHub Pages.** Search traffic takes months to grow. The plan does not say what search term a mother in Quetta would type. The pages are in English. Counting visits is not possible (no analytics, by promise). So nobody will know if it worked.
- **Install prompt after the first lesson.** This brings back a student who already came. It adds no new student. Also `beforeinstallprompt` does not work on iPhone.
- **Share card "I learned 12 sounds".** A parent has to press share and send it to someone who then comes. It helps only if the card gives a reason to try.
- **Printable packs and QR codes.** These bring students only if someone hands them out. The plan says "never push teachers" and gives no way to reach teachers. So the printed packs have no path to a child.
- **Classroom route (teacher phone, paper).** This could bring 45 children at a time. But it needs a teacher who finds it, and there is no route to her. It is the only item here that could really add students, and it is in the last milestone.
- **Lighthouse SEO 90+.** This is a site score, not a student count.

## Verdict lines (for the three people)

- Mother in Quetta: **A WINS**
- Nine-year-old: **A LOSES**
- Teacher with 45 children: **A WINS** (only if teacher mode lands inside two weeks)
