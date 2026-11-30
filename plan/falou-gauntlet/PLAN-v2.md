# Sound Garden: next phase plan (v2)

Date: 2026-11-30. This plan stands alone. v1 is kept unchanged beside it.
Inputs: reports 01 to 05, PLAN-v1, the three round-1 critics (`critic-r1-loop.md`, `critic-r1-diagnosis.md`, `critic-r1-build.md`), the lead's rulings, and my own checks of the code (marked **[checked]**). A figure nobody has verified is marked **[unverified]**.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns."

---

## What changed since v1, and which critic caused it

| Change | Caused by |
|---|---|
| New "Listen with me": a person holds the phone and marks the words the child reads wrong. It is the strongest evidence in the record. | Diagnosis critic (no spoken channel; lost to Amira) |
| New "build the word" tile evidence (re-uses the existing Spell tile tray); near-zero guess rate | Diagnosis critic (taps are guessable); loop critic (no challenge for a 9-year-old) |
| Learner model fixed: guess rate per item from its real options, floor of 5 tries with no bypass, two different days before "still growing", three evidence types kept apart, real and made-up apart | Diagnosis critic (wrong calls 3a, 3b) |
| Simulation spike replaced by a replay on real answer logs from the first playtests | Diagnosis critic (circular test) |
| New section: what tap-only diagnosis cannot know | Diagnosis critic |
| Helper now teaches in six steps (sound + cue, contrast pair, build, read, story, step back) with every screen named | Diagnosis critic (helper "mostly more of the same question") |
| Every turn closes on screen; "my turn" moves into the default loop; five vague screens specified; wrong-pick styling softened | Loop critic (loop does not close; five vague spots) |
| Mic flows for denied, no mic, no MediaRecorder, WhatsApp in-app browser | Build critic §6 |
| Older learner (9+) or "I can read some" routed to the existing grown-up look (no new art) | Loop critic (A loses for the bored 9-year-old) |
| Icons and spoken labels on Home and the report for an adult who reads little English | Loop critic (mother cannot read labels) |
| The 111 existing stories are indexed and checked first; tap questions on meaning added; honest off-ramp after Level 4; generated stories only for thin sounds, later | Diagnosis critic (story path breaks at L2, no off-ramp, no comprehension) |
| New first work in the weakness milestone: one skill-id scheme and full word coverage (1,327 foils and ~579 words with no sound alignment) | Build critic §1, §3, correction 1 |
| IndexedDB upgrade written step by step, with backfill and a test that an existing child's garden survives | Build critic §3, correction 3 |
| New-sound cap rewritten so it does not break any lesson | Build critic §3 |
| URL scheme decided: app stays on `#/play`; content pages are real prerendered files; no 404.html trick | Build critic §5, correction 4 |
| CI cause named (Playwright not installed for checkers that import it), to be confirmed | Build critic §9, correction 2 |
| `#/play` first-load gate in CI; service-worker cache versioned; stories cached offline | Build critic §4, correction 8 |
| Sound-level checker specified (taught-pair table, heart lists, schwa, aligner fallback); proof data replaced | Build critic §7, corrections 5 and 6 |
| Order changed: weakness record, thin grown-up view, helper, Listen with me + my turn, one-phone classroom, placement, full report, generated stories, pattern pages last | Build critic §8; loop critic (teacher route too late); lead ruling 10 |
| Growth split: under-an-hour share fixes first; classroom route early; pattern pages last and called a low-confidence bet; honest note on what we can and cannot count | Loop critic (growth items bring no student); lead ruling 10 |
| Claims beyond the evidence removed or softened (table in section 2) | Diagnosis critic §7 |
| v1's five disagreements accepted by the lead and folded in (Kokoro hybrid facts, real fork base, opt-in placement, early share fixes, made-up words already in checks) | Lead |

---

## 0. One-page summary

**What the learner will feel**
- The first tap is a sound. No questions, no sign-up, no paywall, ever.
- Every turn ends with something warm on screen: the word's sounds light up and play, a leaf grows on the lesson's plant, Sprig (child look) or a calm tick (older look) reacts. A wrong pick no longer turns red and shakes; it fades and the word is shown sound by sound.
- The child speaks from the first lesson. "My turn" (record, hear yourself next to the teacher, "I said it right") is part of the normal loop, not an extra.
- Building words from letter tiles happens in every lesson. It is hard to guess, so a bored 9-year-old gets a real challenge.
- A 9+ learner or anyone who taps "I can read some" gets the plainer grown-up look: no mascot, fewer and longer sittings, the adult version of each story where one exists.
- Shaky sounds come back as "flowers to water": hear the sound with one cue, tell two close words apart, build them, read them, read a short story, and if that still does not land, go back one step.

**What the grown-up will see**
- Icons with spoken labels on Home and on the report (tap and hold to hear). No jargon on any screen.
- "Listen with me": once a day, one minute, the adult holds the phone while the child reads 10 words or a short text. The adult taps the words read wrong. A listener who reads little English taps the ear to hear the teacher say the word and compares.
- A report by sound, with three kinds of evidence shown apart: "heard by you", "built with tiles", "tapped". "Still growing" appears only after 5 tries on two different days.
- Share only when the adult presses it (text, QR, or printed page). Nothing leaves the phone by itself.

**What we build, in order** (sizes in section 9)

| # | Milestone | Exit in one line |
|---|---|---|
| M1 | Truth, hygiene, first fixes | CI green with the named steps; one fact script; L5 to L7 labelled practice; share preview works; older-learner route; WhatsApp browser handled. Does not wait for the test phone. |
| M2 | Weakness record | 2a: one skill-id scheme covering every word the app shows. 2b: every answer saved with its evidence type; safe database upgrade; next-day retrieval; new-sound rule |
| M3 | Thin grown-up view | Counts by sound, three evidence types apart, icons and spoken labels |
| M4 | Helper (teaching) + stories in | Six-step helper for every L1 sound; 111 existing stories checked, indexed by sound, with tap questions; off-ramp after L4 |
| M5 | Listen with me + My turn | Person-heard evidence in the record; "my turn" in the default loop; every turn closes; full mic flows |
| M6 | One-phone classroom | Many children on one phone, fast switch, printable page, Listen with me as the teacher's daily check |
| M7 | Placement (opt-in) | "I can read some" places at the first point under 90% |
| M8 | Full report | Plain reasons, next step, printable sheet, share |
| M9 | Generated stories for thin sounds | Checked pipeline fills the sounds with too few stories |
| M10 | Pattern pages (low-confidence bet) | Real prerendered pages per pattern |
| later | Machine listening as a silent witness | Only after phone spikes pass |

**Gate on every milestone from M2 on:** a real child uses the build on the named test phone before it is called done (section 1.4).

---

## 1. Ground truth

### 1.1 Facts checked in the code (used by this plan)

