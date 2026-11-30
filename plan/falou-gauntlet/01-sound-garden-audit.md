# Sound Garden audit, 2026-11-30

Read-only audit of `~/Documents/free_work/sound-garden`, branch `master` (HEAD `e3cc05e`, 2026-10-16). I read code, ran `npm test` (33 pass) and `npm run gates` (all green), and checked the live site. `wip/m2` was read with `git show` only.

**How to read the labels.** VERIFIED = I saw it in code, data files or a command. DOCS-ONLY = I read it in a plan, README or PROGRESS file and did not check it.

Short answer to the question that matters most: **the site cannot tell where a child is weak. It records almost nothing per child, and nobody can read what it does record, because it never leaves the phone.** Details in section 3.

---

## 1. What is built and works today

The app is a copy of a course engine ("engine/") from a sibling project, with a Sound Garden skin on top ("engine-overlay/", "src/"). Hash routes: `#/` landing, `#/play` app, `#/teach` teacher page.

| Area | State | Evidence |
|---|---|---|
| Levels playable | L1: 14 lessons. L2-L4: 48 lessons (14+18+16) through `engine/content/levels/L2-4.json`. L5-L7: 46 lessons as "practice sessions" (47 files in `engine/content/sessions/`). Gated lessons total 62, matching the decodable gate ("62 lessons"). | VERIFIED: `content.js`, `levels.js`, lesson/bundle JSON, `screens/session/index.js` |
| L5-L7 are NOT the same kind of lesson | They have no tap-gate, no `appSittings`. They are read-text, word-parts and self-mark screens. Result saved as `prog.practice[id] = {done, at, check}`. | VERIFIED: `lessons/L5.03.json` has `appSittings: null`; `screens/session/run.js:65` |
| Activity types | hear / meet-a-sound (5 steps) / trace letter / blend (say it, helper judges) / spell letters and words / tricky (heart) words / read text (tap word to hear its sounds) / listen / tap-gate "read it, pick what it says" (2x2 grid of foils) / mastery check / Level 2-4 teach, rule, attack, check screens / Sound it out (build, split, say) / Practice hub / printable PDFs | VERIFIED: `session.js`, `screens/*.js`, `gate.js`, `sayit.js` |
| Tracks | A = child with Sprig. B = grown-up, calm, no mascot. | VERIFIED: `onboarding.js`, `session.js` |
| Audio coverage | Index has 9,105 clip keys. Every one has a file on disk (0 missing). All keys listed for L2, L3, L4 are in the index. A sample of 917 session keys for L5-L7 are all in the index. Files on disk: 7,994 (about 78 MB). | VERIFIED by script on `audio_index.json` and `public/audio/` |
| Audio: stale notes | `audio_needed_l5_7.json` still says "NOTHING is rendered" and `audio_still_needed.json` lists 0 clips. The first is out of date (the audio exists). The README number "7,925 clips" and VERIFY-REPORT "7,909" both differ from the 7,994 on disk. | VERIFIED |
| Audio quality (open) | 43 isolated sounds replaced 2026-10-16 with teacher-style set. `v` still provisional. 65-clip sample never heard. 26 clips of 21 words still fail the speech checker. Some scripts say "slash", "equals" aloud. Weak sounds on phone speakers: ng n m v w l z. | DOCS-ONLY: `TODO.md`, `README.md` |
| Mascot Sprig | Spring-driven SVG rig, moods, poses, hop, poke, calm-motion switch. 33 unit tests pass. | VERIFIED: `src/sprig/sprig.js`, `npm test` |
| Progression / garden | Plant per lesson (seed, sprout, bloom), stickers, village pieces, garden Home scene, celebration. No hearts, no streak number. | VERIFIED: `session.js` (stickers never withheld), `garden-scene.js`, `home.js` |
| Persistence | IndexedDB `sound-garden` v1: stores `settings`, `profiles`, `progress`, `cards`. localStorage: calm motion, grown-up gate lockout, first-demo flag. Several profiles per device. | VERIFIED: `db.js`, `grownup.js`, `gate.js` |
| PWA / offline | `sw.js` (cache `sg-v1`): pages network-first, audio/img/pdf cache-first, audio cached as played, optional prefetch of core clips. Manifest with 192/512 icons, `start_url ./#/play`. Install only via the browser menu. | VERIFIED: `public/sw.js`, `manifest.webmanifest`. Offline run (`check_offline.py`) was not re-run since VERIFY-REPORT skipped it |
| Analytics | None, by promise. The privacy screen says "no analytics and no tracking". No network call to any server except static files. | VERIFIED: `privacy.js:49`, grep for fetch/beacon/analytics |
| Live site | https://orenda-project.github.io/sound-garden/ returns 200, title correct, `sw.js` 200. Pages workflow green at HEAD. | VERIFIED with curl and `gh run list` |
| CI | `ci` workflow is RED on master since 2026-10-16: fails at `check_ph_keys.py`. The same script passes on my machine, so the CI environment differs. The `port-sound-out` branch also failed on 2026-11-28 (I did not open the reason). | VERIFIED: `gh run view 38883111085` |
| Android app | Not started. No `android/` folder, no `capacitor.config`. Only three Capacitor shims in `src/shims/`. | VERIFIED |
| Plan docs are old | `plan/PROGRESS.md` stops at 2026-10-09. `TODO.md` is dated 2026-10-14 and still lists "put the site live" as open, but the site is live. Treat these as stale. | VERIFIED |

