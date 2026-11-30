# Sound Garden: next phase plan (v4)

Date: 2026-11-30. This plan stands alone. v1, v2 and v3 are kept unchanged beside it.
Inputs: reports 01 to 05, PLAN-v1 to v3, critics rounds 1 to 3, the lead's rulings, the coordinator's verified Whistle facts, Chrome's own Prompt API page (fetched 2026-11-30), and my own checks of the code (marked **[checked]**). **[unverified]** = nobody has checked it. **[memory]** = known from before, not re-checked.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns."

## Two depths of detail (read this first)

| Milestones | Depth | Meaning |
|---|---|---|
| **M1a, M1b, M2, M3 (all parts)** | **Build depth** | A builder can start with no questions. Files, lines, rules, data shapes and exit tests are exact. |
| **M4 to M12** | **Direction depth** | Direction, data, exit test, risks. **Each gets its own build spec and its own critic pass when it starts.** They are not build-exact here and do not pretend to be. |

Names used in this plan:
- **Sound Out decision (N)** = entry N in `~/Documents/free_work/sound-out/plan/decisions.tsv`. (3) = 2026-10-05, night one is a lesson, placement is an opt-in "I can read some" skip (a lead call, adopted). (14) = 2026-10-06, new sounds capped at 2 per calendar day and "learned" needs a next-day retrieval (lead call, adopted). (18) = owner: ElevenLabs River, Kokoro dropped. (30) = owner: hybrid, Kokoro for easy L2 to L7 clips.
- **Track A** = the child look (Sprig mascot). **Track B** = the plain look (no mascot, fewer, longer sittings). These words never appear on screen.

---

## What changed since v3, and which critic caused it