| Fact | Evidence |
|---|---|
| The record has no per-sound weakness. Cards hold `box`, `wrongRun`, `due` per item; the foil type picked goes only to an in-memory trace | [checked] `scheduler.js` (15 lines), `gate.js:138`, `audio.js:11` |
| Database upgrade handler creates all four stores with no version branch, so a v2 open over v1 would throw | [checked] `engine/app/src/db.js` lines 7 to 15 |
| **The 111 decodable stories are already in Sound Garden**, under `read.A` / `read.B`: L1 in `engine/content/lessons/L1.*.json` (23), L2 to L4 in `engine/content/levels/L2-4.json` (26, 34, 28). 7,416 words; child texts average 65 words (max 134); 55 have a different adult text. The build critic's "no stories key" looked for the wrong key. | [checked] script count |
| Story questions: only 36 strings in the app (L1, 3 per story, open and oral, ungraded). L2 to L4 questions exist only in the course markdown | [checked] `lessons/L1.08.json` `read.questions`; `course/level-2/lessons/L2.03*.md` |
| At least one existing story has a sound leak: L2.01 "Mom can put cash" (`put` = u as in "book") | [checked] `levels/L2.json` |
| Spell already builds a word from a tile tray, foils only from letters met, and records `spell:<word>` | [checked] `screens/spell.js` |
| A grown-up "I'll listen" mode exists, on blend only: buttons "Said it right" / "Not yet", recorded as `mode: 'helper'` | [checked] `screens/blend.js:47-56` |
| A wrong pick today turns red ("oops" tint, dark red edge) and shakes | [checked] `style.css:106`, `motion.css:58-59` |
| After the 1st miss the gate says "Let's look again, sound by sound" and plays the sounds then the word; after the 2nd miss it says "We will practise this one again later" | [checked] `gate.js:140-160` |
| Garden plants "never wilt, sleep or go away. The garden only grows." | [checked] `garden-scene.js:5` |
| Home buttons already carry spoken labels (`data-say`) | [checked] `home.js:108,132` |
| Grown-up track B: no mascot, 168 sittings vs 285 for track A (teaching sittings merged), adult story text where it differs, "Print practice" link per lesson, "Words to remember" list | [checked] `content.js:39-41`, `screens/read.js:11`, `home.js:114-160`, script count |
| New sounds per Level 1 lesson (by letter): L1.02 3, L1.03 3, L1.04 2, L1.05 2, L1.06 3 (c, k, ck), L1.07 2, L1.08 2, L1.09 3, L1.11 3, L1.12 4 (x, y, z, qu) | [checked] `appSittings.A[].new` |
| Lexicon coverage: of 1,252 option targets 6 are missing from `lexicon_full`; of 2,256 foils 1,327 are missing; 579 entries have no sound alignment (all made-up words and some real ones). Every option target and foil carries its own sounds (`p`, lower-case Arpabet) | [checked] script on `sound-out/content/lexicon_full.json` and `engine/content/options*.json` |
| Four sound vocabularies: Arpabet in `align`, IPA, course ids in `gpc.json` (31, L1 only), lower-case Arpabet in `options.json`; L2 to L4 sounds in `levels/L*.json` `g2p` | [checked] |
| CI step that fails first: `check_ph_keys.py`. Its first import is `engine_compat`, which imports `playwright`. `ci.yml` never installs Playwright for Python | [checked] `ci.yml`, `tools/engine-compat/tools/engine_compat.py`. The failing log line itself was not visible, so the cause is **likely, not proven** |
| Size gate measures the landing page only, limit 300 KB gzip | [checked] `tools/size_budget.mjs` |
| On the last local build (`dist/`, 2026-10-14) the `#/play` route loads a 355 KB gzip content chunk plus an 87 KB gzip main chunk | [checked on that build; rebuild to confirm on master] |
| Service worker: cache name hard-coded `sg-v1`; cache-first only for `audio/img/practice/assets` and font/webp/ogg/pdf; no rule for story JSON | [checked] `public/sw.js:5,20` |
| `vite.config.js` `base: './'`; manifest `start_url: ./#/play`, `scope: ./` | [checked] |

### 1.2 Kokoro and River (accepted from v1)

The owner rejected Kokoro for all audio on 2026-10-06 (decision 18), then chose a hybrid on 2026-10-10 (decision 30) because the ElevenLabs quota was nearly spent: Kokoro "af_river" for easy L2 to L7 clips. **4,803 of 9,105 clip keys in Sound Garden are Kokoro** (about 300 minutes). Rule in this plan: new clips are River; any other voice for new clips needs the owner's blind listen first; the all-River cost is shown beside it (question 3).

### 1.3 Fork base (accepted from v1)

`engine/VERSION` says `3283e35`, but the engine and audio were synced from Sound Out `88e82d30` on 2026-10-14 and the v5 sounds on 2026-10-16. 66 entries differ between the two engines today. Sound Garden is forked; Sound Out fixes are cherry-picked by hand, no sync promise.

### 1.4 Owed by the owner

| Owed | Why | Needed before |
|---|---|---|
| Name the test phone (make, model, RAM, Android, Chrome version) in `docs/test-phone.md` | every speed and memory number | M2 done (M1 does not wait) |
| Playtest: his children, **3 days in a row** for M2 (the next-day check runs on days 2 and 3), then 1 to 2 sessions each for M4, M5, M6 | no child has used the app | each milestone from M2 |
| One listener who reads little English tries "Listen with me" once | the design is for that person | M5 done |
| Voice budget for River (new clips) and a ceiling | helper hint lines, new made-up words, tap-question prompts | M4 content run |
| 20 minutes on a blind listen page, only if a non-River voice is proposed | owner's ear is final for audio | before any non-River new clip |
| Pick the "v" sound; listen to the 65-clip sample | open since 2026-10-14 | M1 |
| Read ElevenLabs commercial terms for shipped clips | never checked | M4 |
| About 40 minutes: mark a list of 200 words "a child can sound this out at Level 1 / Level 2" | proof data for the sound-level checker | M4 |
| About 30 minutes: confirm the taught-pair table (which letter makes which sound, by lesson) | the checker is only as right as this table | M4 |

---

## 2. Bars, and claims softened

| Bar | What we take | What we refuse |
|---|---|---|
| **Falou** (loop and feel) | speak from minute one; short turns; one situation per lesson; a clear close on every turn | paywalls, a forced speech pass, streak loss, long onboarding, a big download |
| **Amira Learning** (diagnosis) | a person (or later a machine) hears the child read and the errors feed targeted practice | machine judging of child speech, which we cannot check on cheap phones |
| **Google Read Along** (help) | free, offline on Android, read-aloud practice with help on the word | any cloud audio |
| **Teach Your Monster** (cheapest remediation) | missed sounds come back more often in later games (confirmed on its page) | nothing |

**Claims from v1 removed or softened (diagnosis critic §7)**

| v1 said | v2 says |
|---|---|
| Amira has "error classes tied to small targeted fixes" | Amira's page names error categories and claims 90+ scaffolds but does not define them or say how one is picked |
| Amira does "live speech scoring of each miscue" | Amira's page says it captures error types while the child reads aloud; how is not public |
| "Falou users complain they cannot drill only the misses" | One user review (JustUseApp) says this |
| Teach Your Monster has a strongest/weakest view for the adult | Not confirmed on the page the critic fetched; dropped |
| "Better for trust (no false wrong)" and other "Better" ticks | Kept only as "our aim"; not shown yet |
| "No open model reliably judges young South Asian child speech (PEDBench)" | Report 05 cites a 2026 benchmark (PEDBench) that says models do not reliably detect phonetic errors; not re-checked by us |
| Read Along is offline | Offline is confirmed for the Android app only |
| Guess rate 0.25 for every tap | Guess rate is per item and per sound (section 4.2) |
| S2 simulation proves the model | Removed; replaced by replay on real logs (S2) |