---

## 2. What is on `wip/m2`

- Two commits on 2026-10-09, 5 minutes after the merge base (`8dcae1a`). Message: "stopped by Kamal 2026-10-09; untested, not deployed". Diff vs merge base: 80 files, mostly screenshots and audio, plus 11 real files (about 450 lines): `src/levels/{enter,practice,strip,garden-data}.js`, `levels.css`, `tools/levels_build.py`, `tools/drive_m2.py`, `tools/make_garden_data.py`, a router hook.
- It was written for the **old** `src/` architecture (own `src/engine`, `src/mascot`, `store.js`). Master later switched to the copied-engine design (`engine/`), and that design already plays L2-L7. So `wip/m2` is **dead and superseded**. Master has no `src/levels/`.
- Only ideas worth keeping: a "Sounds being recorded, come back soon" soft screen for unfinished levels, an "audio coming" pill, and the rule "L5-7 ship as practice, no gate". Master already does the last one. Do not merge it.
- Other branches in the repo: `brag-video`, `port-sound-out`, `scrub-names` (each has its own worktree) and a leftover agent worktree. Not part of the question, but they add clutter.

---

## 3. What per-learner data is recorded (the key section)

Everything below is VERIFIED in code (`session.js`, `scheduler.js`, `gate.js`, `db.js`).

**Stored on the device (IndexedDB):**

| Where | Fields | Grain |
|---|---|---|
| `profiles` | id, track (A or B), auto name "Child 1", avatar, createdAt | per learner |
| `progress.sittings[key]` | done, passed, correct, judged, at (time), check result, reteach count, attempts, mode (`tap` or `helper`), parked, provisional | **one summary per sitting** (for example 4 of 5 right). The last run overwrites the counts. |
| `progress.lessons[id]` | state (checked, still_learning, parked), correct, judged | per lesson |
| `progress.days`, `sittingCount`, `stickers`, `village`, `words` | days practised, count, rewards, words met | per learner |
| `progress.practice[id]` | done, time, check | L5-L7 |
| `progress.helperFlag` | last lesson parked after two failed checks | one flag |
| `cards` (Leitner) | per learner and **per item**: `box` 1-5, `wrongRun`, `due` (in sittings) | per item, current state only |

Items that get a card: `letter:x`, real and pseudo words from gates, `spell:word`, `namesound:x`, `bdpq:x`, `oral:*`, `say:word` (helper-judged). So the app does keep a **current strength for each letter and word item**. That is the one real per-item signal.

**Not recorded (verified absent):**
- Which wrong foil the child picked. The gate builds each foil with a type (`onset`, `vowel`, `onset+vowel`, `final`, `coda`, ...) in `options.json`, which is exactly the data needed to say "confuses short a and i". It is only pushed to `window.__engine.trace` through `mark('gate-answer', {cell, ...})`. That array lives in memory and is lost on reload. Nothing reads it in the product.
- Time to answer, hesitation, replays, hint use. Only `at` (sitting end time).
- Attempt history per item. A card holds only the box and the current wrong run. No list of past tries.
- Per sound (GPC) rollups. A word card is never split into its letters-to-sounds (`lexicon.json` has them: `g` and `p` arrays). So "weak on `th`" cannot be computed today.
- Timeouts are not judged on attempt 1. Reading (`read.js`) and listening steps record nothing at all.
- Any link between the learner and a grown-up. There is no account, no export, no sync, no teacher view. The only grown-up output is the "parked lesson" note and the "For grown-ups" guide (behind a 2-second hold and a sum).