| Change | Caused by |
|---|---|
| Two depths of detail stated at the top; M4 to M12 each say their build spec gets its own critic pass | Lead ruling 1 |
| M1a answers all 14 open builder questions and applies build corrections 1 to 11: CI installs Playwright **and Chromium**; build id stamped into `sw.js` by a Vite plugin; old `sg-v1` audio **moved**, not wiped; activate deletes only `sg-` caches (shared origin); `/assets/` leaves the media rule; no `skipWaiting`, so code never changes under an open lesson; deploy job fully specified; `facts.py` patterns exact; size gate static and per-file; five overlay references listed; `wip/m2` tagged before delete | Build critic r3 §1, §9 items 1 to 11 |
| Record hook covers all **15 `.record(` call sites in 11 files** [checked; critic wrote 17, its own list has 15] and the third pick mechanism `choice()` in `screens/l1steps.js` (`l1-pick`, no pick returned) | Build critic r3 §2 |
| All three UTC dates named (`session.js:165`, `onboarding.js:236`, `screens/session/run.js:67`) and what happens to stored days | Build critic r3 §2, §9 item 19 |
| Tile guess is conditional per sound: g = 1 / C(n − k + r, r), which is 1/(n − k + 1) for a letter used once; g ≥ 0.5 counts as no evidence | Build critic r3 §3 |
| Two-sound wrong picks and timeouts give no update | Build critic r3 §9 item 18 |
| Listen-with-me pool corrected to **313** real-word targets [checked]; made-up words and qu, ff, x get word-level "same / not the same" only (weak); 667 new clips would fix it [checked count] | Build critic r3 §2; lead ruling 3 |
| Day limit counts **new sounds** (not letters) for both tracks and Levels 2 to 4 [checked: L2.12's 9 new spellings bring 0 new sounds]; a sitting is never split | Build critic r3 §7.1; lead ruling 3 |
| Database test uses a **real captured v1 database**; backfill is rebuildable; the "kill switch" is called what it is, a hot-fix deploy that reaches phones on their next launch | Build critic r3 §4; lead ruling 3 |
| M3 split into M3a, M3b-1, M3b-2, M3b-3, M3c; M6 into M6a and M6b; M12 into M12a (witness) and M12b (language model) | Build critic r3 §5 |
| Big-screen hosting limits stated (no isolation headers on Pages, 100 MB file limit, cross-site download breaks the "no calls to other sites" check, shared quota); one owner question with a recommendation; Whistle lives in the repo; W0 measures single-thread speed with pass numbers | Build critic r3 §6; lead ruling 4 |
| Contradictions fixed: "no questions" vs "who is reading"; turn close per turn type (now a full table incl. `choice()` screens); older child's check timing; leftover 0.05 heard guess; 111 vs 110 stories; press-and-hold meaning; undefined references | Loop critic r3 §4; lead ruling 5 |
| The adult has his own door: the existing "A grown-up" card already creates a learner profile with a calm screen [checked]; the plan now says so and keeps "Older child" for children only | Loop critic r3 person 4; lead ruling 6 |
| Progress line with the next three lessons on the existing end-of-lesson screen | Loop critic r3 §6; lead ruling 7 |
| Praise tied to what really happened: "I said it right" is a self-tap; My turn's close praises listening to yourself, not being right | Loop critic r3 §2; lead ruling 8 |
| Accent guard: first-use line "a different accent is not a mistake", one example; sound pairs that local accents merge come from the course's own Urdu notes and count as weak until a native speaker confirms | Diagnosis critic r3 §3; lead ruling 9 |
| Learner model honesty: formulas assume random guessing; position guard misses bias at 60% accuracy or more; both tuned on the replay | Diagnosis critic r3 §4; lead ruling 10 |
| Read Along and Teach Your Monster claims softened to what the pages say | Diagnosis critic r3 §0, §8 |
| "Where we still lose" adds: a second person needed for the best evidence; no outcome evidence; accent; speed for fast learners | Diagnosis critic r3 §7; lead ruling 11 |
| Smallest honest outcome check: the same 20-word check at the start and 4 weeks later, on the device, shown only to the adult | Diagnosis critic r3 §9; lead ruling 11 |
| Estimates: about 55 sessions (phone tier), about 66 with the big-screen tier | Build critic r3 §8 |
| v3's disagreements accepted by the lead and folded in | Lead |

---

## 0. One-page summary

**What the learner will feel**
- No sign-up, no typing, no paywall. One picture question first: "Who is reading?" (spoken cards). Then a sound.
- Every turn closes in a way tied to what happened: a right tap or build lights the word's letters and plays it with a praise line; a wrong pick fades grey and the sounds are shown; "My turn" praises the child for listening to themselves (it does not say they were right).
- From M2 every lesson has "My turn": record, hear the teacher, hear yourself, then tap "I said it right" or "Again". That tap is the child's own judgement; nothing checks it.
- The end-of-lesson screen names the next three lessons, so an older child sees a finish line.
- From M4, "I can read some" (opt-in) gives a short tap-and-tile check and starts at the right lesson, in the plain look. Before M4, everyone starts at lesson 1.
- Shaky sounds come back as "flowers to water": about 2 minutes of teaching, then an optional story.

**What the grown-up will see**
- A grown-up learner taps "A grown-up" on the first screen and gets the plain look: no mascot, "Welcome. Let's start with the first sound." (exists today).
- A supervising adult opens the grown-up area by holding the grown-up icon for 3 seconds (it says "For grown-ups, keep holding" at half a second, then opens). Settings and outside links stay behind the written sum, which now also speaks.
- "Listen with me" (M7): the adult hears the teacher's word and compares; if different, picks what the child said. A different accent is not a mistake.
- A report by sound with "heard", "built", "tapped" kept apart (M5, M9); a before-and-after 20-word check after 4 weeks (M4/M5).
- An Install button (icon, word, spoken label) for phones and Chromebooks; a printed QR card and a "how to start" sheet.

**Order**

| # | Milestone | Depth | Exit in one line |
|---|---|---|---|
| M1a | CI, offline cache, size gate, facts, one source folder | build | CI green and deploy only after CI; audio survives deploys; `#/play` size gated |
| M1b | What people see first | build | No red mark; L5 to L7 labelled; share preview; QR card and sheet; in-app bar; older-child card; install |
| M2 | Speak and close | build | My turn in every lesson; every turn type closes as specified; progress line |
| M3a | Skills from the app lexicon | build | 101 skills; every target and story word mapped |
| M3b-1 | Database upgrade and backfill | build | Real v1 fixture survives; backfill rebuildable |
| M3b-2 | Event hooks: gate, spell, warm | build | Every graded mark in these screens gives one event |
| M3b-3 | Event hooks: `choice()` screens, levelcheck, attack, check, blend, l1mastery, l1review | build | Same for the rest |
| M3c | Local day, day limit, next-day warm-up | build | Local date everywhere; new-sound limit for both tracks |
| M4 | Placement (opt-in) + start check | direction | Places at the first point under 90%; stores the 20-word start check |
| M5 | Thin grown-up view | direction | Counts by sound, three kinds apart |
| M6a | Stories checked, questions | direction | Extended checker, 220 questions, off-ramp page |
| M6b | Helper | direction | Four teaching steps + optional story for every L1 sound |
| M7 | Listen with me | direction | Heard evidence with misreading pick and accent guard |
| M8 | One-phone classroom | direction | Many children on one phone |
| M9 | Full report + 4-week check | direction | Reasons, next step, before-and-after |
| M10 | Stories for thin sounds | direction | v, y, z, zz, qu, ff first |
| M11 | Pattern pages (a bet) | direction | Real prerendered pages |
| M12a | Listening witness (Whistle) | direction | After W0 and S7 to S10 pass; never marks wrong |
| M12b | Local language model (big screen) | direction | After BS1 to BS6 pass |

**Child gate:** from M2 on, a milestone is "done" when a real child has used it on the named test phone. **Until the owner names the phone, milestones can be "built" but not "done".** The next milestone may be built against fixtures while the child plays.

---

## 1. Ground truth

### 1.1 Facts checked in the code

| Fact | Evidence |
|---|---|
| `.record(` call sites: **15 in 11 files**: `session.js:130`; `screens/attack.js:96`; `screens/spell.js:36,79`; `screens/check.js:42`; `screens/l1mastery.js:69`; `screens/l1review.js:40,63`; `screens/warm.js:35`; `screens/levelcheck.js:39`; `screens/l1oral.js:41,53,68`; `screens/blend.js:56,61` | [checked] grep in `engine/app/src` |
| `choice()` in `screens/l1steps.js:26` (used by oral, name-sound, b/d/p/q screens) emits `mark('l1-pick', …)` and returns no pick or position | [checked] |
| `gate()` returns `{judged, correct, attempts}` (`gate.js:145,160`); a timeout returns `{judged: attempt > 1, correct: first ?? false, timeout: true}` (`gate.js:135`) | [checked] |
| UTC dates: `session.js:165`, `onboarding.js:236`, `screens/session/run.js:67` (`toISOString().slice(0, 10)`) | [checked] |
| Grown-up card on "Who is reading?" (`onboarding.js:82`) creates a Track B learner profile "Grown-up N" and shows a calm screen: "Welcome. Let's start with the first sound." with "Works with no internet. No account. Nothing leaves this phone." then a mini-lesson | [checked] `onboarding.js:66-72,166-174` |
| App lexicon (`lexicon.json` + three `levels/L*.json` lexicons): 2,106 words, all with `g` and `p` | [checked] |
| Options: 1,292 entries, **1,252 distinct targets** (the app keeps the first, `content.js:31`); 313 distinct targets have at least 2 one-sound misreadings with a word clip; all 313 are real words | [checked] |
| Made-up targets: 338. Thin-sound targets with at least 2 voiced misreadings: qu 0 of 7, ff 0 of 4, x 0 of 13, z 2 of 31, zz 1 of 6, v 3 of 43, y 6 of 47. Clips needed to give made-up and thin-sound targets up to 3 voiced misreadings each: **667** | [checked] script |
| New sounds per sitting, counted by sound (spellings of a known sound count 0; x = k+s and qu = k+w count 0): Track A max 1 per sitting in L1, and 2 to 4 in six L2 to L4 sittings (L2.05, L2.11, L3.03, L4.04, L4.07, L4.11). Track B: L1 teaching sittings bring 2 or 3 (L1.02 s, a, t), L4.11 brings 4. **L2.12 (bb, dd, gg … 9 spellings) brings 0 new sounds** | [checked] script over `appSittings` and `g2p` |
| Stories: 111 texts in the data (L1 in `lessons/L1.*.json`, L2 to L4 in `levels/L2-4.json`, which is the source; the copies in `lessons/L2-4.*.json` are duplicates). 7,820 words, max 145. L1.02's A text is 3 words, so **110 are used as stories**; "111" is never shown to users | [checked] |
| Audio: 9,105 index keys pointing to **7,909 distinct files** | [checked] |
| `README.md:62` and `:98` say "7,925 voiced clips", `index.html:8` says "43 sounds, 7 levels, 108 lessons" | [checked] |
| Wrong-pick styles: `.opt.wrong`, `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops`. `style.css:312` paints the third card's play button coral **as a position cue** (with teal, violet and dots). `.printed.tricky .g.heart` and `.gu-msg` also use the oops tint | [checked] own grep + build critic r3 |
| Service worker: one cache `sg-v1` for code and media; `skipWaiting` + `clients.claim`; activate deletes every cache not named `sg-v1`; `STATIC` regex includes `/assets/` | [checked] `public/sw.js` |
| `engine-overlay/` 10 files byte-identical to `engine/app/src` | [checked] |
| CI: `check_ph_keys.py` fails at `import engine_compat` → `playwright`; `check_practice_links.py` and `vitest` have never run in CI since | [checked] + build critic r3 (ran `gh run view`) |
| `#/play` first load on a scratch build: content 356 KB, main 87 KB, CSS about 36 KB, fonts about 107 KB gzip → 560 to 600 KB | build critic r3 measured; I checked the two big chunks |
| `check_finch.py` fails on `fetch('https://…')` (any absolute fetch) | [checked] `tools/check_finch.py:14` |
| Live site `https://orenda-project.github.io/sound-garden/`, origin shared with other Orenda-Project Pages sites | [checked] |

### 1.2 Chrome's built-in model

Chrome's Prompt API page (updated 2026-10-21): web at Chrome 148, extensions at 138; Chromebook Plus only on ChromeOS; 22 GB free; more than 4 GB VRAM, or 16 GB RAM and 4 cores; not Android, not other Chromebooks. Whether "148" means stable for all pages: [unverified].

### 1.3 Cactus Whistle (verified by the coordinator, 2026-11-30)

One 16.9 MB file; weights and engine (incl. prebuilt runtime binaries) Apache-2.0; English, German, French, Spanish, Italian, Dutch, Polish (no Urdu); word timestamps; keyword biasing; browser build and in-browser demo; 16 kHz mono; quiet clips return empty. **Not stated:** accuracy on children or accents, ChromeOS, WebGPU, streaming, phonemes, speed on anything but an Apple M4 Pro. Earlier Sound Out spike: "cake" accepted as "take" at 0.83 on adult TTS.

### 1.4 Owed by the owner

| Owed | Needed before |
|---|---|
| Test phone in `docs/test-phone.md` (make, model, RAM, Android, Chrome) | M2 "done" |
| His Chromebook in `docs/test-chromebook.md` (make, model, RAM, Plus or not, ChromeOS, Chrome) | W0, BS1 |
| Playtest: 3 days in a row after M3c; one session for each of M2, M4, M6b, M7, M8 | each "done" |
| One listener who reads little English tries Listen with me | M7 "done" |
| **River budget before M5** (labels), then M6 content | M5 |
| Pick the "v" sound (needed by M6b step a, `ph:v:pure`); listen to the 65-clip sample | M6b |
| Read ElevenLabs commercial terms | M6a |
| A native Urdu speaker to confirm the accent-merged pair list | M7 "done" |
| Orenda-Project admin verifies the site in Google Search Console | not blocking |
| Hand out 20 QR cards to families he knows | after M1b |
| Answer question 6 (model host) | M12b |

---

## 2. Bars, corrected claims, where we still lose

| Bar | What its pages say (as fetched by the critics) | What we take |
|---|---|---|
| **Falou** | speak from minute one, pass/fail per item, situations, videos, paywalls, red X | speak every lesson; close every turn; no paywall, no red |
| **Amira** | listens to the child read; notes what was read correctly, skipped, changed; "differentiated lesson plans"; claims many scaffolds. **Names no error categories or detection rule.** "Moderate", 2 studies, 15,602 students, +0.15: from a search result, page not opened by any critic. The +0.64 study was Project LISTEN, its predecessor | a person hears the child; errors feed practice |
| **Read Along** | its help page: works without Wi-Fi after download; the buddy uses Google speech recognition and text-to-speech; **it does not say whether voice is processed on the device**; guardians see general progress. A Classroom help snippet (page not opened) says most languages are processed on the device. It **does not publish** a sound-level diagnosis (silent, not negative) | free, offline after download |
| **Teach Your Monster** | free play on computers and apps; "struggling graphemes repeated more often" was confirmed on `?p=917` by the round-2 critic and could not be re-checked in round 3; whether an account is required is not shown | missed sounds come back more often |

### Where we still lose, and why we accept it

| We lose on | To whom | Why we accept it now |
|---|---|---|
| Sound-level evidence from the child's own voice | Amira | machine judging of a young child's speech is unshown; a person's ear with a misreading pick is the best we can check |
| **Needing a second person for the strongest evidence** | Read Along, Teach Your Monster (they work alone) | taps and tiles work alone but cannot show the child can say a sound; we say so in the report |
| Accent read as error | — (our own risk) | first-use guard, weak weight on merged pairs until a native speaker confirms |
| Adaptive next practice across many options | Amira | one open, explainable helper with a step-back rule |
| Variety for older children | Falou | no video, no game layer, no new art |
| Speed for a fast learner | any app without a day limit | the limit protects next-day memory (Sound Out decision 14); the limit can be lifted by the adult (setting, behind the sum) |
| Real-text reading after Level 4 | book-based products | 46 practice texts and a link list; a handoff, not a path |
| **Any evidence that a child reads better after using it** | everyone with a study | none yet; the 4-week before-and-after check (M4/M9) is the smallest honest step; it shows change, not cause |

Fitness (free, offline, no login, cheap phone): Amira cannot be used by this child; Read Along fits and works alone; Teach Your Monster may need an account. Access wins are not proof our method is good.

### Falou mechanic, our version

| Falou | Ours | Better or worse |
|---|---|---|
| Speak from minute one | lesson 1 asks the child to say the sound; recording from M2 | same from M2, but nothing checks the speech |
| Pass gate on speech | self-tap "I said it right"; later a quiet Whistle confirm | worse at holding a child to speaking; better on false "wrong" |
| Situations, videos | 110 stories, 55 adult texts; no video | worse |
| Streak | garden only grows; progress line names next 3 lessons | better for children; the finish line is new |
| Weak-word list | flowers to water with teaching | aim: better; untested |

---

## 3. Screens and turn close

### 3.1 First three minutes (today plus M1b and M2)

| # | Screen | What it says or shows | When |
|---|---|---|---|
| 1 | Landing | garden picture; big "Play" button (play icon + word); "Install" button (download icon + word) only if the browser offers it; both speak on a short hold | today + M1b |
| 2 | Who is reading? | three picture cards: "A child", "Older child (9+)", "A grown-up"; each speaks on a short hold | today + M1b (middle card new) |
| 3a | Child | avatar picker (existing, 6 avatars [checked count in `avatars.js` by builder]) | today |
| 3b | Older child | no avatar; profile "Reader N"; calm screen "Let's start reading." | M1b |
| 3c | Grown-up | calm screen "Welcome. Let's start with the first sound." (exists) | today |
| 4 | Lesson 1 | existing first sitting (L1.01 oral sound games for Track A; mini-lesson for Track B) | today |
| 5 | Turns | close per 3.2 | M2 |
| 6 | End of lesson | existing celebration + word cards (each shows the word in large letters and plays it when tapped) + **progress line**: "Lesson 3 done. Next: Lesson 4 (m, d), Lesson 5 (g, o), Lesson 6 (c, k)." | M2 |
| 7 | Home | garden (Track A) or list (Track B); next lesson node pulses, labelled with its letters | today |

### 3.2 Turn close, every turn type (M2)

| Turn type (file) | Right | First miss | Second miss |
|---|---|---|---|
| Read-and-pick (`gate.js`) | card teal; letters light one by one with their sounds; word plays; praise line (`teacher.right`) | picked card grey, no shake; "Let's look again, sound by sound" (`ui:gateRepair`); sounds light and play | right card glows teal; its sounds light and play; "We'll meet this one again" (`ui:gateReview`) |
| Picture or sound pick (`choice()`, `l1steps.js`: oral, name-sound, b/d/p/q) | card teal; its clip plays; praise line | picked card grey; the target's clip plays again; `teacher.wrong` models it | right card glows and plays; next |
| Letter pick (`spell.js` letter step, `warm.js`) | letter teal; its sound plays; praise line | grey; `teacher.wrong` models the sound | right letter glows and plays; next |
| Build with tiles (`spell.js` word step) | slots teal; letters light with sounds; word plays; praise line | wrong slot border grey; tile returns to tray; the right sound for that slot plays | right letters fill in, glow, word plays; next |
| Blend with "I'll listen" (`blend.js`) | as read-and-pick right | "Not yet": teacher models (existing) | next |
| **My turn** (`myturn.js`, M2) | after both clips play: the star appears and "You listened to yourself. Well done." (praise for the act, not correctness); "I said it right" then lights the letters and plays the word once more | "Again": teacher plays, record once more | after 2 takes: `teacher.ack` ("Good trying"), next |
| Listen-with-me word (M7) | child sees a star on the word card | nothing shown to the child | nothing shown to the child |

Exit (DOM, per turn type): the lit-letters class appears; the expected clip is in `window.__engine.trace`; no element has `animation-name: shake`; the picked card's background equals the grey token. The tricky-word heart (`.printed.tricky .g.heart`) and the grown-up gate message (`.gu-msg`) are excluded (they are not wrong marks).

### 3.3 Other screens

| Spot | On screen | When |
|---|---|---|
| Labels | a short hold (existing `data-say`, about half a second) speaks a label | today |
| Grown-up door | tap the grown-up icon on Home: it speaks "For grown-ups. Keep holding." and a ring fills; at 3 seconds the grown-up area opens. One gesture: the label speaks first, the door opens only if you keep holding | M5 |
| Written sum | settings, deleting data, lifting the day limit, outside links stay behind the sum; a speaker button now reads the sum aloud | M5 |
| Day limit reached | sun, closed gate, Sprig asleep (existing art); "That's the new sounds for today. Let's play with the ones you know." Buttons: Stories, Flowers, Sound it out | M3c |
| Flowers to water | strip of up to 3 flowers with letters; first use spoken: "These are sounds to practise. Tap one." | M6b |
| Read to me | sentence clips in order, each sentence lit (L1, L2, L4); L3 plays one clip with the whole text lit | M6a |

Banned on any screen: BKT, Leitner, grapheme, phoneme, CVC, foil, pseudo, Arpabet, pL, witness, Track, weak, fail, wrong, poor, behind.

---

## 4. Evidence and the learner model

### 4.1 Evidence kinds

| Kind | From | Weight |
|---|---|---|
| `heard` | Listen with me (M7); blend "I'll listen" | guess and slip are placeholders until the S2 replay; starting values in `engine/app/src/learner.js` are guess 0.1, slip 0.15 [assumed, set to be tuned]; weak "something else" and accent-pair marks use one quarter weight |
| `tiles` | spell word builds, helper, placement | guess by 4.2; slip 0.1 [assumed] |
| `tap` | read-and-pick, `choice()`, letter pick, placement | guess by 4.2; slip 0.1 [assumed] |
| `self` | My turn "I said it right" | never moves a sound; shown as effort only |

### 4.2 Guess formulas (all assume **random guessing among what is left**; real children eliminate, prefer positions and remember clips, so these are starting values tuned on S2)

| Layout | Formula for one sound | Notes |
|---|---|---|
| Read-and-pick (`options.json`) | g = 1 / (1 + m), m = foils whose `p` equals the target's everywhere except this position | m = 0 → no evidence. A wrong pick of a foil differing in two positions → no update. Worked: `cat` {sat, kit, sit}: onset 1/2, vowel 1/2, final none |
| `choice()` picture sets (`optionset.js`) | same rule using `p` from the lexicon | distractors are chosen with different first sounds, so most positions give no evidence; the oral first-sound pick (3 fixed cards) is 1/3 for the first sound only |
| Letter pick | g = 1 / cards | 3 cards 1/3; first sittings 2 cards 1/2 |
| Tiles (exact order) | one sound whose letter (grapheme) is used r times in the word, k slots, n tiles: **g = 1 / C(n − k + r, r)**; r = 1 gives **1 / (n − k + 1)** | `ship` (k 3, n 5): 1/3 per sound. `sat` with no extra tiles: 1/1 → no evidence. `tat`, sound t (r 2), n 3: 1/C(2,2) = 1 → no evidence. **g ≥ 0.5 → no evidence** |
| Timeout | none | first-try timeout: not judged; later timeout: judged wrong for the word, **no sound update** |

### 4.3 Rules

1. "Still growing": at least 5 judged tries with evidence on that sound, on at least 2 different local days, and (BKT below 0.6, or a full-weight heard miss of that sound on 2 different days).
2. "Knows it": a next-day pass, and at least one right answer that is a made-up word, a tile build with g below 0.5, or a full-weight heard read. Real-word taps alone never make "knows it". (Weakness noted by the diagnosis critic: a next-day pass may replay a remembered clip; the warm-up therefore uses a different word with the same sound when one exists.)
3. Real and made-up words counted and shown apart.
4. Position: every judged pick uses a Fisher-Yates shuffle (replace `sort(() => Math.random() - 0.5)` in `spell.js` and `warm.js`; in `optionset.js` keep the seeded set but shuffle the order freshly each time). Each tap stores the position. **Guard:** at least 14 of the last 20 taps in one position and accuracy under 60% → tap weight 0 for that session, report says "taps looked patterned today". **This misses a child who taps one place and is right 60% or more of the time;** S2 checks how often that happens.
5. Priors fixed, versioned, tuned only on S2. Counters always kept.

### 4.4 Listen-with-me evidence

| Listener | Evidence |
|---|---|
| Same | positive (full heard weight) on every sound of the word |
| Not the same → a misreading button | negative on the one changed sound, positive on the others; quarter weight if the pair is on the accent list (4.5) |
| Not the same → Something else | quarter-weight negative spread over the word; never enough alone for "still growing" |
| Words with no voiced misreadings (made-up words, qu, ff, x and most z, v, y words until the 667 clips exist) | only Same / Not the same; Not the same = quarter-weight spread |

### 4.5 Accent guard

- First use, spoken: "A different accent is not a mistake. If your child says the word their own way but it is still the same word, tap Same." Example on screen: the word "cat" with "Same" highlighted, and the line "Said a little differently, but still cat: Same."
- Accent list (interim, from `english-reading-course/course/level-0/urdu-speakers.md`): th as t or d (think/tink, this/dis), v and w, short vowel contrasts (bit/bet/bat), an added vowel before clusters (sport/isport). Marks on these pairs count at quarter weight until a native speaker confirms or edits the list (owed). Taps and tiles on the same sounds count normally.

### 4.6 What each kind cannot know

| Kind | Cannot know |
|---|---|
| tap | whether the child can say it; positions no foil changes; a lucky right; a mis-tap vs a confusion; elimination vs knowledge |
| tiles | reading (it is spelling from hearing); copying if the word were visible (it is hidden) |
| heard | sounds the listener cannot hear; accent vs error (guarded, not solved); two-sound errors |
| self | anything |

---

## 5. Build-depth milestones

### M1a. CI, offline cache, size gate, facts, one source folder

**The 14 questions (round 3) and the 15 (round 2), answered**

| # | Question | Answer |
|---|---|---|
| 1 | Chromium in CI? | **Yes.** In `ci.yml` after `actions/setup-python`: `pip install playwright==1.62.0` then `python -m playwright install --with-deps chromium`. Needed by the two checkers' import, `check_offline.py`, and the M1a service-worker tests |
| 2 | `wip/m2`? | First `git worktree remove ../sound-garden-port` and `git worktree remove .claude/worktrees/agent-aa15eb91bec9aac5c`. Then `git tag archive/wip-m2 wip/m2 && git push origin archive/wip-m2`. Then delete `wip/m2` and `port-sound-out` locally and on origin. Leave `brag-video` and `scrub-names` |
| 3 | Deploy: rebuild or upload? | Upload. `test` job ends with `actions/upload-pages-artifact@v3` (path `dist`). New `deploy` job: `needs: test`; `if: github.event_name == 'push' && github.ref == 'refs/heads/master'`; `permissions: {pages: write, id-token: write}`; `environment: {name: github-pages, url: ${{ steps.d.outputs.page_url }}}`; `concurrency: {group: pages, cancel-in-progress: false}`; step `actions/deploy-pages@v4` (id `d`). Delete `pages.yml`. Node 22 (`actions/setup-node` `node-version: 22`) |
| 4 | What is "clips"? | The number of distinct audio files referenced by `audio_index.json`: **7,909**. README's "7,925" is corrected to it |
| 5 | `facts.py` patterns and absent numbers | `tools/facts.py` computes: sounds 43, levels 7, lessons 108, checked lessons 62, practice sessions 46, clips 7,909, audio MB (rounded, from file sizes). Patterns (regex, number group): `README.md`: `(\d+) letter sounds`, `\((\d+) lessons\)`, `([\d,]+) voiced clips`, `([\d,]+) voice clips`, `\((\d+) MB\)|about (\d+) MB`; `index.html`: `(\d+) sounds, (\d+) levels, (\d+) lessons`; `src/ui/landing.js`: every `(\d+) (sounds|lessons|levels)` match. `--check`: each listed pattern must match at least once and every match must equal the fact; **a listed pattern with no match is a failure** naming file and pattern; numbers not listed are not checked |
| 6 | Size gate script and taps | **Extend `tools/size_budget.mjs`** (static, no browser, no taps). Turn on `build.manifest: true` in `vite.config.js`. The `#/play` set = every chunk reachable by static imports from the `index.html` entry, plus the dynamic imports in `src/play.js` lines 33, 35, 65, 75 (`main.js`, `native.js`, `motion.js`, `content.js`) and their static imports, plus their CSS and the fonts those CSS files reference. gzip level 9 per file, summed |
| 7 | Who raises the baseline? | `tools/size_baseline.json` holds `{landing, play}` in bytes. Only a commit whose message starts "size baseline:" and gives the reason may change it. Gate: `play` fails above baseline + 10% or above 650 KB, whichever is lower. M3a puts new data in a separate lazy chunk, so it should not need a raise |
| 8 | Build id into `sw.js` | A small Vite plugin in `vite.config.js` (`closeBundle`) reads `dist/sw.js` and replaces the placeholder `__SG_BUILD__` with `process.env.SG_BUILD_ID` if set, else the first 10 hex of a SHA-1 of `dist/asset-manifest.json` |
| 9 | Old audio in `sg-v1` | On activate: if a cache `sg-v1` exists, copy every entry whose path matches `/audio/`, `/img/` or `/practice/` into `sg-media-1` (in batches of 50), then delete `sg-v1`. Idempotent: if activate stops half way, `sg-v1` is still there and the copy resumes next time |
| 10 | Shared origin | Activate deletes only caches whose name starts with `sg-code-` and is not the current build, plus `sg-v1` after the copy. It never touches names without the `sg-` prefix |
| 11 | Telling the worker a lesson is open | Not needed: **remove `skipWaiting()` and `clients.claim()`**. A new worker waits until every Sound Garden window is closed, then activates on the next launch. Code never changes under an open page. (The page shows nothing about updates.) |
| 12 | `/assets/` in `STATIC`? | Out. New rules: media `/\/(audio|img|practice)\/|\.(ogg|webp|pdf)$/` → `sg-media-1`, cache-first. Code (`/assets/`, fonts, `index.html`, JSON, manifest) → `sg-code-<build>`: hashed `/assets/` and fonts cache-first; `index.html` and JSON network-first with `fetch(r, {cache: 'no-cache'})` raced against a 3.5 s timeout, then cache. The `prefetch` message handler writes to `sg-media-1` |
| 13 | `sync_sounds_v5.py` and overlay references | Keep `tools/sync_sounds_v5.py` (it copies only the isolated-sound clips and is needed for the "v" pick); README says it is the only sync tool and is run by hand. Delete `engine-overlay/` and `tools/sync_engine.py`, and edit: `vite.config.js:10` (drop `engine-overlay/**/*.test.js`), `tools/check_audio_complete.py:78` (drop the overlay scan), `README.md:57` and `:78`, `tools/engine-compat/patch_hatch.py` docstring, `engine/app/src/onboarding.js:43` comment. Add a CI step that fails if `engine-overlay/` exists |
| 14 | Testing "deploy a new build id" | `tests/sw/two-builds.spec.mjs`: build twice with `SG_BUILD_ID=a` and `SG_BUILD_ID=b` into `/tmp/sg-a` and `/tmp/sg-b`; a small Python server serves a folder chosen by a file it re-reads per request; Playwright plays 5 clips on A, closes the page, switches the server to B, opens a new page, reloads once, then turns the network off and plays the same 5 clips |
| r2-5 | Stale notes | `engine/content/audio_needed_l5_7.json` content replaced by `{"note": "rendered; see audio_index.json"}`; comment at `screens/session/kit.js:6` updated; `TODO.md` line "put the site live" removed; `plan/PROGRESS.md` first line "Stale since 2026-10-09; see plan/falou-gauntlet/PLAN-v4.md" |
| r2-6 | Untracked `.ogg` and the dirty tree | Leave the untracked `.ogg` alone. Do not commit the modified `tools/engine-compat/app/shots/*.png`. Stage by path only |
| r2-x | Precache failures | Install counts failed `add()` calls and stores the number under the key `/__sg/precache-failures` in the code cache; `tools/check_offline.py` (changed from `sg-v1` to the two new names) runs in CI on `dist/` and fails if any listed asset is missing |

**Exit test (M1a, pass/fail)**
1. `gh run list --branch master --limit 3 --json conclusion`: 3 successes; the run log shows `check_ph_keys.py`, `check_practice_links.py` and `vitest` ran and passed.
2. A script parses `ci.yml`: `deploy.needs` contains `test`, `deploy.if` requires a push to master; `pages.yml` is gone. Plus one observation: the first green master run deploys.
3. `facts.py --check` exits 0; with "109 lessons" planted in README it exits 1 naming the line; with the `index.html` sentence removed it exits 1 naming the missing pattern.
4. `two-builds.spec.mjs` passes (clips play offline after the switch).
5. With `page.route('**', () => {})` (never fulfils) after one online visit, `#/play` renders within 5 s.
6. A test that writes a 100 KB file into the `content` chunk's output and runs `size_budget.mjs` sees exit 1; untouched, exit 0 and both numbers printed.
7. A test opens a page with a fake `other-site-cache`, activates the new worker: `other-site-cache` still exists; `sg-v1` media entries are in `sg-media-1`; `sg-v1` is gone.
8. `check_offline.py` passes in CI. `engine-overlay/` absent check passes.

### M1b. What people see first

| Item | Exact change | Where |
|---|---|---|
| Wrong pick | `.opt.wrong`, `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops` → grey token (new `--miss-tint` and `--miss` in `tokens.css`, text contrast at least 4.5:1); remove the shake keyframes use at `motion.css:58-59`. **Keep `style.css:312`** (position colour, not a wrong mark). `teacher.wrong` voice kept (it models the answer) | `style.css`, `motion.css`, `tokens.css` |
| L5 to L7 label | "Practice. Read and check yourself." on the lesson list and session start; no clip (L5 to L7 learners read) | `screens/session/index.js`, `levels.js`, landing |
| Share tags | `public/og.png` 1200x630 built by `tools/make_og.py` from the landing hero art; absolute `og:url`, `og:image`, canonical `https://orenda-project.github.io/sound-garden/`; `twitter:card`; `sitemap.xml`. No `robots.txt` (only read at the domain root [memory]) | `index.html`, `public/` |
| QR card + start sheet | `tools/make_print.py` builds `public/print/qr-card.pdf` (A5: QR to `…/sound-garden/#/play`, garden picture, three icons, "Free. No sign-up. Learn to read English.") and `public/print/start.pdf` (A4, 4 picture steps: camera, point, tap Play, tap Install). Black-and-white safe. QR from a pinned Python library at build time only | `tools/`, `public/print/` |
| In-app bar | `src/inapp.js`: if the user agent contains `; wv)`, `FBAN`, `FBAV`, `Instagram`, `Line/` or `MicroMessenger`: a thin bar on landing and `#/play` with an "open outside" icon, "Open in Chrome for sound and saving" and a copy-link button; × hides it (stored under `sg-inapp-hidden`) | `src/inapp.js`, `src/main.js` |
| Older child card | third card "Older child (9+)", child-neutral face from the existing set; creates a Track B profile "Reader N"; no avatar step; calm screen "Let's start reading."; one River label line ("Older child") | `onboarding.js` |
| Grown-up card | unchanged learner door (exists); spoken label changed to "A grown-up who wants to read" | `onboarding.js`, one River line |
| Install | manifest: `id: "./"`, `orientation: "any"`, separate icons for `any` and `maskable`, two screenshots; `src/install.js`: button with download icon, the word "Install" and a spoken label, shown only after `beforeinstallprompt`; on iPhone a picture sheet "Share, then Add to Home Screen" | `public/manifest.webmanifest`, `src/install.js` |
| `check_words.py` | scans `teacher_lines.json`, `ui_lines.json`, `guide.json` and the visible text of 12 named screens (landing, who-is-reading, avatar, lesson 1 first screen, gate, spell, end of lesson, Home A, Home B, grown-up guide, privacy, L5.01) walked by Playwright; allow-list: the guide's quoted advice | `tools/check_words.py` |

**Exit test (M1b, pass/fail):** (1) DOM check on a wrong pick: no shake, grey token, `style.css:312` button unchanged; (2) L5.01 shows the label; (3) script fetches live HTML: absolute `og:image` and `og:url`, image 1200x630 and under 300 KB; (4) three user agents (Chrome: no bar; `; wv)`: bar; `FBAN`: bar); (5) "Older child (9+)" makes a Track B profile with no avatar step and no mascot; (6) manifest passes a schema check; (7) both PDFs are one page; the QR decodes to the play URL (decoded by a library in the test); (8) `check_words.py` passes.
**Person checks (not pass/fail, logged in `docs/devices.md`):** WhatsApp preview from a fresh number; install on the named phone and the Chromebook opens in its own window and runs lesson 1 offline; the bar on one real WhatsApp link.

### M2. Speak and close

- **Turn close** for every row of 3.2 (files listed there).
- **Progress line** on the end-of-lesson screen (`celebrate.js` / `session.js` end): reads the path order from `path.js allSittings` and names the next three lessons with their letters. Track B: "Next: Lesson 4 (m, d) …" in plain text.
- **My turn** (new `engine/app/src/myturn.js`), shown after the blend step and after one story line:
  - Pre-screen first time: existing Sprig listening pose if `buddy.js` has one, else the mic icon; "Sprig would like to hear you. Your voice stays on this phone." "OK" / "Not now".
  - `navigator.permissions.query({name:'microphone'})` first; only `denied` switches to "Say it out loud" (teacher plays, then the two buttons).
  - Stream opened when the screen opens; record on tap (ring, 4 s ceiling); skip the first 150 ms; stop tracks right after; teacher clip then the child's take in one promise chain through `audio.js` (same `current` slot and `halt()`).
  - `NotFoundError`, `NotReadableError`, `SecurityError`, `AbortError`, `OverconstrainedError`, no `MediaRecorder`, no `getUserMedia`, insecure context, the artifact build: "Say it out loud", no error to the child.
  - `audio/webm;codecs=opus`, else `audio/mp4`, else hide.
  - Cleanup: revoke the blob URL, empty chunks, stop tracks on `router.js` `onLeave`, `visibilitychange`, zero-byte `onstop`. Never write the blob to IndexedDB or Cache.
  - Close per 3.2 (praise for listening, not correctness). Event `ev: "self"` kept in memory until M3b exists.

**Exit (pass/fail):** Chromium fake media in three states (granted, denied, no device): every screen reaches its next button; no audio blob in IndexedDB, Cache Storage or the network log; DOM checks for every 3.2 row; progress line names three lessons in order for 5 positions in the path (L1.02, L1.08, L1.14, L2.12, L4.16 where it says "Last lesson of Level 4" instead). **Person checks:** device rows (pre-prompt, record, loud on the speaker, mic indicator off); child uses My turn 3 times in one lesson (yes/no).

### M3a. Skills from the app lexicon

- Source: `engine/content/lexicon.json` + `levels/L*.json` lexicons (2,106 words, `g` and `p`).
- `engine/content/skills.json`: 101 skills `<grapheme>:<sound>` with course sound ids (`gpc.json`, `levels/L*.json g2p`), and a map from options' lower-case Arpabet and IPA to course ids.
- `tools/build_word_skills.py` writes `engine/content/word_skills.json` (word → skill ids in order), imported only by `import()` from `learner.js` so it is its own chunk; prefetched on idle.
- Foils use their `p` only, to name `confusedWith`.
- The 39 story words with no lexicon entry: listed in the build output; not counted, not tappable.
- **Exit:** every distinct target (1,252) and every lexicon story word has a skill list; every id exists in `skills.json`; `tests/word_skills_golden.json` (30 words with expected ids, including `ship`, `cake`, `kick`, `tat`, `queen`, `box`) matches exactly; `c`, `k`, `ck` → sound `k`; `size_budget.mjs` `play` number unchanged.

### M3b-1. Database upgrade and backfill (no hooks)

1. **Capture the fixture first:** on the live site, play L1.02 to L1.05 on a fresh profile, then a Playwright script exports the four v1 stores to `tests/fixtures/db-v1-live.json`. Add a second fixture: one passed sitting with no `at` field.
2. `db.js`: `VERSION = 2`; `onupgradeneeded` branches on `oldVersion` (`< 1` the four v1 stores; `< 2` `events` with indexes `pid` and `[pid, day]`, `skills` with index `pid`). `onblocked` → screen "Please close the other Sound Garden window" with Retry. `onversionchange` → if a sitting is running, finish it, then close the connection, set `dbp = null`, reload; else close, `dbp = null`, reload.
3. Old v1 tabs cannot be changed; they keep working until closed; the new tab waits on the blocked screen.
4. If IndexedDB is not available, events stay in memory and are dropped; lessons never wait on a write.
5. **Backfill, rebuildable:** `rebuildSkills(pid)` clears that profile's `skills` and rebuilds from `progress.sittings` (passed sittings with `new` sounds → skill with zero counts, `taughtDay` = local date of `rec.at`, or null if `at` is missing, `migrated: true`) and from `events` once they exist. It runs once after upgrade in idle time, and again whenever `skills.schema` changes.
6. Roll-up: last 20,000 events per learner; older fold into counters, 500 at a time, idle only.
7. `navigator.storage.persist()` after the first finished lesson.
8. **Rollback story:** the database version never goes down (CI test: the new `db.js` `VERSION` is not lower than the last released one, read from the previous tag). A bad hook is fixed by a **hot-fix deploy**, which reaches a phone only on its next launch after all windows close (M1a has no `skipWaiting`). A bad backfill is fixed by bumping `skills.schema`, which re-runs `rebuildSkills`.

**Exit:** upgrade over `db-v1-live.json`: profiles, progress, cards, stickers, village deep-equal as JSON; skills exist with `migrated: true`; Home shows the same garden. The missing-`at` fixture: no throw, `taughtDay` null. Two pages: the second shows the blocked screen; an old-build page open during upgrade causes no data change. `rebuildSkills` twice gives the same result.

### M3b-2. Hooks: gate, spell, warm

- `gate.js`: `gate()` returns `{judged, correct, attempts, picks: [{w, cell, pos, t}], rt}`; `pos = order.indexOf(res)`; timeouts add `{timeout: true}` with no `w`.
- `spell.js`: `spellWord()` and the letter step return `{…, tries: [{placed: [g…], n, k}], rt}`.
- `warm.js`: returns its pick and position.
- `session.js:103` `record(item, kind, r)`: writes one event per entry in `r.picks` / `r.tries` (or one event when there are none), then the existing Leitner call. Cards gain `born` (local date).
- Event shape:
```
{ id: "<pid>:<t>:<seq>", pid, t, day: <local YYYY-MM-DD>, schema: 3,
  sit, step, item, kind: "real|made-up|letter|heart|sound",
  ev: "tap|tiles|heard|self", first, correct,
  pick: { w, pos, cell } | null,
  layout: { cards, m: {<pos>: m} } | { n, k, r: {<grapheme>: count} },
  confusedWith, at, rt, replays, prior: "p1" }
```
- **Exit:** every `gate-answer`, `spell-word`, `spell-letter`, `warm-pick` mark in the trace maps 1:1 to an event (retries included); timeouts give an event with no pick; 10,000 events median write under 2 ms on the CI laptop (the phone number, under 10 ms, is a person check on the named phone).

### M3b-3. Hooks: the rest

- `screens/l1steps.js` `choice()` returns `{picked: id, pos, tries, rt}`; `l1oral.js` (3 calls), `l1review.js` (2), `l1mastery.js`, `levelcheck.js`, `attack.js`, `check.js`, `blend.js` (2) pass picks or the helper judgement (`ev: "heard"`) into `record`.
- **Exit:** every graded mark (`l1-pick`, and the levelcheck, attack, check, blend, mastery, review marks listed in `tests/graded_marks.json`) maps 1:1 to an event in a full driver run of L1.01 to L1.14 and one sitting each of L2 to L4.

### M3c. Local day, day limit, next-day warm-up

- **Local date first:** one helper `localDay(d = new Date())` (`YYYY-MM-DD` from `getFullYear/getMonth/getDate`) replaces the three UTC sites (`session.js:165`, `onboarding.js:236`, `screens/session/run.js:67`). Stored `prog.days` entries are left as they are: at most one extra or merged day near midnight for past play; the "days practised" count may move by one. No migration.
- **Day limit (both tracks, all levels):** count **distinct new sounds** (course sound ids from `g2p`; spellings of a sound already met count 0; `x` and `qu` count 0) introduced today. A sitting is never split. A sitting that brings new sounds may start only if today's count is 0, or today's count + its new sounds ≤ 2. So Track A meets at most 2 new sounds a day (Sound Out decision 14); a Track B or L2 to L4 sitting that brings 3 or 4 is allowed as the first new-sound sitting of the day and then closes the day. Free play stays open. The adult can lift the limit (setting, behind the sum).
- **Placement interaction (M4):** placed lessons do not count as new sounds.
- **Next-day warm-up:** on the first sitting of a new local day, yesterday's new items (cards with `born` = yesterday) come first, using a different word with the same sound when one exists.
- **Exit:** with Playwright `timezoneId: 'Asia/Karachi'` and a fake clock: play at 23:30 and 00:30 local; day follows the local date; Track A: the third new-sound sitting opens the next local day; Track B L1.02 (3 sounds) opens as the first of a day and closes the day; L2.12 (0 new sounds) is never blocked; warm-up shows yesterday's items first. **Person check:** owner form `docs/playtest-m3.md`, days 2 and 3 warm-ups finished (yes/no).

---

## 6. Direction-depth milestones

Each of these gets its own build spec and its own critic pass when it starts.

### M4. Placement (opt-in) and start check
- **Direction:** "I can read some" on the Who-is-reading screen (all three cards) and in the grown-up area. Stages from `english-reading-course/course/level-0/placement-test.md`: letter-sound grid (hear, tap letter), decoding ladder in 5 tiers with real and made-up words (tiles first, then read-and-pick); oral stages only with a listener (M7). First checkpoint under 90%, never skip a gap. Placed sittings `{passed: true, placed: true, at}`; placed letters become known for spell foils. Before M4 ships, an older child starts at lesson 1.
- **Start check (outcome):** the same fixed 20 words (10 real, 10 made-up, from L1 and L2, in `engine/content/outcome20.json`) by tiles and read-and-pick, stored with the date. Offered to every learner after their third lesson if not placed.
- **Exit:** bank counts at least 8 real and 8 made-up per tier; 20 profiles from a table written from the course's own placement rows by someone other than the builder; random guesser no higher than L1.05 in 50 seeds; non-reader under 3 minutes.
- **Risks:** tap guessing over-places; tiles reduce it.

**What still will not hold a bored 9-year-old (honest):** no videos; no game or competition layer; the day limit stops him on a good day (an adult can lift it); stories are short (70 words on average) and only 55 have an adult text; Level 1 to 2 words are short by nature; pictures are flat and child-like; the landing page is a garden; flowers to water may feel like homework. The progress line (M2) gives him a finish line; placement (M4) removes the weeks of "cat and sat". Nothing else in this plan adds variety.

### M5. Thin grown-up view
- Grown-up door (3.3). Letter cards with three icon counts (ear, tiles, finger) "3 of 4"; a dot for "still growing"; every label speaks; the 20-word start check result. Urdu labels: proposal after native review.
- **Exit:** golden-file test: 10 fixtures in `tests/fixtures/children/*.json` produce exact expected counts; every label has a clip; contrast 4.5:1; banned-word scan. Owner review separate.
- **Owed before:** River budget (about 15 lines).

### M6a. Stories checked, questions
- Extend `tools/check_decodable.py` to `read.A/B` of `levels/` and `lessons/L1.*` (110 stories): graphemes taught by that lesson, and **a heart word before its own lesson is a leak** (catches L2.01 "put", heart word of L2.06). Leaks fixed by a one-word swap (person) or marked "read together". A sound-level check only if grapheme checking proves too weak (known gap: a soft c in "city" passes at grapheme level).
- 220 tap questions (2 per story, 3 word choices, literal, answer in the story), from the L1 app questions and the L2 to L4 questions in `english-reading-course`; River clip per question, loaded per level.
- Read to me: sentence lighting (L1, L2, L4), whole text for L3.
- Off-ramp page: 46 practice texts, then links only [memory, check each link and licence]: StoryWeaver, Bloom Library, Unite for Literacy; "Read them with a grown-up." A handoff, not a path.
- **Exit:** checker flags the L2.01 "put" and planted leaks, 0 flags on the fixed 110; 220 questions each with its answer in its story; offline cold open of a story from each level.

### M6b. Helper
- Steps: (a) sound + one spoken mouth cue (51 cue lines); (b) contrast pair from the child's own `confusedWith`, 4 rounds; (c) build 2 words with tiles, word hidden; (d) read them; (e) optional "Read a story with this sound" (thin sounds: 3 checked sentences each until M10); (f) step back on a later day if (b) or (c) is missed on 2 days (`depends.json`, 101 rows, teacher check). (a) to (d) about 2 minutes [estimate]; no cut-off mid-step.
- **Known limits:** cannot hear and correct the child; no fatigue signal; no unseen-word transfer test (add one unseen word in step d when the lexicon has one); `confusedWith` may be accent (4.5).
- **Exit:** for all 31 L1 sounds steps (a) to (d) build with at least 6 items; `a|i` fixtures get the a/i pair 10 of 10; step (f) fires on the second failing day only. Person check: child finishes one round alone (yes/no).

### M7. Listen with me
- First use: spoken explanation, accent guard (4.5), worked example ("cat" / "cot"), a 3-word practice on known audio. The practice result is shown as "practice done", **not** as a score of the listener.
- Word by word: word big (no picture); ear button (teacher); icon buttons Same (thumbs up), Not the same (curved arrow); then misreading ear buttons (no spelling shown, so print does not steer) plus Something else (question mark). All buttons speak their label the first time. Picture only after judging.
- 10 words: 4 unsure-sound words, 2 recent, 2 well known, 2 made-up. Made-up words and thin sounds use Same / Not the same only (4.4) **until the 667 misreading clips are rendered** (about 4k River characters [estimate]; recommended in the M6 content run).
- Self-correction: "If your child fixes it, tap what they said last." Not checked.
- **Exit:** every word in a 10-word set has its buttons (misreading buttons where voiced, else the two-button form); events carry `confusedWith` only for a picked misreading; accent-list pairs written at quarter weight. Person check: a listener who reads little English finishes 10 words alone.
- **Second rater (S2b):** the owner's listener and a trained reading teacher judge the same consented recordings of the owner's children; agreement on vowels and accent pairs reported.

### M8. One-phone classroom
- "I teach a class" in the grown-up area; N children "Child 1..N" with numbered avatars (the teacher can type a short nickname per child, kept on the phone); switch grid 4 per row; whole-class mode; 3-word daily check per child (Listen with me); printable counts page (print CSS). Classroom noise: the daily check is one child at a time beside the teacher.
- **Exit:** 45 fixtures; switch under 2 s (driver); PDF one page. Person check: one timed real run (approvals in section 8 if it is a Taleemabad class).

### M9. Full report and 4-week check
- Plain reasons from `confusedWith` and position; "may be remembering words"; step-back note; "taps looked patterned"; next step (Advance / Practise / Re-teach); share (text, local QR, one A4) through the grown-up door.
- **4-week check:** 28 days after the start check, the adult is offered the same 20 words; the report shows "then 6 of 20, now 14 of 20", real and made-up apart, and says plainly: "This shows change, not what caused it."
- **Exit:** golden files for 10 fixtures; PDF one page; banned-word scan.

### M10. Stories for thin sounds
- v, y, z, zz, qu, ff first: 2 each (12), Claude Haiku 4.5 from the allowed word list, extended checker, full human read (`stories/review-log.json`), River after the read, one picture each (FLUX.2 klein + style LoRA, human pick). Then other sounds with fewer than 2 stories.
- **Exit:** every thin sound has 2 stories passing checker and human read.

### M11. Pattern pages (a bet)
- Prerendered `sounds/<pattern>/index.html`; app stays on `#/play`; not precached; outside the size gate; an offline miss gets a small "You are offline" page.
- **Exit:** Playwright crawl, 0 failed requests at every depth.

### M12a. Listening witness (Whistle, both tiers)
- Whistle's 16.9 MB file **lives in the repo** (under the 100 MB file limit), served from our own origin, so no outside host is needed. Opt-in by an adult; size shown before download; kept in its own cache `sg-model-whistle` (deletable by the adult); excluded from the size gate. English reading only. Keyword-biased to the target, its foils and the M7 misreadings. A confident match adds a quiet star ("I heard you") and a small heard-like update; anything else shows nothing. **Never marks wrong.** Later idea only: word timestamps could light words as the child reads.
- **Hosting limit:** GitHub Pages cannot send cross-origin isolation headers, so `crossOriginIsolated` is false and WASM runs **single-threaded** (the `coi-serviceworker` workaround would fight our own service worker, so it is not used).
- **Spikes:** W0, then S7 to S10 (section 9).
- **Exit:** W0 and S7 to S10 pass on that device; 0 negative messages in any code path (test).

### M12b. Local language model (big screen only)
- Chromebooks and laptops only, opt-in, offline after one download. Jobs: choose and explain helper pieces; talk with the adult. Any text a child will read passes a JS port of the extended checker on the device first, else a pre-built piece is used. Never judges speech.
- **Hosting limits (honest):** a model of hundreds of MB cannot live in the repo (100 MB file limit); fetching it from another host is a call to another site, which breaks `check_finch.py` and today's worker rule (`u.origin !== location.origin` → ignored), and must be said on the privacy page; storage quota is shared with every other Orenda-Project Pages site. See question 6.
- Store in its own cache `sg-model-llm`, streamed in (never one `arrayBuffer()`), deletable by the adult.
- **Spikes:** BS1 to BS6 (section 9).

---

## 7. How we will know a new student arrived

| Likely | Bet | We can see | We cannot see |
|---|---|---|---|
| QR cards handed out by people the owner knows | pattern pages | Search Console clicks (once verified) | visits from QR, WhatsApp, direct links |
| one-phone classroom (M8), if a teacher finds it | share previews; install prompt (keeps learners) | what people tell us; classroom use he sees | learner numbers, returns, installs, anything per child |

No analytics, by promise. No learner numbers are claimed. The 4-week check (M9) is per child, on the device, for the adult only.

---

## 8. Model table

| Job | Tier | Primary | Fallback | Runs where | Learner download | Licence | Spike first |
|---|---|---|---|---|---|---|---|
| Learner model | phone | BKT per sound, guesses by 4.2 (random-guess assumption) | counters | browser | under 5 KB [target] | own | S2 |
| Skills of a word | phone | app lexicon `g`/`p` | none | build + lazy chunk | 20 to 40 KB gzip [estimate] | own | M3a |
| Decodability check | build; big screen device | extended `check_decodable.py`; JS port (M12b) | human read | build; device | 0 / small | own | S3, BS6 |
| Story writing (thin sounds) | build | Claude Haiku 4.5, then Sonnet | Qwen3 14B to 32B with logit masking (spark) | build | 0 | commercial API; Qwen3 Apache-2.0 [memory] | S4 |
| Teacher voice (new clips) | build | ElevenLabs River `eleven_v4` | proposal: Kokoro af_river (4,803 keys already) or Qwen3-TTS, owner blind listen first | build | 2 to 15 KB per clip | ElevenLabs terms **unchecked** | S5 (optional) |
| Isolated sounds | phone | 43 human-picked clips | none | static | existing | as made | none |
| Clip QA | build | Whisper two-stage + signal gates | wav2vec2-xlsr | build | 0 | MIT [memory]; Apache-2.0 [report 05] | none; ear is final |
| Pictures | build | FLUX.2 klein 4B + style LoRA | SDXL + LoRA | spark / GTX 1070 | WebP 10 to 15 KB | Apache-2.0 [search]; OpenRAIL [search] | S6 |
| Urdu labels | build | Claude draft + native review | NLLB-200 draft | build | small | NLLB-200 [memory: CC-BY-NC, check] | S12 |
| Read-aloud judge | phone | a person (M7) | self-tap (not counted) | phone | 0 | n/a | S2, S2b |
| Listening witness | **both** (phone only if S7 to S10 pass on the named phone) | Cactus Whistle, in repo | Vosk small, closed grammar | browser WASM, single-thread on Pages | 16.9 MB [verified] | Apache-2.0 weights and engine [verified]; Vosk Apache-2.0 [memory] | W0, S7 to S10 |
| Local language model | **big screen** | Chrome built-in (Chromebook Plus, desktop) | small open model (SmolLM2-360M, Qwen2.5-0.5B, Gemma 3 270M [memory, sizes unverified]) via WebGPU, WASM fallback | Chromebook/laptop, opt-in | built-in: managed by Chrome (22 GB free); open: under 400 MB [target], from a named host (question 6) | built-in: Google terms [unverified]; open: each model card (BS4) | BS1 to BS6 |
| Live phoneme diagnosis, Web Speech API | none | — | — | — | — | — | refused |

---

## 9. Spikes in run order

| # | Spike | Pass | If it fails | Needs |
|---|---|---|---|---|
| **BS3 (start first, it takes 7 days)** | storage: `persist()` in a tab and in the installed window; `estimate()` measured (shared origin); a 100 MB test file still present after 7 days and 3 restarts | granted in the installed window; quota at least 2x the candidate model; file present | M12b dropped | Chromebook |
| **W0** | Whistle's blog demo on the Chromebook and a cheap Android; record `crossOriginIsolated` on the demo; then the same model in a 30-line test page on our Pages site (single-thread for sure); an adult reads 20 course words (10 L1, 5 L2, 5 made-up); a child too if the owner agrees (information only) | demo loads in under 10 s on the Android; on our page, single-thread, a 3-second clip is transcribed in at most 2 s on the Chromebook and at most 4 s on the Android; at least 16 of 20 adult reads give the target; no tab reload | no Whistle on that device; try Vosk | both devices, 30 min |
| S0 | named phone baseline: `#/play` offline, cold start, one sitting | usable in under 6 s on 3G after first visit [target]; 0 crashes in 10 sittings | split the content chunk per level before M3b | phone |
| BS1 | Chrome built-in: `LanguageModel.availability()` from a normal page on the Chromebook | available or downloadable | expected on non-Plus; use BS2 | Chromebook |
| BS2 | small open model, single-thread WASM and WebGPU; memory by ChromeOS Task Manager (Shift+Esc), peak of the tab row; speed = time to 64 generated tokens | download at most 400 MB; cached load at most 30 s; peak at most 1.5 GB; at least 5 tokens/s; 0 crashes in 10 runs | no language-model job | Chromebook |
| BS4 | licence on each model card, with URL and date | allows free public use | candidate dropped | none |
| S1 | event writes on the phone | median under 10 ms; 10k events under 5 MB | batch writes | S0 |
| S2 | replay on real logs after the M3c playtest and after M7: frozen priors; compare "still growing" with the owner's own list (written first), heard marks and tiles; count how often position bias at 60% accuracy or more occurs | at least 2 of the top 3 in the owner's list or heard marks; 0 sounds "still growing" that the child got right on 2 later days by tiles or heard | counters only; retune guesses, slips, guard threshold | logs exported to the owner's machine, never uploaded |
| S2b | second rater: owner's listener vs a trained reading teacher on the same consented recordings | agreement at least 80% on whole words; vowel and accent-pair agreement reported | heard weight cut to tap level | consent; a teacher |
| S3 | extended checker | flags L2.01 "put" and planted leaks; 0 false flags after fixes | fix rule | none |
| S4 | story yield for 6 thin sounds | at least 60% pass in 3 repair rounds | masked Qwen | API key |
| S5 | blind listen (optional) | owner cannot tell or prefers | River only | owner |
| S6 | picture LoRA | 80% no retry on 30 prompts; style 4 of 5 | SDXL | spark |
| S7 to S10 | witness with children: accept at least 90% of correct reads, false accept at most 10% (a person as truth); silence at most 2 of 100; misreading list cuts false accepts at least 30% | as stated | no witness | consent, kept off the repo |
| BS6 | on-device checker agrees with the Python checker on 20 generated sentences | 100% | no generated child text | BS2 |
| S11 | phoneme-level truth | precision 85% (expected fail) | confirms refusal | S7 data |
| S12 | Urdu label review | 95% approved | more rounds | native reviewer |

---

## 10. Needs approval (Taleemabad, Rumi, teachers, Balochistan)

| Item | Who | Never |
|---|---|---|
| Rumi link, class code through Rumi, Rumi `reading-assessment` hint | owning Rumi team + Kamal's fresh go | |
| Winter School lesson plans or placement items | WSP programme owner | |
| Our stories for WSP rung 6 | WSP programme owner | |
| M8 or QR cards in a Taleemabad class or programme | programme owner + safeguarding contact | as a usage push |
| Any message to a teacher | Kamal's fresh go; pull only | reminders, rankings, supervisor feeds |
| Class counts to any organisation | Kamal + programme owner; cells under 10 "<10" | per-child data |
| Winter School letter order | a question for its owner | changing our order |

---

## 11. What we will not do

| Not doing | Why |
|---|---|
| Paywall, ads, accounts, login, age question | free, no-login promise |
| Red, shake, "wrong" to a child | false "wrong" teaches the wrong lesson |
| Speech as a gate; any machine marking speech wrong | no child-speech evidence |
| A picture next to an unread word | the child would guess from the picture |
| Storing or sending a recording | voice stays on the device |
| A language model on the phone tier | size, RAM, WebGPU on cheap Android unproven |
| A model's text shown to a child without the checker | LLMs break spelling rules |
| New art | lead ruling; existing art only |
| Streak loss, guilt reminders, usage pushes | never loss-framed; never push teachers |
| Non-River voice for new clips without the owner's blind listen | his ear is final |
| Moving the app off `#/play`; 404 redirects | not indexed; installed apps use the hash |
| Analytics | privacy promise |
| `coi-serviceworker` | conflicts with our worker; needs a reload |
| Re-syncing from Sound Out | forked; only `sync_sounds_v5.py` kept, run by hand |

---

## 12. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone and which Chromebook are the test devices? | The cheapest Android in the house and your Chromebook; fill `docs/test-phone.md` and `docs/test-chromebook.md`. |
| 2 | Can your children play 3 days in a row after M3c, and who listens (including one person who reads little English, and later a reading teacher for S2b)? | Yes, 10 to 15 minutes a day; a sibling or parent; one teacher you know for one hour of S2b. |
| 3 | River budget, needed before M5: about 22k characters (labels, 51 cues, 220 questions, 18 sentences) plus about 4k for the 667 misreading clips? | Yes to both. At the rate in Sound Out decision 65 ($0.10 to $0.30 per 1k characters, unverified) about $3 to $8. |
| 4 | Do spellings of a sound already met (k, ck after c; ff, ll; x, qu) count as new for the day limit? | No; only new sounds count. Track A then meets at most 2 new sounds a day; a Track B sitting with 3 or 4 is allowed as the first of the day. |
| 5 | May playtest logs and consented recordings of your children be kept on your machine for S2, S2b and S7 to S10, then deleted? | Yes; never in the repo or on any server. |
| 6 | Where may the big-screen language model be downloaded from (Pages cannot hold it, and Pages cannot turn on multi-threading)? | One named host only: an Orenda-Project model repository on Hugging Face, fetched only after the adult taps "Download the helper", named on the privacy page, with one named exception in `check_finch.py`. Whistle stays in our repo. Moving the tier off Pages is the fallback if the host route fails BS2 or the privacy review. |

Not a question, but owed: the Winter School owner on letter order and our stories (ask; build nothing until they answer).

---

## 13. Rough size (builder-sessions)

| Milestone | Size |
|---|---|
| M1a | 3 |
| M1b | 3 |
| M2 | 5 |
| M3a | 1 |
| M3b-1 | 3 |
| M3b-2 | 2 |
| M3b-3 | 2 |
| M3c | 1 |
| M4 | 4 |
| M5 | 2 to 3 |
| M6a | 4 |
| M6b | 5 |
| M7 | 4 |
| M8 | 3 |
| M9 | 2 |
| M10 | 3 |
| M11 | 3 |
| Phone spikes | 4 |
| **Phone tier** | **about 55** |
| Big-screen spikes (BS1 to BS6, W0) | 3 |
| M12a | 3 |
| M12b | 5 to 7 |
| **With big-screen tier** | **about 66** |

Owner time is on top; the 3-day playtest and BS3's 7 days stretch the calendar.

---

## 14. Disagreements

With the critics:
1. **`.record(` call sites.** Build critic r3 says 17 in 11 files; its own list and my grep both give **15 in 11 files**. The plan uses 15 and names each.
2. **"The grown-up card has no route for a learner"** (loop critic r3, person 4). The existing "A grown-up" card already creates a learner profile and a calm adult screen ("Welcome. Let's start with the first sound.") [checked `onboarding.js`]. v4 keeps it as the adult door and changes only its spoken label; no new track is needed.
3. **L2.12 and the day limit** (build critic r3 §7.1). Its 9 new spellings are doubled consonants of sounds already met, so counting by sound it brings 0 new sounds [checked]. The real multi-sound sittings are L2.05, L2.11, L3.03, L4.04, L4.07, L4.11 and Track B's L1 sittings; the rule handles them.
4. **Kill switch as a fetched flag** (build critic r3 §4). I did not adopt `public/flags.json`: it adds a network read at every start for a rare case, and the lead asked to call the switch what it is, a hot-fix deploy. A bad backfill is fixable without it (`rebuildSkills`).

With the lead:
5. **Accent list "to be made with a native speaker, not invented."** I start from the course's own Urdu-speaker notes (th, v/w, short vowels, cluster vowels), which are sourced, not invented, and mark them as needing the native speaker's confirmation. Until then those pairs are quarter weight. Starting from nothing would leave every heard mark unguarded.
6. **"The first tap is a sound."** I dropped that line: the first taps are Play and "Who is reading?" (a picture question). The summary now says so.