### Falou mechanic, our version, honestly

| Falou mechanic | Our version | Better or worse |
|---|---|---|
| Speak in the first minute | Say the sound in lesson 1; "my turn" recording in the normal loop from M5 | Same feel; worse on "it heard you", because only a person judges |
| Speech scored, must pass | Listen with me (a person judges); "I said it right" otherwise; never a gate | Worse when the child is alone; better when a person is there |
| Pass or fail closes each turn | Every turn closes with sounds lit, the word played, a leaf added; no red | Aim: same pace, no fail screen. Not yet tested with a child |
| Situation per lesson | The 111 stories already have small situations (shop, bus, school); helper stories add more | Same, once indexed |
| Words you missed | "Flowers to water", one tap to a six-step helper | Aim: better (it teaches, not only repeats). Not yet tested |
| Spaced review | Leitner boxes (have) + next-day retrieval | Same |
| Streak | Garden that only grows | Better for children |
| Situations for adults (airport, work) | Adult story texts for 55 of 111 stories (work, bus, shop) in the grown-up look | Worse in range; better in reading level |
| AI tutor | none | Worse on open talk; better on safety and offline |
| 160 to 290 MB app | first page about 97 KB; play route about 440 KB gzip today [checked on 10-14 build] | Better |

---

## 3. The screens (five vague spots, now specified)

| Spot | What is on screen | Uses | Milestone |
|---|---|---|---|
| **End of every turn** | Right pick: the card turns green, the word's letters light one by one with their sounds, then the word plays (existing `repairSay` path re-used for right answers too, short form). Wrong pick: the picked card fades to grey (no red, no shake); "Let's look again, sound by sound" (existing clip `ui:gateRepair`) and the sounds light and play. Second miss: the right card glows, the word plays once with its sounds lit, then "We'll meet this one again" (existing `ui:gateReview`) and the next item comes. A leaf is added to today's plant after every turn, right or wrong. | `gate.js`, `style.css`, `motion.css`, existing clips | M5 (loop pass); the no-red change in M1 |
| **End of a lesson** | The existing celebration (sticker, seed to bloom, days practised) plus a row of word cards: every word read in this lesson, each plays when tapped. Track B: a calm tick and the count "12 words read". | `celebrate.js`, `celebrate-plus.js`, `session.js` | M5 |
| **Flowers to water (Home)** | Under the garden, a strip of up to 3 flowers with a drooping head (not wilted, not sad), each labelled with its letter. Tap: the helper starts. Done: the flower stands up and a bee lands for 1 second. The strip is hidden when empty. Track B: a plain list "Sounds to practise: a, i" with a play icon each. | new `helper.js`; existing garden art set (`src/art/art.js`); no new art beyond a head angle | M4 |
| **A skipped day** | Nothing changes. The garden is as it was. Home says "Welcome back" (existing behaviour). No count of missed days anywhere. | `garden-scene.js` (no change) | none |
| **Tap a word in a story** | The word's letters light one by one with their sounds, then the whole word plays (River or the existing clip). No picture and no meaning shown before the word is read (settled rule: picture only after decoding). "Read to me" = the whole story played clip by clip with each word lit as it plays. | `readtext.js`, `screens/read.js`, existing `w:` and `read:` clips | M4 (story player check) |
| **New-sound rule reached** | A small sun picture with a closed garden gate and Sprig asleep beside it; spoken: "That's our new sounds for today. Let's play with the ones you know." Big buttons below: Stories, Water flowers, Sound it out. | new short clip (River); existing icons | M2 |
| **Made-up words, to a child** | Shown as "alien words" with the existing alien framing from blend lists; one spoken line the first time: "This is an alien word. It isn't a real word. Just sound it out." | existing alien framing; one new River line | M2 (check wording) |

Banned on any screen (test in M1, extended each milestone): BKT, Leitner, grapheme, phoneme, CVC, foil, pseudo, Arpabet, pL, witness, weak, fail, wrong, poor, behind.

---

## 4. Evidence and the learner model

### 4.1 Three kinds of evidence, kept apart

| Type | Where it comes from | How sure | Guess | Slip |
|---|---|---|---|---|
| **Heard by a person** (`heard`) | Listen with me; the existing "I'll listen" helper on blend | strongest | 0.05 [assumed, tune on replay] | 0.10 [assumed] |
| **Built with tiles** (`tiles`) | Spell tray (existing), helper build step | strong | per item: 1 / (number of tile orders that make a legal word from the tray), about 0.02 for a 3-letter word from 5 tiles [estimate] | 0.10 [assumed] |
| **Tapped** (`tap`) | 2x2 read-and-pick gate, letter pick, placement | weak | per item and per sound (4.2) | 0.10 [assumed] |
| Self-marked (`self`) | "I said it right" in My turn | not used for "knows it"; shown only as effort | n/a | n/a |

The adult sees the three types apart (M3). They are never merged into one number on screen.

### 4.2 Guess rate from the real options

- Each 2x2 item is {target, change at position P1, change at position P2, change at both}. For the sound at P1, a child who hears P2 right is left with two cards: guess 0.5. For the sound at P2, the same: 0.5. A 3-option chain: 0.5 for the changed sound. A pictured set and a spoken set use the same rule.
- **A sound that no foil changes gets no tap evidence from that item.** Example: in {cat, bat, cut, but} the final /t/ is never tested.
- Letter pick from 4: 0.25 for that letter-sound.

### 4.3 Rules (no bypass)

1. A sound is called "still growing" only with **at least 5 judged tries AND tries on at least 2 different days AND** (BKT below 0.6 OR a person heard it read wrong on 2 different days). No OR rule skips the floor.
2. "Knows it" needs a next-day pass (heard, tiles, or tap) after the day the sound was taught.
3. Real words and made-up words are counted apart. "Made-up low, real fine" is shown as "may be remembering words; check with alien words" to the adult.
4. A word answer updates the sound at the changed position fully (tap) or every sound in the word (tiles, heard); other sounds get no update from a tap.
5. Priors are fixed (not fit per child) and versioned; `pL` is stored with the prior version.
6. Counters (tries, right, by type, by day) are always kept. If the playtest replay shows BKT disagrees with counters, the report shows counters.

### 4.4 What tap-only diagnosis cannot know (stated plainly)

| It cannot know | Why |
|---|---|
| Whether the child can **say** the sound or read the word aloud | a tap is recognition, not production |
| The sound at any position no foil changed | no contrast was offered |
| Whether a right tap was a guess, on any single item | at best a 1 in 2 chance per sound |
| Whether a wrong tap was a mis-tap, a lapse of attention or a real confusion | no way to tell from one tap |
| Whether the child can blend a word it has never seen in print | the target is always one of four shown |
| Reading speed or expression | not measured |
| Understanding | only from the new tap questions on meaning (M4), and only roughly |

That is why "heard by a person" and "built with tiles" exist, and why tap evidence alone never makes a sound "still growing" without two days and five tries.

### 4.5 What "heard by a person" cannot know

A sibling may be kind and tap nothing; a listener with little English may miss a vowel. The plan shows "heard by you" as its own line, never merges it, and the replay spike (S2) compares listener marks with tile results on the same words.