**Answer: no.** Today the site can say "this child passed sitting X with 4 of 5". It can say "item `letter:b` is in box 2". It cannot say "weak on short vowels" or "mixes up b and d", and no one but the child's own device could ever see it.

**Tap-only caveat.** The app never hears the child (`mode: 'tap'` means recognition by tapping). Only helper mode (a grown-up taps "said it right / not yet") judges the voice. Results from tap-only mode are marked provisional.

---

## 4. Content path: single sounds to a story

| Stage | Where | State |
|---|---|---|
| 43 sounds, one per sitting (Track A), hear, meet, trace | L1.01 onward | Built, voiced |
| Blend sounds into words (real plus made-up "alien" words) | every L1 sitting with `blend` | Built. Tap-gate scored. |
| Spell words from sounds | `spell` step | Built |
| Heart (tricky) words | `tricky` step | Built |
| Short decodable text, tap-to-hear | `read` step. First text appears at **L1.08** ("Sam ran. Mom ran. The sun is hot.") | Built but **not scored**. No question asked in the app is checked. |
| Listen passage | `listen` step. Example L1.08 passage is an adult-level "Morning Rotation" text | Built, audio only, not scored |
| Level mastery check | end of each of L1-L4 | Built, scored |
| Spelling rules, vowel teams, suffixes, syllables | L2 (digraphs), L3 (VCe, vowel teams), L4 (r-controlled, diphthongs) | Built: 48 gated lessons, 2,282 words checked by the decodable gate |
| Connected story reading | L2-L4 `R` sitting shows a story (example L4.06 "Loud Clouds, Slow Cows") | Built, tap-to-hear, not scored |
| L5-L7: word parts, knowledge texts, text structures, reciprocal reading | practice sessions | Built as self-marked practice. Different goal (comprehension) and a different, slower style. |

**Where it stops.** The decodable path is real up to L4. After that the app has comprehension practice that the learner marks themself. Never built (listed in `TODO.md`): **placement test, word chains, sentence dictation.** There is also no scored sentence or story reading in the app (the child is never asked to read a sentence and have it checked), no oral-reading check except helper mode, and no story library for repeat reading. 17 words in L1-L4 use letter patterns not yet taught (baselined).

---

## 5. Growth and acquisition

| Item | State | Evidence |
|---|---|---|
| Landing page with hero, FAQ, sounds, downloads | Built, fast (about 97 KB gzip) | VERIFIED |
| `<title>`, meta description, og:title, og:description | Present | VERIFIED `index.html` |
| `og:image`, `twitter:` tags, canonical, JSON-LD, `robots.txt`, `sitemap.xml` | **All missing** (robots returns 404). A shared link shows no picture. | VERIFIED |
| SEO structure | Hash routes mean the whole site is one indexable URL. The teacher pages and lesson pages cannot rank. | VERIFIED |
| Share button (WhatsApp, link, "send to a friend") | **None.** The only `navigator.share` call is for PDFs, and only inside a native app that does not exist. | VERIFIED `practice.js:13` |
| Install prompt (`beforeinstallprompt`) | None. Install is by browser menu only. | VERIFIED |
| Reminder `.ics`, garden code export | Promised in PROGRESS (03-progression) and **not in code** | VERIFIED by grep: no match |
| Teacher / parent mode | A static guide plus printable practice PDFs per lesson (`public/practice/`, 117 files) and an 8-page teach guide. A "For grown-ups" corner behind a hold-and-sum gate. No dashboard. | VERIFIED |
| Classroom code, class list, roster | None | VERIFIED |
| Share copy and launch video | Brag video made, critics scored it 6.0 and 6.5 of 10. Not attached to a release. | DOCS-ONLY `TODO.md` |
| Store listing | Not started | DOCS-ONLY |

---

## 6. Open items the plans say are owed or blocked

