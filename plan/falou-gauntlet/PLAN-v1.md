# Sound Garden: next phase plan (v1)

Date: 2026-11-30. Inputs: reports 01 to 05 in this folder, plus my own checks of the code and data (marked **[checked]**). A figure no one has verified is marked **[unverified]**. Where the reports disagree, I say so.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns."

---

## 0. One-page summary

**What the learner will feel**
- The first tap is a sound. No questions, no sign-up, no paywall, ever.
- Every lesson is short (3 to 8 minutes), has one small situation in the garden, and ends in a win.
- The learner says sounds and words out loud from the first lesson. Later there is a "my turn" button: record, hear yourself, hear the teacher, tap "I said it right". No machine ever says "wrong".
- When a sound is shaky, Sprig offers "water this flower": a 2-minute game with only that sound, then a short story full of it, read aloud with tap-a-word help.
- Yesterday's new sounds come back first thing today. At most 2 new sounds a day. Free play (stories, review, Sound it out) is never capped.
- Nothing is ever taken away. No hearts, no streak loss, no red cross.

**What the grown-up will see**
- On the phone, behind the existing grown-up gate: a page "Sounds" with three plain groups: "knows it", "still growing", "not met yet", with raw counts ("9 of 12 tries right this week") and one plain reason per shaky sound ("mixes up a and i in the middle of a word").
- One suggested next step in the Winter School words: Advance, Practise, or Re-teach.
- A "share" button the adult presses: text, QR code or a printable page. Nothing leaves the phone by itself.

**What we build, in this order** (sizes in builder-sessions, section 8)

| # | Milestone | Exit in one line |
|---|---|---|
| M-A | Truth and hygiene | CI green 3 runs in a row; every count in docs comes from one script; Levels 5 to 7 labelled "practice, not checked" |
| M-B | Weakness record | Every answer saved on the device with its sounds, foil type and time; a per-sound learner model; next-day retrieval; 2-new-sounds cap |
| M-C | Placement (opt-in) | "I can read some" places a learner at the first point under 90%, in under 12 minutes |
| M-D | Helper engine | For every weak sound: a 2-minute drill, a matching decodable story, a spoken hint and a plain reason. Story library built by a checked pipeline |
| M-E | Read aloud | "My turn" record-and-compare, no marking. Machine listening only as a silent witness, only after phone spikes pass |
| M-F | Grown-up view | Kind per-sound report on the device, shared only when the adult chooses |
| M-G | More students | Real URLs, a page per phonics pattern, share cards, install prompt, printable packs, classroom route by teacher phone + paper |

**Gate on every milestone:** a real child uses the build on a real phone before it is called done (section 1.3).

---

## 1. Ground truth this plan stands on

### 1.1 Facts I checked in the code and data

| Claim | Status | Evidence |
|---|---|---|
| Site records no per-sound weakness | [checked] | `engine/app/src/scheduler.js` (15 lines) keeps only `box`, `wrongRun`, `due` per item. `gate.js:138` sends `cell` (foil type) only to `mark()`, which pushes to the in-memory `window.__engine.trace` (`audio.js:11`). Lost on reload. |
| IndexedDB is `sound-garden` v1 with stores settings, profiles, progress, cards | [checked] | `engine/app/src/db.js` |
| Foil types exist per option | [checked] | `engine/content/options.json`: 252 targets, each foil has `cell` (`final`, `vowel`, ...) and phonemes `p` |
| `lexicon_full.json` is not in Sound Garden | [checked] | Sound Out has it: 3,362 words (2,899 real, 463 made-up), each real word has `align` grapheme-to-sound pairs; 224 distinct pairs. Sound Garden has only `lexicon.json` (279 words). A slim copy (word, align, kind) is about 27 KB gzipped. |
| Taught letter-sound skills in L1 to L4 | [checked] | `gpc.json` order: 31 (L1); `levels/L2.json` g2p 20; L3 24; L4 26. **101 skills.** |
| Decodable gate checks letters, not sounds | [checked] | `tools/check_decodable.py` compares grapheme sets only. So "put" (u as /ʊ/) passes. Report 02 says the same of the course checker. |
| Hash routes, one indexable URL | [checked] | `src/router.js` |
| No share button, no install prompt | [checked] | only `navigator.share` is in `practice.js:13`, native-only |
| Privacy promise | [checked] | `privacy.js:49`: "no analytics and no tracking. Everything a learner does stays on this phone." |
| Sound Garden path is locked in order (no `OPEN_ALL`) | [checked] | `engine/app/src/path.js`. Sound Out still has `OPEN_ALL = true`. Report 02 point 3.4.3 is about Sound Out, not Sound Garden. |
| No next-day retrieval, no new-sounds cap in code | [checked] | grep of both engines; only a retrieval *warm-up* for L5 to L7 sessions (`screens/session/warm.js`) |
| Audio: 9,105 index keys, 7,994 files, 78 MB | [checked] | README still says 7,925. 42 files on disk are in no index (orphans). |
| CI red on master since 2026-10-16 | [checked] | `gh run list`; the same gate passes locally. **Cause not found**: all indexed clips are tracked in git; the log did not show the failing line. |
| 46 L5 to L7 practice sessions, 62 gated L1 to L4 lessons | [checked] | `engine/content/sessions` (46 + index), `lessons/` (108 files) |
| Placement test: Stages 0 to 4; "Stage 5" is folded into Stage 4 | [checked] | `english-reading-course/course/level-0/placement-test.md`. Stage 1 (oral sound games) and Stage 4 (timed reading) need a listener. |