---

## 5. Milestones

### M1. Truth, hygiene, first fixes (does not wait for the phone)

**What changes for the learner:** L5 to L7 say "Practice: read and check yourself. Not checked by the app." A wrong pick fades to grey (no red, no shake). A 9+ learner or "I can read some" lands in the grown-up look. A WhatsApp link shows a picture.

**What is built**

| Item | Where |
|---|---|
| Fix CI: install `playwright` (Python, no browsers) in `ci.yml` for the two checkers, or stop `check_ph_keys.py` and `check_practice_links.py` importing `engine_compat`. First builder confirms the cause from the log. Move Node off 20. Make `pages` deploy only after `ci` passes | `.github/workflows/ci.yml`, `pages.yml`, `tools/engine-compat/tools/` |
| One fact script for every headline count, with `--check` | new `tools/facts.py`; `README.md`, `TODO.md`, `src/ui/landing.js` |
| Stale notes marked or removed (`audio_needed_l5_7.json`, `plan/PROGRESS.md`, `TODO.md` "put the site live") | as listed |
| Untracked orphan audio: leave git alone (they are untracked); list them in a local cleanup note only. Do not delete by "not in index id set" (about 43 are `soundsV2` clips) | `public/audio/` |
| `engine/VERSION` + `engine/FORK.md` with the real base | `engine/` |
| L5 to L7 practice label | `screens/session/index.js`, `levels.js`, landing |
| Wrong pick: grey fade, no shake | `style.css:106`, `motion.css:58-59` |
| **Share fixes (under an hour):** `og:image` 1200x630, `og:url`, canonical, `twitter:card`, `robots.txt`, `sitemap.xml` | `index.html`, `public/` |
| **WhatsApp / in-app browser:** detect (`WhatsApp`, `FBAN`, `FBAV`, `Instagram` in the user agent); show one quiet bar "For sound and saving, open in Chrome" with a copy-link button; never an error | new `src/inapp.js`, using the `in-app-browser-whatsapp` skill |
| **Older learner route:** on "Who is reading?" add a third card "Older child (9+)" that creates a Track B profile with the child avatar picker skipped; "I can read some" (M7) also lands in Track B | `onboarding.js` (existing faces) |
| `#/play` first-load gate: measure today's value, fail CI above today + 10% | `tools/size_budget.mjs` (second target) |
| Service worker: cache name from build id (not hard-coded `sg-v1`); old caches deleted on activate | `public/sw.js`, `vite.config.js` |
| Banned-word test over all UI strings | new `tools/check_words.py` |

**What stays babyish for the older learner (honest):** the landing page garden and Sprig; Level 1 words (cat, sat) are short by nature; 56 of 111 stories have no adult text, so the child text shows; the word pictures are flat and child-like; the garden Home is replaced by a list in Track B but the colours stay soft.

**Exit test**
1. `gh run list --branch master --limit 3 --json conclusion` shows 3 successes, and the run log shows `check_ph_keys.py` and `check_practice_links.py` passed.
2. `python3 tools/facts.py --check` exits 0, and exits 1 when a wrong number is planted in README.
3. `grep -rn "108 lessons"` over README, TODO, `src/ui/landing.js`, `index.html`: zero lines without "practice" in the same sentence.
4. `og:image` URL returns 200, under 300 KB, 1200x630; owner sends the link in WhatsApp once and sees the picture (person check).
5. Driver: with a WhatsApp user agent the bar shows and the lesson still runs; with Chrome's it does not show.
6. Driver: "Older child (9+)" creates a Track B profile; no mascot on the first lesson.
7. `tools/check_words.py` passes.

**Owed:** "v" pick; 65-clip listen. Test phone is asked for but does not block.

---

### M2. Weakness record

#### M2a. Sound data first: one skill id for every word

| Item | Detail |
|---|---|
| Skill id scheme | `<grapheme>:<sound>` with the course sound id from `gpc.json` (L1) and `levels/L*.json` `g2p` (L2 to L4), e.g. `a:a`, `sh:sh`, `a_e:ey`. One table maps the three other vocabularies to it: Arpabet (`AE` → `a`), lower-case options Arpabet (`ae` → `a`), IPA. File: new `engine/content/skills.json` (101 skills L1 to L4) |
| Word to skills | New `engine/content/word_skills.json` built by `tools/build_word_skills.py`: for every word the app can show (lesson words, story words, option targets and foils), its list of skill ids in order. Sources in this order: `lexicon_full` `align`; for words with no align (made-up words, foils, course-ipa words) align the spelling against the item's own `p` sounds with a greedy longest-taught-grapheme match; else CMUdict + the same aligner; else listed as unaligned and **not used for diagnosis** |
| Schwa and small words | `a`, `the`, `to`, `I`, `of`, `was` handled as heart words with their lesson; `a` as schwa is not a skill |
| Variants | Only the course pronunciation counts |
| Coverage report | Build prints: words total, aligned by source, unaligned list. Fails if any lesson target is unaligned |
| Size | Ship skills per word as short ids, lazy-loaded on the first judged answer, never in the first paint. Target under 60 KB gzip [estimate] |

**Exit (M2a):** 100% of the 1,252 option targets and 100% of story words aligned or listed; at least 98% of 2,256 foils aligned [target]; a hand-checked sample of 100 words (owner or builder against the course) has 0 wrong skill ids for the target sound; unit test that `c`, `k`, `ck` all map to sound `k`.

#### M2b. The record

**What changes for the learner:** on a new day the first sitting opens with yesterday's new items. A sound is "learned" only after that next-day pass. The new-sound rule (below) shows the sun-and-gate screen.

**Data shape**

Event (one per judged answer, retries included; `first` is true on the first try only):
```
{ id: "<pid>:<t>:<seq>",          // t = Date.now(), seq = per-session counter
  pid, t, day: "2026-12-01", schema: 2,
  sit: "L1.05:A:B", step: "gate|spell|listen|blend|check|helper|placement|question",
  item: "dog", kind: "real|made-up|letter|heart|sound",
  ev: "tap|tiles|heard|self",
  first: true, correct: false,
  pick: { w: "dug", cell: "vowel" },          // tap only; "timeout" if none
  tested: ["o:o"],                             // the skills this item can give evidence on
  confusedWith: "o:o|u:u", pos: "mid",         // tap and heard, when known
  rt: 2140, replays: 1 }
```
Skills are recomputed from `item` with the current `word_skills.json` on read, so a fixed alignment repairs old events.

Skill state (lifetime numbers only; anything "this week" comes from events):
```
{ id: "<pid>:o:o", pid, skill: "o:o",
  n: {tap, tiles, heard}, k: {tap, tiles, heard},
  real: {n, k}, madeUp: {n, k},
  days: ["2026-12-01", ...],                   // distinct days with tries, last 10
  pL, prior: "p1", taughtDay, retrievedDay, migrated: false }
```