From `TODO.md` (2026-10-14), `plan/VERIFY-REPORT.md` (2026-10-14), `plan/SITE-VERDICT.md`. All DOCS-ONLY unless marked.

- Ship: Android Capacitor shell, debug APK on emulator, store pack, scrub the old project name from git history (needs a force-push; undecided). Site live item is already done.
- Verify: `check_failed_check`, `drive_levels` L2-L4, console-error crawl at 390 and 1280; one blank lesson-1 picture in the artifact preview; real claude.ai viewer test; real phone test for 60 fps, install, offline. Master CI red (VERIFIED).
- Sounds: pick `v`; listen to the 65-clip sample; fix 26 weak word clips; rewrite scripts that say symbols aloud.
- Look: lesson screens look static next to Duolingo ABC and Teach Your Monster (blind critics split or lost); Sprig hop has no landing impact (Cookling wins); night theme; reload mid-lesson lands on Home; shared lesson link needs a profile on that device first.
- Teaching: "Meet a sound" got NEEDS WORK from the phonics critic (picture only on step 1, step 4 never checks the sound was made, s/z pick uses an untaught z); L5-7 practice sheets thin; placement test, word chains, sentence dictation not built.
- Brag video fixes and vertical cut.
- Owner-gated: the plan says the real gate is Kamal plus kids playtest. No record of that playtest happening. **Phone spike pending since 2026-10-09 ("name the Android test phone").**

---

## 7. The 10 biggest gaps against the goal ("more students, know where each student is weak, send each a custom helper")

Ranked by how much they block the goal.

| # | Gap | Why it matters |
|---|---|---|
| 1 | **No weakness data per sound.** Per-item cards exist but are never rolled up to letter-sound (GPC), never record which foil was picked, timing, or attempt history. `gate-answer` with `cell` is thrown away on reload. | The core promise "know where each student is weak" cannot be met. This is the cheapest high-value fix: the foil types and the word-to-sound maps already exist in content. |
| 2 | **Data never leaves the device and the privacy promise says it never will.** No account, no sync, no export, no cross-device, no teacher view. | A helper, teacher or parent cannot see anything. Any plan that sends data needs a new consent design that still fits "no login, no ads, children's data" rules. |
| 3 | **No "custom helper" engine.** Nothing turns weak spots into a next action. The Leitner boxes pick review items, but nothing targets a confused pair, builds a custom practice sheet or message, or tells a grown-up what to do. Only one flag exists (parked lesson). | The third half of the goal does not exist yet. |
| 4 | **No placement test.** Everyone starts at sound 1. Older learners and children who already know letters are bored or lost, and the site learns nothing about a new child in the first minute. | Hurts retention and also leaves the first weakness map empty. |
| 5 | **No sharing, no installable prompt, no SEO.** No og:image, robots, sitemap, canonical, share button or install prompt. Hash routes give one URL. | "Get more students" has no loop at all. A WhatsApp link preview shows no image. |
| 6 | **No teacher or classroom layer.** No class code, roster, progress view or assignment. The teacher page is static PDFs. | Teachers are the main way a free reading app reaches many children at once. |
| 7 | **Reading connected text is never checked.** The read and listen steps are unscored. Sentence dictation and word chains are not built. The path from words to sentences to a story has no assessed step after L1 blending. | The child's real skill (reading a sentence aloud) is the one thing not measured. |
| 8 | **Tap-only recognition.** The app never hears the child. Only a listening grown-up in helper mode can judge speech. | Weak sounds the child cannot say are invisible. Needs on-device speech check or a grown-up flow, with its privacy cost. |
| 9 | **L5-L7 are self-marked and a different product.** Not decodable-gated, answers not checked, 46 lessons of comprehension practice with the same picture of "done". | Inflates the headline "108 lessons, 7 levels" while the diagnosable part is L1-L4 (62 lessons). |
| 10 | **Reliability and trust gaps.** CI red since 2026-10-16; no Android app; no real-phone or real-child test on record; audio-quality items open; plan docs 6 weeks stale; headline numbers (clips, levels) disagree between files. | Cannot grow a user base safely or measure anything until a real device and real children have used it. |

Notes for the next plan: the cheapest first step is item 1, because it is local-only and needs no privacy change. Items 2, 3 and 6 all need one decision first: what data may leave the device, with whose consent, and where it goes.