### 1.2 Where the reports or the brief disagree with the code

| Point | What was said | What I found |
|---|---|---|
| Engine pin | "Engine pinned at 3283e35, ~50 files differ" (brief, report 02) | `engine/VERSION` says `3283e35`, but commit `e9317bc` (2026-10-14) synced Sound Out `88e82d30` (re-voiced clips, nav fixes, Practice hub, Teach guide), and v5 sounds came 2026-10-16. Today 66 entries differ between `engine/app/src` and `sound-out/app/src`; Sound Out is 247 commits past `3283e35`. The fork base is a mix, not one commit. |
| Kokoro | "Owner rejected Kokoro audio by ear" (report 02, brief) | True for decision 18 (2026-10-06). But decision 30 (2026-10-10, owner's own answer) chose a **hybrid**: Kokoro "af_river" for easy L2 to L7 clips because the ElevenLabs quota was nearly spent ("the rest is logged for a top-up"). **4,803 of 9,105 clip keys in Sound Garden are Kokoro** (`src: local`), about 300 minutes of audio. See Disagreements. |
| Placement | Report 02 calls it six stages with a Stage 5 comprehension check | Stage 5 is folded into Stage 4 passages. Five stages are given, 0 to 4. |
| Made-up words in checks | Brief lists it as new | Already there: 274 made-up blend words and 260 made-up check words in L1 to L4 (report 02, script count). What is new is **scoring made-up and real words apart per skill**. |
| CI cause | Report 01: "CI environment differs" | Not confirmed. Needs a look at the full log. |
| Port branch failure 2026-11-28 | Report 01 did not open it | The `port-sound-out` branch is already merged into master; the red run was a stale branch push. Not a live problem. |

### 1.3 Owed by the owner (a real child is the gate)

Nothing below can be done by a builder. Each milestone is "done" only when its row is met.

| Owed | Why | Needed before |
|---|---|---|
| Name the test phone (make, model, RAM, Android version) | Every speed and memory figure depends on it. Pending since 2026-10-09. | M-A done |
| Playtest with his children: 3 short sessions over 3 different days, owner watching, notes on where they stop, smile or get stuck | No child has ever used the app. Next-day retrieval needs a second day. | M-B done, then again at M-D and M-E |
| Voice budget: yes or no to buying more ElevenLabs characters, and a ceiling | Story library, hints and drills need new clips | M-D content run |
| 20 minutes on a blind listen page (River vs any other voice) | Machine gates never replace his ear for audio | before any new non-River clip ships |
| Pick the "v" sound; listen to the 65-clip sample | Open since 2026-10-14 | M-A |
| Check ElevenLabs commercial terms for shipped clips | Never checked (report 02) | M-D |
| Consent to record his own children for the listening spike (kept off the repo, deleted after) | No child speech data exists | M-E spikes |

---

## 2. Bars

| Bar | What we take | What we refuse |
|---|---|---|
| **Falou** (lesson loop and feel) | speak from minute one; short turns; one situation per lesson; instant clear win moment; weak-words list | paywalls (2 before lesson 1), red X with no reason, forced speech pass, streak loss, 19-step onboarding, 160 to 290 MB download |
| **Amira Learning** (diagnosis) | error classes tied to small targeted fixes; a screener that tests sounds and made-up words directly | its live speech scoring of each miscue (we cannot match it on cheap phones; see M-E) |
| **Google Read Along** (help, free, offline, cheap phones) | offline, kind voice, read-aloud practice with help on the word | any cloud audio |
| **Teach Your Monster** (cheapest working remediation) | missed sounds simply come back in later games; strongest/weakest view for the adult | nothing to refuse; we add the "why" it lacks |

### Falou mechanic, our version, honestly better or worse

| Falou mechanic | Our version | Better or worse |
|---|---|---|
| Speak in the first minute | Say the sound aloud in lesson 1 (already in meet-a-sound and blend); "my turn" recording from M-E | Same feel; worse on "it heard you", because we refuse to fake it |
| Speech scored, must pass to go on | "I said it right" button; a grown-up can judge in helper mode; machine only as a silent witness | Worse at catching mistakes alone; better for trust (no false "wrong") |
| Red X on a wrong pick | Hear the word, see its sounds lit one by one, try again; after 2 tries it is shown and moved on | Better |
| Situation per lesson (airport, hotel) | One garden situation per sitting (market stall, rain, Sprig's lost hat) using the lesson's words | Same, if M-D stories carry it; today lessons have no situation, so worse until then |
| "Words" list of misses | "Flowers to water" list per sound, one tap to a 2-minute drill of only that sound | Better (Falou users complain they cannot drill only the misses) |
| Spaced review ("Falou Loop") | Leitner boxes (have) + next-day retrieval (M-B) | Same |
| Streak, streak saves | Garden grows a flower per day practised and never resets | Better for children |
| AI Live Tutor | None. Pre-built helpers assembled by rules | Worse on open conversation; better on safety, cost, offline |
| Personal plan after 20 questions | Zero questions; optional "I can read some" placement | Better for children; worse at feeling "personal" in minute one |
| 160 to 290 MB app | ~97 KB first page, audio cached as played | Better |
| Pronunciation score per sentence | None | Worse, on purpose (no reliable child scoring exists, report 05) |

---

## 3. Milestones

### M-A. Truth and hygiene

**What changes for the learner:** Levels 5 to 7 say plainly "Practice: read and check yourself. Not checked by the app." Nothing else.

**What is built**

| Item | Where |
|---|---|
| Find and fix the CI failure (read the full log of run 38883111085) | `.github/workflows/ci.yml`, `tools/engine-compat/tools/check_ph_keys.py` |
| One fact script that prints every headline count (lessons, gated lessons, practice sessions, clip keys, files, MB, PDFs) and a test that README/TODO/landing match it | new `tools/facts.py`; edit `README.md`, `TODO.md`, landing copy in `src/ui/landing.js` |
| Mark stale notes stale or delete them | `engine/content/audio_needed_l5_7.json` ("NOTHING is rendered" is false), `plan/PROGRESS.md`, `TODO.md` ("put the site live" is done) |
| Delete 42 orphan audio files | `public/audio/` |
| Write the fork base honestly | `engine/VERSION`: "3283e35 + sync 88e82d30 (2026-10-14) + v5 sounds (2026-10-16); forked, no sync promise". Add `engine/FORK.md`: how to cherry-pick a Sound Out fix by hand. |
| Label L5 to L7 as practice in app and landing ("62 checked lessons + 46 practice sessions") | `screens/session/index.js`, `levels.js`, landing |
| Remove dead branch `wip/m2` and stale worktrees (report 01: superseded) | git only |
| (Proposed, see Disagreements) og:image, canonical, robots.txt, sitemap.xml | `index.html`, `public/` |

**Data shape:** none.
**Content needed:** one og:image (1200x630), if adopted.
**Models used:** none.
**Exit test:** CI green on 3 pushes in a row; `tools/facts.py` and docs agree (test fails on mismatch); no "108 lessons, 7 levels" claim without the practice label; test phone named.
**Risks:** CI fault is in the environment and costs more than expected.
**Owed:** test phone; "v" pick; 65-clip listen.

---

### M-B. Weakness record

**What changes for the learner:**
- On a new day, the first sitting opens with yesterday's new items (tap gate, first try counts). A sound is "learned" only after this next-day pass.
- After 2 new sounds in one calendar day, the path says "Two new sounds today. Come back tomorrow for the next one." Stories, review, Sound it out and practice stay open.
- Checks keep using real and made-up words; nothing visible changes there.

**What is built**

| Item | Where |
|---|---|
| IndexedDB v2 migration: new stores `events` and `skills` | `engine/app/src/db.js` (`VERSION = 2`) |
| Write one event for every judged answer: tap gate, mastery check, spell, oral check, helper-judged say, review | `gate.js` (next to `mark('gate-answer')` at line 138), `session.js`, `screens/spell.js`, `screens/l1mastery.js`, `sayit.js` |
| Bring in a slim `lexicon_full` (word, align pairs, kind), and map Arpabet to the course's sound ids via `gpc.json` | new `engine/content/lexicon_gpc.json` built by `tools/build_lexicon_gpc.py` from `sound-out/content/lexicon_full.json` |
| Learner model: BKT per skill, plain counters always kept beside it | new `engine/app/src/learner.js` (under 5 KB) |
| Next-day retrieval queue and "learned" flag | `scheduler.js`, `path.js`, `screens/warm.js` |
| New-sounds-per-day cap (2, local calendar day) | `path.js` |
| Rolling cap on events (keep last 20,000 per learner, roll older into counters) | `learner.js` |

**Data shape**

Event (one per judged first try or retry):
```
{ id, pid, t, day: "2026-12-01", sit: "L1.05.B", step: "gate",
  item: "dog", kind: "real|pseudo|letter|heart|sound",
  skills: ["d>d","o>o","g>g"],          // from lexicon_gpc align
  focus: "o>o",                          // the lesson's new skill, if any
  first: true, correct: false,
  pick: { w: "dug", cell: "vowel" },     // which foil and its type; "timeout" if none
  rt: 2140, replays: 1,
  mode: "tap|helper|self|witness" }
```
Skill state (one per learner per skill):
```
{ id: "pid:o>o", pid, skill: "o>o", n, k, realN, realK, pseudoN, pseudoK,
  pL: 0.42, confused: { "u>u": 3, "a>a": 1 }, lastDay, learnedDay }
```

**Learner model rules**
- BKT with fixed priors (not fit per child): start values from report 05 defaults, then re-set from pooled playtest data. Guess is higher for a 4-option tap (0.25) than for helper-judged speech.
- A word answer updates every skill in it, but the focus skill and the skill on the foil's changed position get the full update; the others a small one.
- A weakness is claimed only with 5 or more tries on that skill (report 05 says never under 3).
- Made-up low while real fine = "may be remembering words, not reading them" (course reteach map).
- Counters are the fallback: if BKT and counters disagree by more than 30 points on a skill with 10+ tries, show counters.

**Content needed:** none new. Uses 3,362 lexicon words (2,899 real, 463 made-up), 252 + L2 to L4 option sets.
**Models used:** BKT (own code), counters.

**Exit test (numbers)**
1. Driver test: 100% of judged answers in L1.02 to L1.14 write exactly one event with `skills`, `pick.cell`, `rt`. Reload keeps them.
2. 10,000 events take under 5 MB in IndexedDB; a write takes under 10 ms on the test phone **[target, unverified]**.
3. Simulation (spike S2): 200 simulated children with known weak skills; after 30 answers, the top-3 weak list matches the true weak skills at least 80% of the time.
4. Clock-mocked test: day 2 opens with day 1's new items; the third new sound on one day is refused; stories stay open.
5. Owner playtest (real child, 2 days in a row): the next-day check runs and the child is not upset by it (owner's note).

**Risks:** many L1 words share skills, so one wrong tap smears blame; keep the focus-skill rule. A 25% guess rate makes taps a weak signal; the next-day check and made-up words carry the weight.
**Owed:** playtest days 1 and 2.

---

### M-C. Placement (opt-in)

**What changes for the learner:** a button on the first screen and in the grown-up corner: "I can read some." It runs a short ladder and opens the path at the right lesson. Night one stays a lesson, not a test (owner decision 3, 2026-10-05).

**What is built**

| Item | Where |
|---|---|
| Placement screen using the existing tap gate and audio | new `engine/app/src/screens/placement.js` |
| Item bank as data | new `engine/content/placement.json`, built from `course/level-0/placement-test.md` by `tools/build_placement.py` |
| Placement rule: first checkpoint under 90%, never skip a gap | `placement.js` |
| Mark lessons before the start point "placed" (not "checked"); their sounds enter the next-day queue as normal review | `path.js`, `session.js` |

**How each course stage becomes an app step**

| Course stage | In the app | Who judges |
|---|---|---|
| 0 Intake (4 questions) | Dropped for children (zero-questions rule). Adult track: one optional "first language" pick for later home-language packs | none |
| 1 Oral sound games | Only in helper mode ("a grown-up listens"); otherwise skipped and the oral on-ramp L1.01 stays in the path | grown-up taps |
| 2 Letter-sound grid (26 + 5 digraphs + 7 vowel teams) | Hear a sound, tap the letter (4 choices) | tap |
| 3 Decoding ladder, 5 tiers, real + made-up | Read the word, tap what it says (2x2 grid) | tap |
| 4 One-minute reading + questions | Not in v1 (needs a listener). The grown-up can run it from the printable sheet | grown-up, on paper |

**Data shape:** `progress.placement = { at, mode, stage2: {A:"24/26",...}, tiers: [{tier:1, real:"9/10", pseudo:"8/10"}, ...], startLesson: "L2.03" }`. Every placement answer is also an M-B event.
**Content needed:** about 38 letter-sound items and about 100 decoding items (5 tiers x 10 real + 10 made-up) **[count from the course file, to be confirmed by the build script]**; audio for any word not yet in `audio_index.json`. Made-up items come with IPA glosses in the course, so they need River renders (hard clips).
**Models used:** none (rules). River for missing clips.

**Exit test**
1. 20 scripted profiles (non-reader, knows letters only, CVC reader, ..., L4 reader): placement lands at the first under-90% point 20 of 20.
2. Stops early: a non-reader finishes in under 3 minutes; a strong reader in under 12 minutes (driver timing).
3. Made-up words appear in every tier.
4. Owner playtest: one child who knows some letters places sensibly in the owner's view.

**Risks:** tap-only placement can over-place a guesser (25% per item); stop rule needs 2 misses in a block, and every placed lesson gets a next-day check. Oral stage skipped means sound-awareness gaps are missed; the course's own rule keeps L1.01 oral work in the path anyway.
**Owed:** one playtest.

---

### M-D. Helper engine (rules, no on-device LLM)

**What changes for the learner:** on Home, Sprig shows up to 3 "flowers to water", each a sound. One tap starts:
1. **2-minute drill** of only that sound: hear it, tap it among foils from the child's own confusions, blend 4 words, 2 made-up words, one spelled word. Stops at 2 minutes or 10 items.
2. **A short story** full of that sound, decodable from what this child has been taught, read with tap-a-word help and read-to-me.
3. **A spoken hint and a plain reason**, e.g. "a and i sound close. For a, the mouth opens wide, like apple."

**What is built**

| Item | Where |
|---|---|
| Rule engine: weak skills in, drill + story + hint out | new `engine/app/src/helper.js` |
| Drill screen (reuses gate, blend, spell screens) | new `engine/app/src/screens/drill.js` |
| Story library index and lazy loader | new `engine/content/stories/index.json` + one small JSON per story |
| Hint table (per skill, per confusion pair) | new `engine/content/hints.json` |
| **Build pipeline** for stories | new `tools/stories/` (below) |
| **Sound-level decodability checker**, used by both the gate and the pipeline | new `tools/check_decodable_gpc.py`; replaces the letters-only check in `npm run gates` |

**Rules**
- Weak skill = BKT pL under 0.6 with at least 5 tries, or a confusion pair picked 2+ times in the last 7 days.
- Pick at most 3, oldest-taught first (fixing early sounds helps more later).
- Story choice: every word decodable from the child's own taught set (or a taught heart word), and at least 25% of words contain the weak skill **[threshold to tune in playtest]**.
- No story fits: show the drill and the hint only; never show an undecodable story.

**Build pipeline (generate, check, filter, read, voice, picture)**

| Step | What | Tool / model | Pass rule |
|---|---|---|---|
| 1 Generate | 30 candidates per (skill, level) from an **allowed-word list**, not a pattern description; a Garden situation per story | Claude Haiku 4.5, escalate to Sonnet | n/a |
| 2 Check | Tokenise; every word looked up in `lexicon_full` align pairs; every (letter, sound) pair must be taught by that lesson; unknown words rejected | `check_decodable_gpc.py` | 100% of words decodable by sound, max 2 taught heart words per text |
| 3 Repair | Feed failing words back, 3 rounds max | same model | as step 2 |
| 4 Filter | Length (L1: 20 to 40 words; L2: 40 to 70), sentence length 8 words or fewer for L1, no names outside a fixed cast, no faith content without the honorifics file | script | all |
| 5 Human spot-read | A person reads 20% of survivors (all of the first 30) for sense, tone, hidden leaks | owner or a teacher | 0 leaks in the sample, else re-check the whole batch |
| 6 Voice | Whole story + every word, with word timings | River (see Models) | owner blind listen on new voices; Whisper two-stage QA as used in Sound Out `88e82d30` as a machine pre-filter only |
| 7 Picture | 1 picture per story, flat vector, no text | FLUX.2 klein 4B + style LoRA | human pick from 4 |

**Checker proof first:** it must catch "mother", "put", "holding" (known leaks, report 02) 3 of 3, and pass the existing 111 stories except the 17 baselined words in `plan/decodable-known.txt`.

**Content needed (counts)**

| Thing | Phase 1 (Level 1) | Phase 2 (Level 2) | Notes |
|---|---|---|---|
| Skills | 31 | 20 | [checked] `gpc.json`, `levels/L2.json` |
| Drill words per skill | at least 8 real | at least 8 real | [checked] end-of-L1 lexicon has 8+ real words for 25 of 31 L1 skills. Thin: ff 4, y 4, z 5, zz 3, qu 6, v 6. These need made-up words from the existing generator (`gen_options.py` in Sound Out) and new River renders. |
| Stories | 4 per skill = 124 | 4 per skill = 80 | thin skills (v, y, z, zz, qu, ff) may only reach 1 to 2 each; accept that and say so |
| Hint lines | 31 skill hints + about 25 confusion-pair hints | 20 + about 15 | confusion pairs from `cell` types and Urdu-speaker list (v/w, th, short vowels) |
| Plain reasons (text, for the adult) | same count as hints | same | drafted from the 116 tutor-note common errors in the course |
| Pictures | 124 | 80 | |
| New audio | about 124 stories x 30 words + ~60 hint lines + ~40 made-up words ≈ **25k to 30k characters** [estimate] | about 80 x 55 words ≈ 30k characters [estimate] | most single words already exist as clips |

**Models used:** Claude (writing), own checker + CMUdict (checking), River (voice), FLUX.2 klein + LoRA (pictures). No model at runtime.

**Exit test**
1. Checker proof above passes.
2. Phase 1 library: at least 100 stories pass the checker 100%; human sample has 0 leaks.
3. For each of the 31 L1 skills, `helper.js` returns a drill with at least 6 items; for at least 25 skills it returns a story.
4. A simulated child weak on `i` gets an `i` drill, an `i`-heavy story decodable from its taught set, and the `a`/`i` hint (driver test, 10 profiles, 10 of 10).
5. Owner playtest: a child finishes one "water this flower" round without help and wants another (owner's note).

**Risks:** LLM output breaks spelling rules (report 05: 94 to 98% failure on unusual spellings), so the checker is the product, not the model. Thin skills will not get stories. Story audio needs budget.
**Owed:** voice budget; blind listen if any non-River voice is proposed; ElevenLabs terms; human spot-reader time (about 2 hours for phase 1 [estimate]).

---

### M-E. Read aloud

**What changes for the learner**
1. **"My turn" (first):** on blend and story screens, a mic button. The child says the word or line; the app plays the teacher's model, then the child's own take; the child taps "I said it right" or "Again". No marking. The mic permission is asked in context at the first "my turn", never on night one.
2. **Silent witness (later, only if spikes pass):** a grown-up turns on "listening helper" in the grown-up corner. A confident machine "yes" adds a small cheer and a small positive update to the learner model. Anything else: nothing is shown. Never a gate, never "wrong".

**What is built**

| Item | Where |
|---|---|
| Record, replay, compare (MediaRecorder, in memory only, dropped when the screen closes) | new `engine/app/src/myturn.js`; hooks in `screens/blend.js`, `readtext.js` |
| Self-mark writes an event with `mode: "self"` (weak update) | `learner.js` |
| Witness: lazy-load the model only when switched on; closed list = target + the gate's foils + rule-made misreadings (v/w, th to t/d, short-vowel swaps, dropped final) | new `engine/app/src/witness.js` |
| Privacy screen text updated: "Your voice is never saved or sent. It is played back to you and then dropped." | `privacy.js` |

**Data shape:** event `mode: "self"` or `"witness"`, plus `witness: { verdict: "yes|unsure", p }`. No audio is ever stored.
**Content needed:** none for "my turn". Witness needs the misreading lists (generated from options + lexicon).
**Models used:** Cactus Whistle (primary), Vosk small closed grammar (fallback). See section 4.

**Exit test**
- "My turn": works offline on the test phone; mic denied leaves every screen usable; 0 bytes of audio in IndexedDB or network after a session (driver check).
- Witness ships only if spikes S7 to S10 pass (section 5). If they fail, M-E ends with "my turn" only, and that is a full milestone.
- Owner playtest: child uses "my turn" without being told twice.

**Risks:** Whistle passed "cake" as "take" with 0.83 confidence in the Sound Out spike (adult TTS clips); child speech is untested; Android browser WASM unproven; the engine binary licence is unverified.
**Owed:** consent and 1 hour to record his children for spikes (kept off the repo).

---

### M-F. Grown-up view

**What changes for the adult:** in the grown-up corner, a "Sounds" page per child.

| Section | Shows | Words used |
|---|---|---|
| Top line | letters / words / sentences: which stage the child is on | Winter School and ASER names as small labels (guide only, not a placement) |
| Sounds | three groups: "knows it" (learned + next-day pass), "still growing", "not met yet"; raw counts per sound | never "weak", "fail", "poor" |
| Why | one plain reason per growing sound, from M-D | "mixes up a and i in the middle of words" |
| Next step | one of Advance / Practise / Re-teach, plus the helper button | Winter School decision words |
| Real vs made-up | shown apart, never averaged | "reads made-up words too: real reading, not memory" |
| Taps vs listened | "checked by taps only" badge when no grown-up listened | honest |
| Share | button: plain text, QR code, or printable one-page sheet (with that child's practice words) | adult presses; nothing sent otherwise |

**What is built:** new `engine/app/src/report.js`, `report.css`; print stylesheet; QR from a tiny local encoder (no network). Share text contains no name unless the adult types one.
**Data shape:** computed from `skills` and `events`; nothing new stored.
**Content needed:** report copy (about 40 strings) in kind words, checked with `unslop`; Urdu version reviewed by a native speaker before shipping.
**Models used:** none at runtime. Claude drafts Urdu strings; a native speaker approves.
**Exit test:** for 10 simulated children the page matches the learner model 10 of 10; printable page is one A4 sheet, readable in black and white; text contrast at least 4.5:1; no word from a banned list ("weak", "fail", "bad", "poor", "behind") appears (test). Owner reads one real report of his child and finds it true.
**Risks:** a report from taps only can mislead; the badge must be visible.
**Owed:** owner's read of one real report.

---

### M-G. More students

**What is built (no approval needed)**

| Item | Detail |
|---|---|
| Real URLs | Static pre-rendered pages for `/`, `/teach`, `/sounds/<pattern>`; the app keeps `#/play` routes inside (GitHub Pages has no server rewrite; use a `404.html` redirect or keep the app on hash and make only content pages real) |
| One page per phonics pattern | 101 pages (one per taught skill), each with words, a decodable story, a play-the-sound button, a printable sheet, a link into the right lesson. Text from the M-D pipeline and checked by the same checker. No thin pages. |
| Share cards | Build-time image per milestone ("I learned 12 sounds"), no personal data; WhatsApp-friendly og:image per page |
| Install prompt | `beforeinstallprompt` shown after the first finished lesson, once |
| Printable packs | Per-sound pack from M-D content; per-level story books in black and white |
| Classroom route by teacher phone + paper | "Teacher mode" on one phone: play sounds and stories to the class through the phone speaker; print the per-sound pack; a class tally sheet on paper. No class code, no roster, no data leaves the phone |
| Teach page note | "This order differs from the Quetta Winter School's; both are valid; ask your coordinator." |

**Needs approval (not built until a person says yes)**

| Item | Who approves | Why |
|---|---|---|
| Any Rumi link, class code through Rumi, or Rumi `reading-assessment` hint | owning Rumi team + Kamal's fresh go | production change, other team's feature |
| Linking or showing Winter School lesson plans or placement items | WSP programme owner | internal files |
| Offering Sound Garden stories to WSP rung 6 | WSP programme owner | content rights |
| Any message to a teacher | Kamal's fresh go, pull only | hard rule: never push teachers |
| Any pilot with children in a Taleemabad programme | programme owner + safeguarding contact | children; safeguarding marked missing |
| Class aggregate report to any organisation | Kamal + programme owner | children aggregates only, cells under 10 shown "<10" |

Never: reminders, usage nudges, streak pushes, rankings, supervisor feeds.

**Exit test:** Lighthouse SEO 90+ on 5 sample pages; every pattern page passes the checker; a WhatsApp link shows a picture; install prompt appears once and never again after dismissal; a printed pack is legible on a black-and-white printer (owner check). Counting new learners is not possible (no analytics, by promise); use Search Console impressions and GitHub Pages traffic only **[if the owner agrees; Search Console needs a verified site]**.
**Risks:** without analytics we cannot measure "more students" from inside the app. That is the cost of the privacy promise; keep it.
**Owed:** approval rows above, if wanted.

---

## 4. Model table

Every figure tagged as in report 05 ([checked] = model card or paper seen; [search] = blog or search only; [memory] = not re-checked) or by me.

| Job | Primary | Fallback | Runs where | Learner download | Licence | Spike that must pass first (pass / fail) |
|---|---|---|---|---|---|---|
| Learner model | BKT per skill, fixed priors | plain counters (always kept) | browser, IndexedDB | under 5 KB code [target] | own code | S2: top-3 weak skills match truth at least 80% after 30 answers / under 70% = ship counters only |
| Next item pick | existing Leitner + focus on weak skills | Leitner alone | browser | 0 | own code | none (existing) |
| Spacing | Leitner (sittings) + next-day retrieval | same | browser | 0 | own code | M-B clock test |
| Weakness by sound data | `lexicon_full` align pairs (CMUdict + course GPC table) | course `gpc.json` alone | browser (slim copy) | about 27 KB gzip [checked by me] | CMUdict BSD-2 [checked: source string in file] | none |
| Decodability checker (sound level) | own checker on `lexicon_full` align pairs | letters-only check + human read | build time | 0 | own code | S3: catches mother/put/holding 3 of 3; 0 new false rejects on 111 stories beyond the 17 baselined / any miss = fix before M-D |
| Story and sentence writing | Claude Haiku 4.5, escalate to Sonnet | Qwen3 14B to 32B with logit masking on the spark server | build time | 0 (text, few KB per story) | commercial API; Qwen3 Apache-2.0 [memory] | S4: at least 60% of Claude stories pass the checker within 3 repair rounds; human rating at least 4 of 5 on 20 / under 40% = switch to masked Qwen |
| On-device LLM | **none** | none | n/a | 0 | n/a | n/a (refused: 165 to 335 MB, no WebGPU proof on cheap Android [search]) |
| Teacher voice (words, sentences, stories, hints) | ElevenLabs River, `eleven_v4`, fixed settings | **proposal only:** Kokoro af_river (already ships 4,803 keys by decision 30) or Qwen3-TTS (Apache-2.0 [search], never heard by us) | build time | about 2 to 15 KB per clip, cached as played [checked range in index] | ElevenLabs commercial terms **unchecked** | S5: owner blind listen, 20 minimal pairs + 5 story lines; a non-River voice ships only if the owner cannot tell it from River or prefers it / anything else = River |
| Isolated sounds | the 43 human-picked teacher-style clips | none | static files | existing | as made | none (settled) |
| Clip QA (machine pre-filter, never final) | Whisper two-stage + signal gates, as in Sound Out `88e82d30` | wav2vec2-xlsr phoneme alignment | build time / spark | 0 | MIT [memory]; Apache-2.0 [checked by report 05] | none; human ear is final |
| Read-aloud witness | Cactus Whistle, keyword-biased to target + foils + misreadings | Vosk small, closed grammar | browser WASM, lazy, opt-in | 16.9 MB [checked in Sound Out spike]; Vosk about 40 to 50 MB [memory] | Whistle Apache-2.0 [checked]; engine binary licence **unverified**; Vosk Apache-2.0 [memory] | S7 to S10 below |
| Live phoneme diagnosis | **none** | none | n/a | 0 | n/a | S11 expected to fail; confirms refusal |
| Web Speech API | **not used** | n/a | n/a | n/a | n/a | refused: sends audio to Google by default [search] |
| Pictures | FLUX.2 klein 4B + style LoRA | SDXL 1.0 + LoRA (fits the GTX 1070) | build time, spark | WebP 10 to 15 KB each, lazy [target] | Apache-2.0 [search]; SDXL OpenRAIL [search] | S6: at least 80% need no retry on 100 words; 3 reviewers rate style at least 4 of 5 |
| Urdu helper text | Claude draft + native-speaker review | NLLB-200 first draft, reviewed | build time | small | NLLB-200 licence [memory: CC-BY-NC, check before any use] | S12: native reviewer approves at least 95% of 150 phrases after one edit round |
| Urdu helper audio | human recording | ElevenLabs Urdu (support [memory]) | build time | small | unchecked | owner + native listener |
| Share cards, pattern pages | build-time scripts; Claude text + checker | hand-written | build time | 0 | own code | M-G exit |

---

## 5. Spikes in run order

| # | Spike | Pass | Fail means | Needs |
|---|---|---|---|---|
| S0 | Phone baseline: current site on the test phone, offline, cold start, one full sitting | first page under 3 s on 3G after first visit; no crash in 10 sittings; 60 fps claims checked | fix before M-B | test phone |
| S1 | Event write cost on the phone (1,000 and 10,000 synthetic events) | write under 10 ms; 10k events under 5 MB | batch writes | S0 |
| S2 | BKT simulation, 200 simulated children | top-3 agreement at least 80% after 30 answers | counters only | none |
| S3 | Sound-level checker proof | 3 of 3 known leaks caught; no new false rejects | fix checker | none |
| S4 | Story yield (Claude vs masked Qwen), 50 stories each over 3 skill sets | Claude at least 60% pass in 3 rounds; human 4 of 5 | masked Qwen | API key, spark |
| S5 | Voice blind listen (River vs Kokoro af_river vs Qwen3-TTS) | as in table | River only | owner 20 min |
| S6 | Picture style LoRA | as in table | SDXL + LoRA | spark |
| S7 | Whistle in the test phone's browser | loads under 5 s after first visit; peak page memory under 400 MB; under 1.5 s from end of speech to result; 0 crashes in 20 runs | no witness | S0 |
| S8 | Constrained word check on child speech: 40 CVC words, owner's children + 1 adult, 2 takes, human rater as truth | correct reading accepted at least 90%; wrong reading accepted at most 10% | no witness | consent, S7 |
| S9 | Silence and noise: 100 clips of silence, room noise, chatter | at most 2 accepted as the word | no witness | none |
| S10 | Misreading list value | false accepts fall at least 30% (relative) vs target-only list | drop the list, keep foils | S8 data |
| S11 | Phoneme-level truth (wav2vec2-xlsr vs human labels, 10 confusions) | precision at least 85% on a confusion (expected to fail) | confirms "no live phoneme diagnosis" | S8 data, spark |
| S12 | Urdu phrase review | at least 95% approved after one round | more review rounds | native reviewer |

Note on S8: report 05 asks for 30 children across accents. That is not possible without a programme, which needs approval. The plan runs S8 small (owner's family) and says plainly that a pass on 2 or 3 children is not proof for all learners. The witness stays silent-only for that reason.

---

## 6. What we will not do, and why

| Not doing | Why |
|---|---|
| Paywall, ads, accounts, login, age question | free, no-login promise; children |
| Red X, "wrong", "weak", "fail" to the child | false "wrong" from tap guessing or speech errors teaches the wrong lesson |
| Speech as a gate, or a forced speech pass | no open model reliably judges young South Asian child speech (PEDBench, report 05); owner decision "no speech gate in v1" |
| Live phoneme diagnosis from audio | precision too low (report 05); Whistle cannot judge isolated sounds (Sound Out spike) |
| Cloud audio, Web Speech API, storing any recording | child audio never leaves the device |
| On-device LLM or open AI chat | download size, cheap-phone RAM, safety, still would not obey decodable rules |
| Streaks that reset, streak saves, guilt reminders | never loss-framed (settled) |
| Synthesised isolated sounds; sounds cut from words; driving the voice with a pronunciation dictionary | rejected by the owner (decisions 18 to 21; v1 to v4 sound attempts) |
| A non-River voice without the owner's blind listen | owner's ear is final for audio; machine gates did not replace it |
| Reorder the L1 to L4 letter order to match Winter School | course order is locked so stories stay decodable; WSP order is a question for its owner |
| Analytics or usage tracking to "measure growth" | privacy promise; measure only outside signals (search impressions) |
| Teacher reminders, usage pushes, rankings | hard rule for Taleemabad work |
| Merging `wip/m2` | dead, built for the old architecture |
| Promising sync with Sound Out | forked; fixes come by hand |

---

## 7. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone is the test phone? | The cheapest Android in the house with 2 to 3 GB RAM. Name model and Android version. |
| 2 | Voice for new content: buy more River characters, or blind-listen other voices first? | River for Level 1 and 2 stories and hints (about 55k to 60k characters [estimate]). Rough cost at the rate noted in Sound Out decision 65 ($0.10 to $0.30 per 1k characters [unverified]): about $6 to $18. Re-voicing the existing 4,803 Kokoro clips in River would be about 250k characters [estimate from 300 minutes of audio at 14 characters per second] or about $25 to $75 [unverified]. Recommend: new content in River now; decide the old Kokoro clips after one blind listen. |
| 3 | When can your children play, and how often? | 3 short sessions on 3 different days per milestone (M-B, M-D, M-E), you watching, 3 notes each time. |
| 4 | Placement on first open, or only by "I can read some"? | Only by "I can read some" (your decision 3 stands). |
| 5 | May we record your children reading 40 words for the listening spike, kept on your machine and deleted after? | Yes, with their agreement; or skip and ship "my turn" without the witness. |
| 6 | Ask the Winter School owner about letter order and whether they want our decodable stories? | Yes, ask; build nothing for WSP until they answer. |

---

## 8. Rough size (builder-sessions, not dates)

| Milestone | Size | Biggest unknown |
|---|---|---|
| M-A | 1 to 2 | CI cause |
| M-B | 3 to 4 | migration safety on phones with existing data |
| M-C | 2 to 3 | item bank build from the course markdown |
| M-D | 5 to 7 (pipeline 2 to 3, engine 2, content runs 1 to 2) | story yield for thin skills; voice budget |
| M-E | 2 ("my turn") + 2 to 3 (witness, only if spikes pass) | Whistle on Android browser |
| M-F | 2 | kind copy and Urdu review |
| M-G | 4 to 6 | real URLs on GitHub Pages; 101 pattern pages |
| Spikes S0 to S12 | 3 to 4 total, spread across milestones | owner time |

Total: about 22 to 31 builder-sessions, plus owner time in section 1.3.

---

## 9. Disagreements with the lead

1. **Kokoro is not simply "rejected".** Hard evidence: Sound Out decision 30 (2026-10-10, the owner's own answer) chose Kokoro "af_river" for easy L2 to L7 clips, and 4,803 of 9,105 clip keys in Sound Garden's `audio_index.json` are Kokoro (`src: local`, about 300 minutes). I kept the lead's rule (any non-River voice for **new** clips needs the owner's blind listen, with all-River cost shown), but the honest comparison is "extend the current hybrid" vs "all River, including re-voicing what already ships". Both costs are in question 2.
2. **The fork base is not one commit.** `engine/VERSION` says `3283e35`, but the engine and audio were synced from Sound Out `88e82d30` on 2026-10-14 and v5 sounds on 2026-10-16. 66 entries differ today, not about 50. M-A records the real base.
3. **Placement must stay opt-in.** Owner decision 3 (2026-10-05): night one is a lesson, placement is an opt-in "I can read some" skip. The lead's M-C keeps the course test and the 90% rule; I kept both but made it opt-in and tap-adapted, because Stages 1 and 4 need a listener and the test has five stages, not six.
4. **Move cheap SEO hygiene into M-A.** og:image, canonical, robots.txt and sitemap.xml are under an hour and fix a broken WhatsApp preview today. The rest of M-G stays last. Small point; drop it if the lead wants M-A strictly about truth.
5. **"Made-up words in checks" is already built.** The new work is scoring real and made-up apart per skill. I changed the wording, not the scope.