**Database upgrade, step by step** (`engine/app/src/db.js`)
1. `VERSION = 2`. In `onupgradeneeded`, read `event.oldVersion`. If `< 1`: create the four v1 stores as today. If `< 2`: create `events` (keyPath `id`, indexes `pid`, `[pid, day]`) and `skills` (keyPath `id`, index `pid`).
2. Add `onblocked` (show "Close the other Sound Garden tab" with a retry button) and `onversionchange` (close this connection, reload).
3. Call `navigator.storage.persist()` once after the first finished lesson; if refused, nothing changes on screen.
4. **Backfill** on first open of v2, per profile, in idle time: for each passed sitting in `progress.sittings` with `new` sounds, create the skill with `n` zero, `taughtDay` = the sitting date, `migrated: true`. Cards keep working as they are.
5. The new-sound rule counts only sounds with no `taughtDay`, so a migrated child is never blocked on sounds already met.
6. Event roll-up: keep the last 20,000 events per learner; older ones fold into skill counters, 500 at a time, in idle time only, never at start.

**Retrieval and cards:** Leitner cards keep their sitting-count schedule. The next-day queue is separate: on the first sitting of a new calendar day, the warm-up step (`engine/app/src/screens/warm.js`, the Level 1 to 4 one; not `screens/session/warm.js`, which is Level 5 to 7) shows yesterday's new items first, then due cards.

**New-sound rule (replaces "2 per day")**
- Count new **sounds**, not letters. A spelling of a sound already met is not new: `ck` and `k` after `c`, `ff ll ss zz`, `x` (= k + s), `qu` (= k + w).
- **A lesson that has started may be finished the same day. A new lesson does not start once 2 or more new sounds were met today.**
- Effect on Level 1 by this count: L1.02 3, L1.03 3, L1.04 2, L1.05 2, L1.06 1, L1.07 2, L1.08 2, L1.09 3, L1.11 3, L1.12 2. So no lesson is ever cut in half; the most in one day is 3 (owner question 4).
- Track B uses the same rule.
- Free play (stories, review, Sound it out, flowers to water) is never capped.

**Exit test**
1. Driver over L1.02 to L1.14: the number of events equals the number of judged answers counted by the driver itself (not from `trace`); each has `ev`, `tested`, `first`; taps have `pick.cell`.
2. **Migration test:** seed a v1 database (1 profile, 30 passed sittings, 40 cards, 5 stickers, village pieces); open the v2 build; profiles, progress, cards, stickers and village are byte-equal; skills exist with `migrated: true`; Home renders the same garden.
3. Two tabs open: the second shows the "close the other tab" screen, not a blank page.
4. Clock-mocked: day 2 opens with day 1's new items; a new lesson does not start after 2 new sounds; L1.09 can be finished in one day; stories stay open.
5. On the named phone (Chrome remote debugging): 10,000 events in batches of 100, median write under 10 ms, storage growth under 5 MB [targets].
6. Owner notes yes/no on days 2 and 3: did the child finish the next-day warm-up.

**Risks:** a wrong alignment writes wrong evidence; mitigated by recomputing skills on read. Weak phones may evict storage for sites not installed; we ask for persistence and say so in the grown-up guide.

---

### M3. Thin grown-up view

**What the adult sees:** in the grown-up corner, "Sounds" per child: each taught sound as a big letter card with a play icon. Under each card, three small counts with icons: ear "heard by you 3 of 4", tiles "built 5 of 6", finger "tapped 7 of 9". A dot on cards that are "still growing" (rule 4.3). Hold any icon or heading to hear it said (existing `data-say` pattern). No reasons and no next step yet (M8).

**Built:** new `engine/app/src/report.js`, `report.css`; spoken labels as River clips (about 15 new lines [estimate]).
**Urdu spoken labels:** a proposal. Draft by Claude, reviewed by a native speaker, recorded by a person or ElevenLabs only after review. Not promised in M3.
**Exit:** for 10 fixture children the page shows the same counts as the database 10 of 10; every label has a spoken version; contrast at least 4.5:1; `check_words.py` passes; owner reads his child's page after the M2 playtest and says whether it matches what he saw (person check).

---

### M4. Helper (teaching) and stories in

#### M4a. Stories into the data, checked

| Step | Detail |
|---|---|
| Index | New `engine/content/stories/index.json`: for each of the 111 texts, its lesson, track (A/B), word count, and skills used (from M2a) |
| Sound-level checker | New `tools/check_decodable_gpc.py`. Needs a **taught-pair table** `engine/content/taught_pairs.json`: for every sitting, the (grapheme, sound) pairs taught so far, built from `gpc.json`, `levels/L*.json` `g2p` and each sitting's `new`, confirmed by the owner (30 min). Heart words: a list per lesson; a heart word before its lesson is a fail. Max 2 different heart words per text beyond the always-allowed small words |
| Proof | Must flag `mother`, `put`, `holding` when placed in a test text at L1; must flag the real L2.01 "put"; 0 false rejects on the owner's 200-word labelled list |
| Run on the 111 | Every leak listed; each fixed by a one-word swap (human), or the text is marked "read together" and not offered by the helper |
| Tap questions on meaning | 2 per story, picture or word choices of 3, literal only; drafted from the course questions (L1 in the app, L2 to L4 in the course markdown), written so each answer is a word in the story. **222 questions** (111 x 2), each with a River clip for the question (about 222 clips, short) |
| Offline | Story JSON under `public/stories/` with hashed names; added to the service-worker cache-first rule; stories of the child's current level prefetched after a lesson ends (existing prefetch message) |

**Off-ramp after Level 4 (honest):** after the Level 4 check, the path offers the 46 existing L5 to L7 practice texts (labelled practice) and a page "More to read, free" with links only, no content copied. Candidates **[memory; check each link and licence before listing]**: StoryWeaver (Pratham Books), Bloom Library, Unite for Literacy, Project Gutenberg children's shelf. These are real text, not decodable; the page says so: "These books use all the letter patterns. Read with a grown-up."

#### M4b. The six-step helper

Triggered by a "still growing" sound (rule 4.3), up to 3 shown as flowers (section 3).

| Step | On screen | Existing clips and data used | New content |
|---|---|---|---|
| (a) Sound again + one cue | The letter big. The teacher's sound plays once (the 43 teacher-style clips). One line under it, spoken: a mouth cue, e.g. for `a`: "Open wide, like at the doctor." | `ph:<x>:pure` clips; letter art | 1 cue line per sound: **31 (L1) + 20 (L2)** lines, River |
| (b) Contrast pair from the real confusion | Two cards, e.g. "cat" and "cut", no pictures. The teacher says one; the child taps it. 4 rounds, mixed order. The pair comes from the child's own `confusedWith` (the foil type picked most). If none, use the course's common confusion for that sound | `options.json` pairs that differ in that cell; `w:` clips | none for most; made-up pairs need River where no clip exists [count in build] |
| (c) Build 2 to 3 words | Spell tray: hear the word, build it from tiles (letters met only) | `screens/spell.js`; `w:` clips | none |
| (d) Read those words | The words just built, one at a time, "read it, pick what it says" (2x2) or, if a listener is on (M5), read aloud and the listener marks | `gate.js` | none |
| (e) Short story | One story from the index where every word is decodable from this child's taught set and the sound appears at least 4 times. "Read to me" available | stories index (M4a) | none for most sounds; thin sounds wait for M9 |
| (f) Step back | If the child misses 2 of 4 in (b) or 2 of 3 in (c) on two different days, the helper steps back to the sound it depends on (e.g. `ck` → `c:k`; `a_e` → `a:a`; a blend → its two letters) and the adult's report says, in plain words: "We went back to the sound 'c' first." | dependency table `engine/content/depends.json` | **101 rows** (one per skill), written once, teacher check |

