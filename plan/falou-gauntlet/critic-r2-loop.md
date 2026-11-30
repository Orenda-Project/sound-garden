# Critic round 2: the lesson loop and feel

Reviewer: harsh critic, did not write PLAN-v2 or the teardown.
Read: 04-falou-teardown.md (B), PLAN-v2.md (A). Did not read PLAN-v1 or critic-r1-*.

**What I could check of the live site.** I fetched https://orenda-project.github.io/sound-garden/ with curl. It returns only a shell: "Sound Garden needs JavaScript to play the lessons." I could not run the app, so I judged the site as it is today from PLAN-v2's own description of it (the code facts in section 1.1). I did not see a lesson screen.

**What "B as it exists" means.** I read B as Falou, the app in the teardown, since the brief says B is how Falou works. If you meant today's Sound Garden as B, read every "A wins" below as "A as planned beats today's site" and recheck person 3.

---

## The four people (after two weeks, binary)

**1. Mother in Quetta, 6-year-old who cannot read, cheap Android, weak data, reads little English.**
Answer: **A as planned.**
- Falou needs a paid account after a paywall, and its app is 160 to 289 MB. Offline is locked behind a subscription. Her child gets nothing from it: it teaches adult speaking and assumes reading.
- A is free, no login, no paywall, and its first page is about 97 KB. Its garden and sounds suit a 6-year-old.
- Caveat: the things that would bring her back (Listen with me, the helper, adult labels on onboarding) arrive late or are not specified (see the walkthrough).

**2. 9-year-old, behind in reading, easily bored.**
Answer: **B as it exists (Falou).**
- Falou gives more per screen: short videos, speaking from minute one, real situations, a clear next step after each item.
- A's first two weeks give this child Level 1 words (cat, sat), a sun-and-closed-gate screen once two new sounds are met, and a leaf and garden close. The real challenge (tile building in every lesson, placement) is at M4 to M7, mostly after two weeks.
- Falou's red X and paywall are real flaws. They do not outweigh its variety for a child who gets bored.

**3. Primary teacher, 45 children, one phone.**
Answer: **A WINS (narrowly).**
- Falou is one paid account per learner, with no class mode. It does nothing for 45 children on one phone.
- A is free, with no login. But the class features (M6) are not in the first two weeks. The win is "free and open", not anything the plan adds in two weeks.

**4. 30-year-old adult who cannot read English and is embarrassed.**
Answer: **A WINS.**
- Falou asks for speech out loud, shows a red X for a miss, and sits behind a paywall. Every one of those is public shame for an adult.
- A has no speech gate, no red, no paywall, a grown-up look with no mascot, spoken labels, and adult text for 55 of 111 stories. It is private.
- Gap: the plan does not say what an adult sees on the first onboarding screen.

---

## The single biggest gap on the lesson loop and feel (A against B)

**A does not speak in the lesson loop until M5, and M5 is late.** Falou's core is that the learner speaks from the first minute and gets a clear result. A's own text contradicts itself here:
- Summary: "The child speaks from the first lesson."
- Section 2: "Say the sound in lesson 1 ... 'my turn' recording in the normal loop from M5."
- Section 5 (M5): "My turn" is in the default loop only at M5.

So for M1 to M4, every turn is a tap, and the first three minutes contain no speech. The plan still calls this "Same feel" as Falou. It is not. The fix is to put one spoken step (even "tap to hear, tap to say, I say it myself") into lesson 1 at M1 or M2, not M5.

---

## First 3 minutes of A, screen by screen (person 1, then person 2)

[NOT SPECIFIED] = the plan does not say what is on screen.

**Person 1 (mother with a 6-year-old)**
1. Open the site. The plan says nothing about the first load screen beyond the M1 share fixes, which are not visible. [NOT SPECIFIED: what a first-time visitor sees]
2. "Who is reading?" with the existing faces. In M1 a third card "Older child (9+)" is added. The card labels are not said to have spoken labels or icons. [NOT SPECIFIED: onboarding wording and whether it has spoken labels; the plan gives spoken labels to Home and the report only]
3. Avatar picker (existing). [NOT SPECIFIED: whether a name is asked]
4. Home: the garden (existing), icons with spoken labels (existing `data-say`). The flowers strip is hidden when empty, so nothing shows at minute 3. [NOT SPECIFIED: which button starts lesson 1, and whether there is a first-time hint]
5. Lesson 1 (existing content, not described). The plan says "say the sound in lesson 1" but also that "my turn" arrives at M5. [CONTRADICTION: is there a spoken step in lesson 1 before M5?]
6. First turn: a 2x2 read-and-pick. A wrong pick fades grey (M1). The sounds light and the word plays only at M5. Before M5, the close is the existing gate text. [NOT SPECIFIED for M1 to M4: what closes the turn]
7. Second miss: "We'll meet this one again" (existing clip). The right card glows only at M5. [NOT SPECIFIED before M5]
8. Lesson end: the existing celebration. The word-card row is M5. [PARTLY SPECIFIED]
9. Minute 3: the next step. The new-sound rule (M2) may show the sun-and-gate screen. The plan does not say whether lesson 1 has 2 new sounds or where the "next" button goes. [NOT SPECIFIED]