Stops at 3 minutes or when the child taps the home icon. Every step closes with the warm close in section 3.

**Thin sounds** (fewer than 8 real Level 1 drill words in the lexicon [checked]): ff 4, y 4, z 5, zz 3, qu 6, v 6. They get made-up words in steps (b) to (d) (River renders, about 40 [estimate]) and no story until M9.

**Exit test**
1. Checker proof passes (as above); the 111-text run produces a leak list; each leak is fixed or marked.
2. 222 questions written, each answer present in its story (script check), each with audio.
3. For each of the 31 L1 sounds, `helper.js` produces steps (a) to (d) with at least 6 items; for at least 25 sounds step (e) finds a story [target].
4. Fixture: a child whose events show `a:a|i:i` confusions gets the a/i pair in step (b), 10 of 10 fixtures.
5. Step-back fires on the second failing day, not the first (clock-mocked).
6. A story opened while offline, never opened before, still loads (current level prefetched).
7. Owner playtest: the child finishes one helper round without adult help (yes/no) and the owner says whether it felt like teaching or like the same question (one line).

---

### M5. Listen with me + My turn

#### Listen with me

**Who:** a parent, older sibling or teacher holds the phone. One minute. Once a day at most, offered on Home after the first lesson of the day; never required.

**Two modes**

| Mode | For | On screen |
|---|---|---|
| Word by word (default) | a listener who reads little English | One word, big, for the child to read. Below, for the listener: a big ear button. After the child reads, the listener taps the ear and hears the teacher say it. Then two big buttons with icons: thumbs-up "same" and a curved arrow "not the same". The picture of the word (if one exists) appears only **after** the listener taps, never while the child reads (settled rule: no picture next to an unread word). Next word. |
| Whole text | a listener who reads | A short story text. The child reads aloud; the listener taps each word read wrong (it turns light grey). A play icon on each word for the listener to check. "Done" at the end. |

**Which words:** 10 per minute: 4 from sounds the model is unsure about, 2 alien words, 2 recently learned, 2 the child knows well (so the session ends on wins).
**Evidence:** each word is an event with `ev: "heard"`; "not the same" marks every sound of the word as unsure and, if the word was a known confusion item, `confusedWith`.
**Close:** the child sees their 10 words as cards with a star on each one they read; nothing marks the missed ones to the child. The listener sees "Thank you" and how many words were read.
**Spoken labels:** every listener button speaks when held. Urdu labels: proposal only (as M3).

#### My turn (in the default loop)

**Where:** after "blend" and after a story line, a mic button "My turn".
**Flow:** tap My turn → all lesson audio stops → record up to 4 seconds (a ring fills) → in one tap chain: the teacher's word plays, then the child's own take plays → two buttons: "I said it right" (tick) and "Again" (curved arrow). Either way the warm close runs (sounds lit, leaf added). Self-marks are `ev: "self"` and never move a sound to "knows it".
**Audio:** kept as a blob in memory, revoked when the screen closes; never written to storage or sent.

**Mic flows**

| Case | Detection | What the child sees |
|---|---|---|
| First use | before calling the browser prompt | A pre-screen: Sprig with a hand to its ear, "Sprig would like to hear you. Your voice stays on this phone." Buttons: "OK" (then the browser prompt) and "Not now" |
| Mic denied or blocked | `NotAllowedError` | The mic button turns into a speech-bubble button "Say it out loud" (no recording; the step goes straight to the teacher's word and the two buttons). In the grown-up corner: "To turn the microphone on: Chrome menu → Site settings → Microphone" with a picture |
| No mic device | `NotFoundError` | Same as denied, no message to the child |
| No `MediaRecorder` or no `getUserMedia` (old WebView, insecure context) | feature check at start | The mic button is never shown; "Say it out loud" instead |
| WhatsApp / in-app browser | user agent (M1) | "Say it out loud" by default; the M1 bar offers "open in Chrome" for recording. Rumi's own data says forwarded links mostly open in the phone's browser, not WhatsApp's (`in-app-browser-whatsapp` skill, 2026-10 figures, not re-checked) |
| Format | `MediaRecorder.isTypeSupported('audio/webm;codecs=opus')`, else `audio/mp4`, else hide | none |

**Exit test**
1. Automated (Chromium with fake media; permission granted / denied; no device): every screen reaches its next button; no audio blob in IndexedDB, Cache Storage or the network log.
2. Manual device table in `docs/devices.md`: one row per phone (Android, Chrome version, pre-prompt shown, record works, playback works, WhatsApp-browser behaviour). At least the named test phone and one other.
3. Listen with me word mode: a listener who reads little English completes 10 words with no help from the builder (person check, M5 owed row).
4. Replay check: for the playtest child, words marked "not the same" vs tile results on the same sound agree on at least 7 of 10 sounds [target; reported, not a gate].
5. Every turn ends with the close in section 3 (driver screenshot after each turn type: gate right, gate wrong 1, gate wrong 2, spell, my turn, listen).

**Risks:** listeners are lenient or harsh; shown apart from other evidence. Echo if lesson audio is not stopped before recording.

---

### M6. One-phone classroom

**For:** a teacher with one phone and many children. No class code, no roster sent anywhere, no data leaves the phone.

| Piece | Detail |
|---|---|
| Teacher profile | In the grown-up corner: "I teach a class". Creates a class on this phone with N children named "Child 1..N" (no names typed unless the teacher chooses), each with an avatar from the existing set and a number |
| Fast switch | A grid of numbered avatars, 4 per row, one tap to switch; target under 2 seconds to switch [target] |
| Whole-class mode | Sounds and stories played through the phone speaker for the room (existing screens, large text) |
| Daily check | "Listen with me" as the teacher's 10-15 second exit check per child (matches the Winter School daily check, report 03): 3 words per child, thumbs-up or arrow per word |
| Printable class page | One A4 page: a grid of sounds (rows) by child numbers (columns), counts only, black-and-white safe; plus a per-sound practice sheet from the helper words |
| Words used | Advance / Practise / Re-teach as the only next-step words; never "weak" |

**Exit:** 45 fixture children: switch under 2 s each on the named phone; printable page fits one A4 (Playwright PDF page count 1); a 3-word check per child takes under 20 s in a driver run; owner or a teacher he knows tries it once with real children only with the approvals in section 7 if it is a Taleemabad class (person check).

---

### M7. Placement (opt-in)

Night one stays a lesson (owner decision 3). "I can read some" on the first screen and in the grown-up corner runs the ladder; it puts the learner in the grown-up look.

| Course stage | In the app |
|---|---|
| 0 intake | dropped for children; adult may pick first language (for later packs) |
| 1 oral sound games | only with a listener (Listen with me style); else skipped and L1.01 stays in the path |
| 2 letter-sound grid | hear a sound, tap the letter |
| 3 decoding ladder, 5 tiers, real + alien words | **build with tiles** first (low guess), then read-and-pick |
| 4 one-minute reading | with a listener only, whole-text mode; else on the printable sheet |

**Rule:** place at the first checkpoint under 90%; never skip a gap. Placed lessons are "placed", their sounds join the next-day queue.
**Exit:** the build script prints item counts and fails if a tier has fewer than 8 real or 8 alien items; 20 scripted profiles place correctly 20 of 20; a random-tap "guesser" places no higher than L1.05 in 50 seeds; a non-reader finishes in under 3 minutes.

---

### M8. Full report

Adds to M3: one plain reason per growing sound (from `confusedWith` and position: "mixes up a and i in the middle of words"); "may be remembering words" when alien words lag; the step-back note from the helper; one next step (Advance / Practise / Re-teach); share as text, QR (local encoder) or one printed A4 sheet with this child's practice words; letters/words/sentences/story stage with Winter School and ASER names as small "guide only" labels. Exit: 10 fixtures 10 of 10; PDF page count 1; banned-word test; owner reads one real report and marks each line true or not (person check).

---

### M9. Generated stories for thin sounds

Only for sounds where M4's index finds fewer than 2 stories (expected: v, y, z, zz, qu, ff and some L2 sounds [estimate]).

| Step | Tool | Rule |
|---|---|---|
| Generate | Claude Haiku 4.5 (Sonnet if needed), given the allowed word list from `taught_pairs.json` + the heart list, and one garden or everyday situation | 30 candidates per sound |
| Check | `check_decodable_gpc.py` | 100% decodable by sound; heart words in lesson |
| Repair | same model, 3 rounds max | |
| Filter | length 20 to 60 words, sentences 8 words or fewer at L1 | |
| Human read | owner or a teacher reads every survivor (not a 20% sample, since counts are small), also for names and cultural fit; faith content needs the honorifics file | log in `stories/review-log.json` |
| Voice | River, **after** the human read | |
| Picture | FLUX.2 klein 4B + style LoRA, human pick from 4 | |

**Count:** about 6 to 15 sounds x 2 stories = 12 to 30 stories [estimate]; about 1,500 words of new speech [estimate].
**Exit:** every thin sound has at least 2 stories that pass the checker and the human read.

---

### M10. Pattern pages (a low-confidence bet)

Real prerendered files `sounds/<pattern>/index.html` (Vite multi-page input, the pattern already used for `sprig-demo.html`). The app stays on `#/play`; each page has a button into `../../#/play/lesson/Lx.xx`. Each page sets its own asset prefix; a test loads every page at every depth under `/sound-garden/` and asserts 0 failed requests. Pages are not precached and are left out of the size gate. Sitemap lists them.

**Why low confidence:** search traffic takes months; English pages may not match what a Quetta parent types; we cannot count visits. Build only after M1 to M8.

---

### Later: machine listening as a silent witness

Unchanged from v1 in spirit: Cactus Whistle (16.9 MB, keyword-biased to the target, its foils and rule-made misreadings), fallback Vosk small closed grammar; opt-in by an adult, size shown with a Wi-Fi hint before download; a confident "yes" adds a small cheer and a small `heard`-weight update; anything else shows nothing. Only after spikes S7 to S10 pass. The Sound Out spike showed Whistle accepting "cake" as "take" at 0.83 on adult TTS clips; no child speech has been tested.

---

## 6. How we will know a new student arrived

| We can see | We cannot see |
|---|---|
| Google Search Console clicks and impressions for the site (needs a verified site; a meta tag works on GitHub Pages) | visits from WhatsApp, direct links or QR codes |
| GitHub repository traffic (repo page views, not site visits) | how many learners, lessons or returning users |
| A teacher or parent telling us | installs of the web app |
| Classroom use the owner sees in person | anything per child, ever |

No analytics, by promise. We do not claim learner numbers. If the owner later wants a count, the only option that keeps the promise is a voluntary "we started" button the adult presses, which sends one anonymous ping; that would change the privacy text and needs his decision (not in this plan).

---

## 7. Needs approval (Taleemabad, Rumi, teachers, Balochistan)

| Item | Who | Never |
|---|---|---|
| Any Rumi link, class code through Rumi, Rumi `reading-assessment` hint | owning Rumi team + Kamal's fresh go | |
| Showing Winter School lesson plans or placement items | WSP programme owner | |
| Offering our stories to WSP rung 6 | WSP programme owner | |
| Using M6 in a Taleemabad class with real children | programme owner + safeguarding contact | |
| Any message to a teacher | Kamal's fresh go; pull only | reminders, usage pushes, rankings, supervisor feeds |
| Class counts to any organisation | Kamal + programme owner; cells under 10 shown "<10" | per-child data |
| Winter School letter order (`b c a h m r ...` vs our `s a t p i n ...`) | a question for the WSP owner, not a build item | changing our order |

---

## 8. Model table

| Job | Primary | Fallback | Runs where | Learner download | Licence | Spike first (pass / fail) |
|---|---|---|---|---|---|---|
| Learner model | BKT per skill, per-item guess, fixed versioned priors | counters (always kept) | browser | under 5 KB code [target] | own code | S2 replay (below) |
| Skills of a word | `lexicon_full` align + own aligner on item sounds + CMUdict | unaligned = not diagnosed | build time; small JSON lazy in browser | under 60 KB gzip [estimate] | CMUdict BSD-2 [checked: source line in file] | M2a coverage exit |
| Sound-level checker | own code on `taught_pairs.json` | letters-only check + human read | build time | 0 | own code | S3 proof |
| Story writing (thin sounds only) | Claude Haiku 4.5, then Sonnet | Qwen3 14B to 32B with logit masking on the spark server | build time | 0 | commercial API; Qwen3 Apache-2.0 [memory] | S4: at least 60% pass the checker within 3 rounds / else masked Qwen |
| Teacher voice (new clips) | ElevenLabs River `eleven_v4`, fixed settings | proposal only: Kokoro af_river (already 4,803 keys) or Qwen3-TTS (never heard) | build time | about 2 to 15 KB per clip [checked range] | ElevenLabs terms **unchecked** | S5 blind listen, only if a non-River voice is proposed |
| Isolated sounds | the 43 human-picked clips | none | static | existing | as made | none |
| Clip QA (pre-filter only) | Whisper two-stage + signal gates (Sound Out `88e82d30`) | wav2vec2-xlsr alignment | build time | 0 | MIT [memory]; Apache-2.0 [report 05 checked] | none; human ear final |
| Pictures (thin-sound stories) | FLUX.2 klein 4B + style LoRA | SDXL + LoRA (GTX 1070) | build time | WebP 10 to 15 KB [target] | Apache-2.0 [search]; OpenRAIL [search] | S6: at least 80% need no retry on 30 prompts |
| Urdu labels and helper text | Claude draft + native review | NLLB-200 draft, reviewed | build time | small | NLLB-200 [memory: CC-BY-NC, check] | S12: at least 95% approved after one round |
| Read-aloud judge | **a person** (Listen with me) | "I said it right" | phone | 0 | n/a | S2 replay |
| Silent witness (later) | Cactus Whistle | Vosk small closed grammar | browser WASM, opt-in | 16.9 MB [checked]; 40 to 50 MB [memory] | Whistle Apache-2.0; engine binary **unverified**; Vosk Apache-2.0 [memory] | S7 to S10 |
| Live phoneme diagnosis | none | none | n/a | 0 | n/a | S11 (expected fail) |
| On-device LLM, Web Speech API | not used | n/a | n/a | n/a | n/a | refused |

---

## 9. Spikes in run order

| # | Spike | Pass | If it fails | Needs |
|---|---|---|---|---|
| S0 | Phone baseline: site on the named phone, offline, cold start, one sitting, Chrome remote debugging attached | `#/play` usable in under 6 s on 3G after first visit [target]; 0 crashes in 10 sittings | cut the play first load before M2b | phone |
| S1 | Event writes on the phone | median under 10 ms; 10k events under 5 MB | batch writes | S0 |
| **S2** | **Replay on real logs.** After the M2 playtest (3 days) and again after M5: replay the child's events through the model with priors frozen. Compare its "still growing" list with (a) the owner's own list written before he sees the app's, (b) Listen-with-me marks, (c) tile results | at least 2 of the model's top 3 appear in the owner's list or the heard marks; zero sounds called "still growing" that the child got right on 2 later days by tiles or heard | show counters only; retune priors; say so in the report | playtest logs (exported by the owner from his own phone, never uploaded) |
| S3 | Sound-level checker proof | flags mother, put, holding and the real L2.01 "put"; 0 false rejects on the owner's 200 words | fix the taught-pair table or aligner | owner 40 min |
| S4 | Story yield (thin sounds) | as in table | masked Qwen | API key, spark |
| S5 | Blind listen (optional) | owner cannot tell or prefers the other voice | River only | owner 20 min |
| S6 | Picture LoRA | as in table | SDXL | spark |
| S7 to S10 | Witness: phone load and memory; child-speech accept/reject with a person as truth; silence and noise; misreading list value | as in v1: accept at least 90% correct, false accept at most 10%, at most 2 of 100 silence clips accepted, false accepts down at least 30% | no witness | consent to record his children, kept off the repo |
| S11 | Phoneme-level truth | precision at least 85% (expected to fail) | confirms no live phoneme diagnosis | S8 data |
| S12 | Urdu label review | at least 95% approved | more rounds | native reviewer |

---

## 10. What we will not do, and why

| Not doing | Why |
|---|---|
| Paywall, ads, accounts, login, age question | free, no-login promise; children |
| Red, shake, "wrong", "weak", "fail" to the child | a false "wrong" from a tap guess teaches the wrong lesson |
| Speech as a gate; machine judging speech before spikes | no child-speech evidence; owner decision "no speech gate" |
| A picture next to a word the child has not read yet (including in Listen with me) | settled rule: pictures only after decoding; otherwise the child guesses from the picture |
| Storing or sending any recording | voice never leaves the phone |
| On-device LLM, open AI chat | size, cheap-phone RAM, safety |
| Streak loss, guilt reminders, usage pushes | never loss-framed; never push teachers |
| A non-River voice for new clips without the owner's blind listen | his ear is final for audio |
| Synthesised isolated sounds; sounds cut from words; voice driven by a pronunciation dictionary | rejected by the owner |
| Moving the app off `#/play`; a 404.html redirect | 404 pages are not indexed; installed apps and saved links use the hash |
| Analytics to count students | privacy promise |
| Changing our letter order to match Winter School | course order keeps stories decodable; WSP order is a question for its owner |
| Promising sync with Sound Out | forked |

---

## 11. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone is the test phone? | The cheapest Android in the house with 2 to 3 GB RAM; write make, model, Android and Chrome version in `docs/test-phone.md`. |
| 2 | Can your children play 3 days in a row after M2, and who can be the "Listen with me" listener, including one person who reads little English? | Yes: 10 to 15 minutes a day; one sibling or parent as listener; one family member who reads little English tries it once in M5. |
| 3 | Voice budget for new River clips? | Yes to River for M4 (cue lines, question prompts, alien words, labels): about 25k to 35k characters [estimate]; at the rate noted in Sound Out decision 65 ($0.10 to $0.30 per 1k characters, unverified) about $3 to $11. Decide re-voicing the 4,803 Kokoro clips later. |
| 4 | Your decision 14 says 2 new sounds a day. No lesson can be cut in half with that, so the rule here allows a lesson that has started to finish, which makes 3 on some days (L1.02, L1.03, L1.09, L1.11). OK? | Yes. The alternative is a "rests until tomorrow" stop in the middle of a lesson, which children will feel as being stopped. |
| 5 | May the playtest answer logs be exported from your phone to your own machine for the replay (S2), and deleted after? | Yes; they never go into the repo or any server. |
| 6 | Ask the Winter School owner about letter order and whether they want our checked stories? | Yes, ask; build nothing for WSP until they answer. |

---

## 12. Rough size (builder-sessions)

| Milestone | Size | Biggest unknown |
|---|---|---|
| M1 | 2 | CI cause confirmation; in-app browser detection on real phones |
| M2 (2a sound data 2 to 3, 2b record 3) | 5 to 6 | aligner for 1,327 foils and alien words |
| M3 | 1 to 2 | spoken-label clips |
| M4 (4a stories 2 to 3, 4b helper 3) | 5 to 6 | leak fixes in the 111 texts; 222 questions |
| M5 | 3 to 4 | mic behaviour on old Android |
| M6 | 2 to 3 | fast switch for 45 profiles on a weak phone |
| M7 | 2 to 3 | item bank from the course markdown |
| M8 | 2 | kind wording |
| M9 | 2 | yield for thin sounds |
| M10 | 3 to 4 | asset paths at every depth |
| Witness (later) | 3 to 4 | Whistle on Android browser |
| Spikes | 3 to 4 total | owner time |

Total M1 to M10: about 27 to 36 builder-sessions, plus the owner time in section 1.4.

---

## 13. Disagreements

With the lead:
1. **Pictures for the listener (ruling 1).** The lead asks for pictures so a low-literacy listener can run "Listen with me". The settled rule is "no picture next to an unread word" (report 02, 3.3), because the child would read the picture, not the word. In v2 the listener gets the teacher's voice by tapping the ear, and the picture appears only after the listener has judged. The ear, not the picture, is what lets a non-reading listener compare.
2. **"Bring the course stories into Sound Garden" (ruling 8).** They are already there: 111 texts under `read.A` / `read.B` in `lessons/L1.*.json` and `levels/L2-4.json` [checked]. The build critic looked for a `stories` key. The work is to index, check by sound, add tap questions (only 36 open questions exist in the app, L1 only) and fix leaks (e.g. L2.01 "put").
3. **"My turn" early (ruling 5) vs the order in ruling 10.** Ruling 10 puts My turn in the fourth group (M5). I kept that order, but My turn has no dependency except the self-mark event, so a builder can start it in parallel right after M2b. If the lead wants it in front of the child sooner, that is the place.

With the critics:
4. **The cap breaks more than three lessons.** The build critic named L1.09, L1.11, L1.12. Counting by letter, L1.02, L1.03 and L1.06 also have 3. Counting by sound (the rule in M2b), L1.06 and L1.12 drop to 1 and 2, and L1.02, L1.03, L1.09, L1.11 stay at 3. Hence owner question 4.
5. **WhatsApp in-app browser share.** The build critic expects "a large share" of first visitors there. Rumi's measured data (the `in-app-browser-whatsapp` skill) says forwarded links open in WhatsApp's own browser very rarely (about 3 in 8,000 forwards; 4.4% of all quiz opens). v2 still handles it fully, but as a minority path, with the phone's browser as the main one.
6. **v1 said "no red cross".** That was overstated: a wrong pick turns red and shakes today [checked]. M1 fixes it.