Result: for person 1, minute 3 is a grey fade, a clip, and a celebration. There is no spoken step and no clear "next" the plan defines.

**Person 2 (9-year-old)**
1. Same first screen, then "Older child (9+)" (M1). Track B: no mascot, longer sittings. [PARTLY SPECIFIED]
2. The first Track B lesson uses Level 1 text (cat, sat). The plan says it is "short by nature" and admits it looks babyish. Placement (M7) is later. [PARTLY SPECIFIED: the child starts at L1.01]
3. Home in Track B: a plain list, empty at first. [NOT SPECIFIED: what the first screen says]
4. Tile building is in "every lesson" (summary), but the plan does not say which step of the lesson it is or from which milestone. The M5 test list names "spell" as a turn type. [NOT SPECIFIED: where the spell step sits]
5. Turn 1: 2x2 pick. Turn 2 onward: the same. [NOT SPECIFIED: what the 9-year-old is told about why there is no mascot]
6. After two new sounds the sun-and-gate screen says "That's our new sounds for today" and stops the lesson. [SPECIFIED, but a bored child will feel it as a stop]

Result: person 2 spends three minutes on tap-only Level 1 items with a garden and a leaf. Nothing shows her she is learning something harder.

---

## "Listen with me": would person 1 do it every few days?

Probably for two or three days, then not. What stops her:
- It is M5. It does not exist in the first two weeks.
- It is offered on Home only after the day's first lesson, so she must finish a lesson first.
- She must judge "same" or "not the same" by ear, without knowing what a phoneme is, and the plan does not say what "same" means to the adult. [NOT SPECIFIED: what the adult is told before the first use]
- She must hold the phone steady while the child reads, in a room with siblings and no quiet.
- Nothing rewards her for doing it. "Thank you" and a count are all she gets.

It is a good design for a parent who reads a little English. The plan has no first-time explanation and no reason to come back on day 4.

---

## Anything a child or a non-reading parent would not understand or would find boring

- Labels: "tapped", "built with tiles", "heard by you", "still growing", "three evidence types". For a non-reader these are words without meaning. The plan says "No jargon", then uses this jargon on the adult report.
- "Flowers to water" needs the metaphor explained. The plan gives it a flower icon but no first-use line.
- "Alien words" for a 6-year-old: fine. For the adult: "why are we sounding out nonsense?" The one spoken line ("It isn't a real word") is aimed at the child, not the adult.
- The leaf after every turn and the garden "only grows" are babyish for a 9-year-old. The plan admits it.
- "Stops at 3 minutes" for the helper: the six steps (contrast rounds, two or three builds, four reads, a story, step-back) cannot all fit in 3 minutes. A child is cut off mid-helper, which breaks the promise that "every step closes".
- The 2-new-sounds-per-day rule stops a motivated child with a sun screen. For a bored child that is a wall.

---

## What the plan says about getting more students, and what would bring one

Things the plan lists that will not bring one new student:
- Share fixes (og:image, sitemap, robots, canonical). They change the preview for people who already have the link. They bring no one new.
- Search Console clicks and GitHub repo views. The plan says they do not count site visits or learners. They tell us nothing about students.
- Pattern pages (M10). The plan calls this a low-confidence bet, months out, and not countable.
- A teacher or parent "telling us". That is feedback, not a new student.

The one thing most likely to bring a new student, and cheap enough to do now: one printed card with a QR code to `#/play`, handed to parents by one teacher or family member at a school gate or market. The plan's only printed item is M8 (report sheet). A QR card for the play link is not in any milestone. Forwarded WhatsApp links rarely open (the plan's own figure: about 3 in 8,000 forwards), so a link on paper is the better bet.

---

## Verdict lines

- Person 1 (mother, 6-year-old, weak data): **A WINS**
- Person 2 (9-year-old, bored): **A LOSES**
- Person 3 (teacher, 45 children, one phone): **A WINS** (narrowly; free and no login, not class features)
- Person 4 (adult, embarrassed): **A WINS**

## Things the owner should fix before this plan is trusted on the loop

1. Put one spoken step into lesson 1 at M1 or M2, and fix the contradiction between "from the first lesson" and "from M5".
2. Specify the first-visit screens, the onboarding text with spoken labels, and the first Home button to press.
3. Specify what closes a turn before M5, and where the tile step sits in a lesson.
4. Make the helper fit in 3 minutes or drop the "stops at 3 minutes" line.
5. Add a plain first-use line for Listen with me, saying what "same" means.
6. Ship a QR card for the play link now, not at M8.
