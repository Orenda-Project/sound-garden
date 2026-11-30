# Sound Garden: next phase plan (v5, final paper revision)

Date: 2026-11-30. This plan stands alone. v1 to v4 are kept unchanged beside it.
Inputs: reports 01 to 05, PLAN-v1 to v4, critics rounds 1 to 4, the lead's rulings, the coordinator's verified Whistle facts, Chrome's Prompt API page (fetched 2026-11-30), and my own checks of the repo (marked **[checked]**). **[unverified]** = nobody has checked it. **[memory]** = known from before, not re-checked. **[estimate]** = a planning number.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns."

## How to read this plan

| Milestones | Depth |
|---|---|
| M1a, M1b, M2, M3 (all parts) | **Specified as far as the repo could be checked on paper.** Files, lines, rules, data shapes and exit tests are named. |
| M4 to M12 | **Direction depth:** direction, data, exit test, risks. |

Four rounds of review showed that a paper plan cannot remove every builder question. So for **every** milestone, M1a included, **the first builder task is to turn its section into a build spec verified by running the code**, and that spec gets a critic pass before code is written.

Names used:
- **Sound Out decision (N)** = entry N in `~/Documents/free_work/sound-out/plan/decisions.tsv`. (3) 2026-10-05: night one is a lesson; placement is an opt-in "I can read some" skip (lead call, adopted). (14) 2026-10-06: new sounds capped at 2 per calendar day; "learned" needs a next-day retrieval (lead call, adopted). (18) owner: ElevenLabs River voice, Kokoro dropped. (30) owner: hybrid, Kokoro for easy Level 2 to 7 clips.
- **Track A** = child look (Sprig mascot). **Track B** = plain look (no mascot, fewer, longer sittings). These words never appear on screen.

### Three rules used the same way everywhere

| Rule | The one truth |
|---|---|
| **New sounds per day** | At most **2 new sounds a day**. One exception: a single sitting that by itself brings 3 or 4 new sounds may run as the **only** new-sound sitting that day. Spellings of a sound already met (k and ck after c; ff, ll, ss, zz; doubled letters; x = k+s; qu = k+w) do not count. Sittings with 3 or 4: Track B's Level 1 teaching sittings (e.g. L1.02: s, a, t), and for both tracks L3.03 (3) and L4.11 (4) [checked]. The adult can lift the limit (setting behind the written sum). Source of the 2: Sound Out decision (14), a design decision, not evidence. |
| **Where "My turn" appears** | Once per sitting, right after the **first** `meet`, `blend` or `read` step of that sitting. Sittings with none of these (check, listen, mastery, attack-check, and the L1.01 oral games) have no My turn. So every lesson from L1.02 to L4.14 has it except the two mastery lessons L2.14 and L3.18; L1.01, L4.15 and L4.16 do not either [checked]. Before M2, nothing is recorded; lesson 1 only asks the child to say sounds aloud. |
| **The 20-word check** | For **every** learner. The learner takes it once, at the end of their **third finished lesson**, or at the end of placement for anyone who places. Tiles and read-and-pick only, no listener needed. Results are shown **only** in the grown-up area. **28 days later** the grown-up area offers the same 20 words again and shows both results side by side. Built in M4 (first run) and M9 (the repeat and the comparison). |

---

## What changed since v4, and which critic caused it

| Change | Caused by |
|---|---|
| The "a builder can start with no questions" claim is removed; every milestone starts by turning its section into a verified build spec | Lead ruling 1; build critic r4 |
| All 17 contradictions fixed (list below); three rules above used everywhere | Loop critic r4 §3; lead ruling 2 |
| Size gate keeps the existing `manifest: 'asset-manifest.json'` (v4's `build.manifest: true` would have moved the file and broken `sw.js` and the build id) | Build critic r4 correction 1 |
| `facts.py` uses exact phrase patterns that pass on this repo (v4's would fail on `landing.js:100` "14 lessons" and `README.md:98` "about 105 MB") and says how each fact is computed | Build critic r4 correction 2 |
| New tests are Python (`pytest` + Playwright for Python, already needed for the checkers); full list of new CI steps | Build critic r4 corrections 7, 8 |
| Old audio cache is **adopted by name**, not copied: `sg-v1` becomes the media cache, so storage never doubles | Build critic r4 correction 6 |
| No release tags exist; the database-version test compares with `origin/master` | Build critic r4 correction 5 |
| Update path stated honestly: page code updates on the next load; worker changes wait; a waiting worker is activated from Home and the page reloads; first-visit clips are not cached until the second load | Build critic r4 corrections 15, 16 |
| Exit tests 3 to 7 of M1a rewritten as the critic gave them | Build critic r4 §1 |
| River voice budget is owed **before M1b** (M1b and M2 need new spoken lines); text-only fallback stated | Build critic r4 correction 9 |
| My turn hook named (`session.js` step loop, line 122); `audio.js` gets `playBlob()` | Build critic r4 correction 12 |
| `skills` record shape defined; `learner.js` built in M3b-2; three version numbers renamed apart | Build critic r4 correction 10 |
| `session.js:104` `if (!r.judged) return;` changed so timeouts are recorded | Build critic r4 correction 11 |
| Second tries are recorded but carry no evidence (they are informed) | Build critic r4 correction 20 |
| Misreading-pool count has a named script and two stated definitions (313 or 334) | Build critic r4 correction 18 |
| `x` and `qu` skill mapping stated | Build critic r4 correction 23 |
| M8 typing needs a `check_finch.py` change; M11 offline page needs a worker change | Build critic r4 corrections 24, 25 |
| Next-day warm-up uses the most recent earlier day with new items | Build critic r4 correction 26 |
| The "Oops" label on wrong picks (`path.css:25`) added to M1b — missed by v4 and both critics | My reread |
| "Where we still lose" adds retention and variety, adult content, interface language, the 45-child class, River vs children's accents, the day limit as a design choice | Loop critic r4 §5; lead ruling 4 |
| Two cheap variety proposals using what exists | Lead ruling 4 |
| M8 whole-class screen described; daily check load stated honestly | Loop critic r4 person 3; lead ruling 5 |
| "Start here" section at the end | Lead ruling 7 |

### The 17 contradictions and how each was fixed

| # | Contradiction (loop critic r4) | Fix |
|---|---|---|
| 1 | My turn "in every lesson" vs "after blend and one story line" | One rule (top table): after the first meet, blend or read of each sitting; lessons without one are named |
| 2 | "Speak from minute one: same as Falou, from M2" | Parity claim removed; lesson 1 asks the child to say sounds; recording only from M2 and not in L1.01 |
| 3 | Day cap "2" vs M3c allowing 3 or 4 | One rule (top table), with the exception stated everywhere |
| 4 | `.record(` "15 in 11 files" | 15 calls in **10** files [checked] |
| 5 | Grown-up door: hold or tap, half a second or 3 | Press and hold the grown-up icon: at 0.5 s it says "For grown-ups. Keep holding."; at 3 s it opens |
| 6 | Two spellings of the spoken line | One string: "For grown-ups. Keep holding." |
| 7 | "A grown-up" on "the first screen" | It is on the second screen, "Who is reading?" |
| 8 | "One picture question first, then a sound" | Summary says: Play, then "Who is reading?", then the first lesson |
| 9 | "No typing" vs M8 nicknames | "No typing for learners"; M8's optional nickname is in the grown-up area only |
| 10 | 20-word check: when and who | One rule (top table) |
| 11 | 4-week check under "M4/M5" | M4 first run, M9 repeat and comparison; M5 shows the first result only |
| 12 | "I can read some" on "all three cards" | A fourth, smaller button under the three cards (icon + words, spoken) |
| 13 | "Flowers" button on the day-limit screen before M6b | Day-limit screen (M3c) has Stories and Sound it out; Flowers is added in M6b |
| 14 | Progress line "Last lesson of Level 4" | It continues into the Level 5 to 7 practice; ends with "You have finished every lesson." |
| 15 | Install under "what the grown-up will see" | Install is on the landing screen for everyone |
| 16 | Track B has no mascot, but My turn shows Sprig | Track A pre-screen uses Sprig's existing `listening` pose (`buddy.js:8` [checked]); Track B shows the mic icon only |
| 17 | Helper "about 2 minutes" stated as fact | "about 2 minutes [estimate, untested]" everywhere |

---

## 0. One-page summary

**What the learner will feel**
- No sign-up, no paywall, no typing for learners. The landing screen has Play and Install. Then one picture question, "Who is reading?" (A child / Older child (9+) / A grown-up, each spoken on a short hold). Then the first lesson.
- Lesson 1 asks the child to say sounds aloud. From M2, "My turn" records the child after the first meet, blend or read step of each sitting: the teacher plays, the child's own take plays, then the child taps "I said it right" or "Again". That tap is the child's own judgement; nothing checks it.
- Every turn closes in a way tied to what happened (section 3.2). A right tap or build lights the word's letters and plays it with praise. A wrong pick fades grey and the sounds are shown. My turn praises the child for listening to themselves, not for being right.
- The end-of-lesson screen names the next three lessons (M2).
- At most 2 new sounds a day (one exception, top table).
- From M4, an opt-in "I can read some" button starts a short tap-and-tile check and places the learner, in the plain look. Before M4 everyone starts at lesson 1.
- From M6b, shaky sounds come back as "flowers to water": about 2 minutes of teaching [estimate, untested], then an optional story.

**What the grown-up will see**
- A grown-up learner taps "A grown-up" and gets the plain look and a calm screen (exists today).
- A supervising adult opens the grown-up area by press-and-hold on the grown-up icon (from M5). Settings, lifting the day limit and outside links stay behind the written sum, which also reads itself aloud.
- From M5: counts by sound with "heard", "built", "tapped" kept apart, and the first 20-word check result. From M9: reasons, a next step, and the 28-day repeat beside the first result.
- From M7: "Listen with me": hear the teacher's word, compare, and if different pick what the child said. A different accent is not a mistake.
- A printed QR card and a "how to start" sheet (M1b).

**Order**

| # | Milestone | Depth | Exit in one line |
|---|---|---|---|
| M1a | CI, offline cache, size gate, facts, one source folder | specified | CI green; deploy only after CI; audio survives deploys; `#/play` size gated |
| M1b | What people see first | specified | No red or "Oops"; L5 to L7 labelled; share preview; QR card and sheet; in-app bar; older-child card; install |
| M2 | Speak and close | specified | My turn per the top rule; every turn type closes per 3.2; progress line |
| M3a | Skills from the app lexicon | specified | 101 skills; every target and story word mapped |
| M3b-1 | Database upgrade and backfill | specified | Live v1 fixture survives; backfill rebuildable |
| M3b-2 | Hooks: gate, spell, warm; `learner.js` | specified | Every graded pick in these screens gives one event |
| M3b-3 | Hooks: the other screens | specified | Same for the rest |
| M3c | Local day, day limit, next-day warm-up | specified | Local date everywhere; the day rule for both tracks |
| M4 | Placement (opt-in) + first 20-word check | direction | Places at the first point under 90% |
| M5 | Thin grown-up view | direction | Counts by sound; first 20-word result |
| M6a | Stories checked, questions | direction | Extended checker, 220 questions |
| M6b | Helper | direction | Four teaching steps + optional story |
| M7 | Listen with me | direction | Heard evidence, misreading pick, accent guard |
| M8 | One-phone classroom | direction | Many children on one phone |
| M9 | Full report + 28-day repeat | direction | Reasons, next step, before and after |
| M10 | Stories for thin sounds | direction | v, y, z, zz, qu, ff first |
| M11 | Pattern pages (a bet) | direction | Real prerendered pages |
| M12a | Listening witness (Whistle) | direction | After W0 and S7 to S10; never marks wrong |
| M12b | Local language model (big screen) | direction | After BS1 to BS6 |

**Child gate:** from M2 on, a milestone is "done" when a real child has used it on the named test phone. Until the phone is named, milestones can be built but not done. The next milestone may be built against fixtures while the child plays.

---

## 1. Ground truth

### 1.1 Facts checked in the repo

| Fact | Evidence |
|---|---|
| `.record(` calls: **15 in 10 files**: `session.js:130`; `screens/attack.js:96`; `screens/spell.js:36,79`; `screens/check.js:42`; `screens/l1mastery.js:69`; `screens/l1review.js:40,63`; `screens/warm.js:35`; `screens/levelcheck.js:39`; `screens/l1oral.js:41,53,68`; `screens/blend.js:56,61` (all under `engine/app/src/`) | [checked]; build critic r4 agrees on 15 |
| `record()` definition at `session.js:103`; its first line `if (!r.judged) return;` drops unjudged results | [checked] |
| `choice()` in `screens/l1steps.js:26` (oral, name-sound, b/d/p/q) emits `mark('l1-pick')`, returns no pick or position | [checked] |
| `gate()` returns `{judged, correct, attempts}`; timeout returns `{judged: attempt > 1, correct: first ?? false, timeout: true}` | [checked] `gate.js:135,145,160` |
| Sitting steps run in the loop at `session.js:122` (`for (const st of sitting.steps)`); step names in the data: spell, blend, warm, listen, read, check, teach, tricky, rule, hear, meet, trace, mastery, attack, attackcheck | [checked] |
| `audio.js` exports `play(key)` (index keys only), `stop()`, `mark()`, `has()`; no way to play a blob URL | [checked] |
| UTC dates at `session.js:165`, `onboarding.js:236`, `screens/session/run.js:67` | [checked] |
| "A grown-up" card creates a Track B learner profile "Grown-up N" and a calm screen "Welcome. Let's start with the first sound." | [checked] `onboarding.js:66-72,166-174` |
| Sprig has a `listening` pose | [checked] `buddy.js:8` |
| App lexicon: 2,106 words with `g` and `p`. Options: 1,292 entries, 1,252 distinct targets (first kept, `content.js:31`); 338 made-up targets | [checked]; build critic r4 agrees |
| Skills: 31 (L1 `gpc.json`) + 20 + 24 + 26 (`levels/L2-4.json` `g2p`) = 101 | [checked] sizes of the four maps |
| Stories: 111 texts in the data, 7,820 words, max 145; L1.02's A text is 3 words, so **110 are used as stories**. "111" is never shown to users | [checked] |
| Audio: 9,105 keys, **7,909 distinct files** | [checked] |
| `vite.config.js:9` already has `manifest: 'asset-manifest.json'`; `vite.config.js:10` vitest includes `engine-overlay/**/*.test.js` | [checked] |
| Wrong-pick styling: `.opt.wrong` in `style.css:106`, `motion.css:58-59` (shake), **`path.css:25` (`::after { content: 'Oops' }`), `path.css:26-27,36`**; `.tilebtn.wrong` `style.css:116`; `.slot.wrong` `style.css:119` (`--bad`); `.fb.oops` `motion.css:62`. `style.css:312` uses `--oops` as a **position colour** on purpose | [checked] |
| Wrong colour defined in three places: `engine/app/src/tokens.css:25,49` (`--oops`), `engine/app/src/garden.css:11,20` (Sound Garden's skin, `--oops #A84A07`), `src/tokens.css:4` (`--wrong`, landing) | [checked] |
| Service worker: one cache `sg-v1` for code and media; `skipWaiting` + `clients.claim`; activate deletes every cache not named `sg-v1`; `STATIC` regex includes `/assets/`; failed navigations answered with `./index.html` | [checked] `public/sw.js` |
| `engine-overlay/` 10 files byte-identical to `engine/app/src` | [checked]; build critic r4 agrees |
| CI: Python 3.12, Node 20; `check_ph_keys.py` fails at import of `playwright`; `check_practice_links.py` and `vitest` never ran since | [checked] + build critic r3 |
| No git tags exist | build critic r4 (`git tag` empty) |
| `#/play` first load on a scratch build: about 560 to 600 KB gzip incl. fonts | build critic r3 measured |
| `check_finch.py` blocks absolute `fetch('https://…')` and child-reachable text input outside Sound it out | [checked] line 14; build critic r4 |
| Number phrases in docs: `README.md:7` "43 letter sounds", `:62` "Levels 1-7 (108 lessons) … 7,925 voiced clips (about 78 MB", `:98` "the 7,925 voice clips (78 MB)" and "about 105 MB"; `index.html:8` "43 sounds, 7 levels, 108 lessons"; `src/ui/landing.js:87` "Seven levels, 108 lessons", `:91` "The 43 sounds", `:92` "English has 43 sounds", `:100` "All 14 lessons" (Level 1 PDF, not a fact) | [checked] |

### 1.2 Chrome's built-in model
Prompt API page (updated 2026-10-21): web at Chrome 148; ChromeOS only on Chromebook Plus; 22 GB free; more than 4 GB VRAM or 16 GB RAM and 4 cores; not Android. Whether "148" means stable for all pages: [unverified].

### 1.3 Cactus Whistle (verified by the coordinator)
16.9 MB; weights and engine incl. runtime binaries Apache-2.0; English and six European languages, no Urdu; word timestamps; keyword biasing; browser build and in-browser demo; 16 kHz mono; quiet clips return empty. Not stated: accuracy on children or accents, ChromeOS, WebGPU, streaming, phonemes, speed beyond an Apple M4 Pro. Earlier Sound Out spike: "cake" accepted as "take" at 0.83 (adult TTS).

---

## 2. Bars and where we still lose

| Bar | What its pages say (as fetched by critics) | What we take |
|---|---|---|
| Falou | speak from minute one, scored speech, situations, videos, streak, paywalls, red X | speak in every teaching sitting; close every turn; no paywall, no red |
| Amira | listens to the child read; notes read correctly, skipped, changed; "differentiated lesson plans". Names no error categories or detection rule. "Moderate", +0.15, 15,602 students: search result only, page not opened. +0.64 belongs to its predecessor Project LISTEN | a person hears the child; errors feed practice |
| Read Along | help page: works without Wi-Fi after download; uses Google speech recognition and text-to-speech; does not say where voice is processed; does not publish a sound-level diagnosis | free, offline after download |
| Teach Your Monster | struggling graphemes repeated more often (seen by the round-2 critic on `?p=917`; not re-checked in round 3); account need not shown | missed sounds come back more often |

### Where we still lose, and why we accept it

| We lose on | To whom | Why we accept it now |
|---|---|---|
| **Retention and variety**: every turn is a tap, a build or My turn; nothing gives a reason to come back beyond the garden and the progress line | Falou (videos, situations, streak) | no video budget, no new art. Two cheap proposals below |
| Sound-level evidence from the child's own voice | Amira | machine judging of child speech is unshown; a person's ear is the best we can check |
| Needing a second person for the strongest evidence | Read Along, Teach Your Monster (they work alone; Teach Your Monster's claim not re-checked) | taps and tiles work alone; the report says what they cannot show |
| Scored speech | Falou | "I said it right" is a self-tap; Whistle may later confirm quietly, never mark wrong |
| Accent read as error | our own risk | first-use guard; accent pairs weak until a native speaker confirms |
| **River's voice vs children's accents**: the model voice is American-sounding [memory]; a child comparing may think their own accent is wrong | — | accent guard line; no local-accent voice in budget |
| **Adult content**: adults read the same Level 1 words; 55 adult story texts exist | Falou (adult situations) | the plain look and adult texts are all we have |
| **Interface language**: every label is English, spoken in English; Urdu labels are a proposal after native review; the browser's own mic and install prompts are English | — | icons and spoken labels first; Urdu after review (S12) |
| Embarrassment: a shy child or adult is asked to speak into a microphone | — | My turn can be skipped ("Not now" leads to "Say it out loud", which records nothing) |
| **One-phone class of 45**: a 3-word check per child is 135 judgments, about 15 minutes a day [estimate] | — | M8 asks the teacher to check 5 children a day in rotation (each child about every 9 school days), as the Winter School daily check does with 5 children |
| Adaptive next practice across many options | Amira | one open, explainable helper |
| Speed for a fast learner | apps without a day limit | the limit is a design choice from Sound Out decision (14), not evidence; the adult can lift it |
| Real text after Level 4 | book-based products | 46 practice texts and a link list: a handoff, not a path |
| Cheap phones and weak data | — | first visit about 560 to 600 KB plus audio as played; S0 measures it |
| **Any evidence that a child reads better** | anyone with a study | the 20-word check and its 28-day repeat show change, not cause |

**Variety proposals (at most two, using what exists, not yet decided):**
1. **Sound it out bonus:** offer the existing Sound it out screen as a 60-second free round at the end of a lesson, with the sounds the child knows.
2. **Story time shelf:** a shelf of the existing stories and the 59 existing Listen-and-Talk passages, played with read-to-me, one more unlocked with each finished lesson.

Fitness (free, offline, no login, cheap phone): Amira cannot be used by this child; Read Along fits and works alone. Access wins are not proof our method is good.

---

## 3. Screens and turn close

### 3.1 First three minutes

| # | Screen | What is shown and said | When |
|---|---|---|---|
| 1 | Landing | garden picture; big "Play" (play icon + word); "Install" (download icon + word) only if the browser offers it; both speak on a short hold | today + M1b |
| 2 | Who is reading? | three picture cards: "A child", "Older child (9+)", "A grown-up"; each speaks on a short hold; from M4 a fourth, smaller button "I can read some" | today + M1b + M4 |
| 3a | A child | avatar picker (existing) | today |
| 3b | Older child | no avatar; profile "Reader N"; calm screen "Let's start reading." with the three lines "Works with no internet. No account. Nothing leaves this phone." | M1b |
| 3c | A grown-up | calm screen "Welcome. Let's start with the first sound." with the same three lines (exists) | today |
| 4 | First lesson | Track A: L1.01 oral sound games (the child is asked to say sounds; nothing recorded). Track B: the existing mini-lesson, then L1.02's teaching sitting | today |
| 5 | Turns | close per 3.2 | M2 |
| 6 | My turn | after the first meet, blend or read of a sitting (not in L1.01) | M2 |
| 7 | End of lesson | existing celebration; word cards (word in large letters, plays on tap); progress line (M2) | M2 |
| 8 | Home | garden (Track A) or list (Track B); the next lesson node pulses, labelled with its letters | today |

Not specified here and left to the M1b and M2 build specs: the exact first-lesson turns, Track B Home list layout, and whether the calm-screen lines are spoken (recommended yes, voice budget allowing).

### 3.2 Turn close, every turn type (M2)

| Turn type (file) | Right | First miss | Second miss |
|---|---|---|---|
| Read-and-pick (`gate.js`) | card teal; letters light one by one with sounds; word plays; praise (`teacher.right`) | picked card grey, no shake, no "Oops"; "Let's look again, sound by sound" (`ui:gateRepair`); sounds light and play | right card glows teal; its sounds light and play; "We'll meet this one again" (`ui:gateReview`) |
| Picture or sound pick (`choice()`: oral, name-sound, b/d/p/q) | card teal; its clip plays; praise | grey; target clip plays again; `teacher.wrong` models it | right card glows and plays; next |
| Letter pick (`spell.js` letter step, `warm.js`) | letter teal; sound plays; praise | grey; `teacher.wrong` models the sound | right letter glows and plays; next |
| Build with tiles (`spell.js` word step) | slots teal; letters light with sounds; word plays; praise | wrong slot border grey; tile back to tray; right sound for that slot plays | right letters fill in, glow, word plays; next |
| Blend with "I'll listen" (`blend.js`) | as read-and-pick right | "Not yet": teacher models (existing) | next |
| My turn (`myturn.js`) | after both clips play: star; "You listened to yourself. Well done." (praise for the act); "I said it right" then lights the letters and plays the word once | "Again": teacher plays, record again | after 2 takes: `teacher.ack`, next |
| Listen-with-me word (M7) | star on the child's word card | nothing shown to the child | nothing shown to the child |

### 3.3 Other screens

| Spot | On screen | When |
|---|---|---|
| Labels | a short hold (existing `data-say`, about 0.5 s) speaks a label | today |
| Grown-up door | press and hold the grown-up icon on Home: at 0.5 s it says "For grown-ups. Keep holding." and a ring fills; at 3 s the grown-up area opens | M5 |
| Written sum | settings, delete data, lift the day limit, outside links; a speaker button reads the sum aloud | M5 |
| Day limit reached | sun, closed gate, Sprig asleep (existing art; Track B: the sun and gate only); "That's the new sounds for today. Let's play with the ones you know." Buttons: Stories, Sound it out (Flowers added in M6b) | M3c |
| Flowers to water | up to 3 flowers with letters; first use spoken "These are sounds to practise. Tap one." | M6b |
| Read to me | sentence clips in order, each sentence lit (L1, L2, L4); L3 one clip with the whole text lit | M6a |

Banned on any screen: BKT, Leitner, grapheme, phoneme, CVC, foil, pseudo, Arpabet, pL, witness, Track, weak, fail, wrong, poor, behind, Oops.

---

## 4. Evidence and the learner model

### 4.1 Evidence kinds

| Kind | From | Weight |
|---|---|---|
| `heard` | Listen with me (M7); blend "I'll listen" | starting guess 0.1, slip 0.15 [assumed; tuned on S2]; quarter weight for "something else" and accent-list pairs |
| `tiles` | spell word builds, helper, placement | guess by 4.2; slip 0.1 [assumed] |
| `tap` | read-and-pick, `choice()`, letter pick, placement | guess by 4.2; slip 0.1 [assumed] |
| `self` | My turn "I said it right" | never moves a sound; shown as effort |

**Only first tries carry evidence.** Second tries are recorded (`first: false`) but are informed (wrong slots and cards stay visible), so they get weight 0.

### 4.2 Guess formulas (first tries only; all assume random guessing among what is left — real children eliminate, prefer positions and remember clips; tuned on S2)

| Layout | Formula for one sound | Notes |
|---|---|---|
| Read-and-pick | g = 1 / (1 + m), m = foils whose `cell` is exactly this one position (no `+`) | m = 0 → no evidence. Worked: `cat` {sat `onset`, kit `vowel`, sit `onset+vowel`}: onset 1/2, vowel 1/2, final none [checked by build critic r4]. A wrong pick of a two-position foil → no update |
| `choice()` picture sets | same rule from lexicon `p` | distractors differ in first sound by design, so most positions give no evidence; the oral first-sound pick (3 cards) is 1/3 for the first sound |
| Letter pick | 1 / cards | 3 cards 1/3; early sittings 2 cards 1/2 |
| Tiles (exact order) | g = 1 / C(n − k + r, r); r = times the sound's grapheme appears; r = 1 gives 1/(n − k + 1) | the tray adds at most 2 extras, so g is at best 1/3; `sat` with no extras → 1 → no evidence; **g ≥ 0.5 → no evidence** |
| Timeout | none | recorded; no sound update |

### 4.3 Rules
1. "Still growing": at least 5 first-try results with evidence on that sound, on at least 2 different local days, and (BKT below 0.6 or a full-weight heard miss of that sound on 2 different days).
2. "Knows it": a next-day pass and at least one right first try that is a made-up word, a tile build with g below 0.5, or a full-weight heard read. Real-word taps alone never make "knows it".
3. Real and made-up counted apart.
4. Position: every judged pick uses Fisher-Yates (replace `sort(() => Math.random() - 0.5)` in `spell.js` and `warm.js`; in `optionset.js` keep the seeded set, shuffle order fresh). Each tap stores its position. Guard: at least 14 of the last 20 taps in one position and accuracy under 60% → tap weight 0 for that session ("taps looked patterned today"). **It misses a child who taps one place and is right 60% or more of the time;** S2 measures how often.
5. Priors fixed, versioned, tuned only on S2. Counters always kept.
6. `x` and `qu`: one skill each, `x:k+s` and `qu:k+w`; evidence on them updates only that skill.

### 4.4 Listen-with-me evidence

| Listener | Evidence |
|---|---|
| Same | full heard weight, positive, every sound |
| Not the same → a misreading button | negative on the changed sound only, positive on the others; quarter weight if the pair is on the accent list |
| Not the same → Something else | quarter-weight negative over the word |
| Word with fewer than 2 voiced misreadings | Same / Not the same only; Not the same = quarter-weight over the word |

### 4.5 Accent guard
First use, spoken: "A different accent is not a mistake. If your child says the word their own way but it is still the same word, tap Same." Example: "cat" said a little differently: Same. Interim accent list from `english-reading-course/course/level-0/urdu-speakers.md`: th as t or d, v and w, short vowels (bit/bet/bat), an added vowel before clusters. Quarter weight until a native speaker confirms (owed).

### 4.6 What each kind cannot know

| Kind | Cannot know |
|---|---|
| tap | whether the child can say it; unvaried positions; luck vs knowledge; elimination |
| tiles | reading (it is spelling from hearing) |
| heard | sounds the listener cannot hear; accent vs error (guarded, not solved); two-sound errors |
| self | anything |

---

## 5. Specified milestones

Each starts with its build spec verified by running the code, then a critic pass.

### M1a. CI, offline cache, size gate, facts, one source folder

| Item | Specification |
|---|---|
| CI install | `ci.yml` after `actions/setup-python` (line 11): `pip install playwright==1.62.0 pytest==8.3.4` [pytest version: pick the current one when building], then `python -m playwright install --with-deps chromium`. Node: `node-version: 22` |
| **New CI steps** (in order, after the existing nine) | `python3 tools/facts.py --check`; `test ! -d engine-overlay`; `python3 tools/check_db_version.py` (from M3b-1 on); `npm run build` (exists); `node tools/size_budget.mjs` (extended); `python3 tools/check_sw_stamp.py`; `python3 tools/check_offline.py`; `pytest tests/` (service-worker tests); existing checkers and `npx vitest run` |
| Deploy after CI | `test` job ends with `actions/upload-pages-artifact@v3` (path `dist`). New `deploy` job: `needs: test`; `if: github.event_name == 'push' && github.ref == 'refs/heads/master'`; `permissions: {pages: write, id-token: write}` (it does not need `contents: read`); `environment: {name: github-pages, url: ${{ steps.d.outputs.page_url }}}`; `concurrency: {group: pages, cancel-in-progress: false}`; step `actions/deploy-pages@v4` id `d`. Delete `pages.yml` |
| Branches | `git worktree remove ../sound-garden-port`; for `.claude/worktrees/agent-aa15eb91bec9aac5c` check `git -C <path> status` first and use `--force` only if it is clean or its changes are listed in the commit message. Tag `archive/wip-m2` (`wip/m2`, unmerged) and `archive/port-sound-out` (merged, tagged anyway); push both tags; delete both branches locally and on origin. Leave `brag-video`, `scrub-names` |
| Build id | `public/sw.js` line 5 becomes `const BUILD = '__SG_BUILD__';` and every cache name is built from it. A Vite plugin in `vite.config.js` (`closeBundle`) replaces the placeholder in `dist/sw.js` with `process.env.SG_BUILD_ID` if set, else the first 10 hex of SHA-1 over `dist/asset-manifest.json` + `dist/index.html` + `dist/manifest.webmanifest` + the pre-stamp `sw.js`. In CI `SG_BUILD_ID` is unset (hash rule); the tests set it. `tools/check_sw_stamp.py` fails if `__SG_BUILD__` remains in `dist/sw.js` |
| Caches | Media cache = **`sg-v1` kept by name** (adopted; nothing copied, storage never doubles). Code cache = `sg-code-<BUILD>`. Install: precache the app files into `sg-code-<BUILD>`; count failed adds and store the count at `/__sg/precache-failures` in the code cache. Activate: delete only caches whose name starts with `sg-code-` and is not the current one; then, in batches of 50, delete from `sg-v1` any entry whose path is `/assets/`, `index.html`, `asset-manifest.json`, `manifest.webmanifest` or `.json` (old code, not media). Never touch a name without the `sg-` prefix (shared origin). A later `sg-model-*` is never deleted by activate |
| Fetch rules | Media `/\/(audio|img|practice)\/|\.(ogg|webp|pdf)$/` → `sg-v1`, cache-first (`.ogg`, `.webp`, `.pdf` outside those folders, e.g. `coming.ogg`, included). Hashed `/assets/` and fonts → `sg-code-<BUILD>` cache-first. `index.html`, JSON, manifest → network-first with `fetch(r, {cache: 'no-cache'})` raced against 3.5 s, then cache. `prefetch` handler writes to `sg-v1` |
| Update path (honest) | Remove `skipWaiting()` and `clients.claim()` from install and activate. **Page code** (index.html and hashed chunks) updates on the next page load, because `index.html` is network-first. **Worker changes** wait. To bound the wait: when Home opens and no lesson is running, the page checks `registration.waiting`; if present it posts `{type: 'activate'}`; the worker calls `skipWaiting()` on that message; on `controllerchange` the page reloads Home. Side effect: a first-time visitor's first page is not controlled, so word clips played in that first session are cached only from the second load (core prefetch still works, as today) |
| Size gate | Keep `manifest: 'asset-manifest.json'` (do not change it). Extend `tools/size_budget.mjs` to read `dist/asset-manifest.json`: the `#/play` set = chunks reached by static imports from `index.html`, plus the dynamic imports in `src/play.js` lines 33, 35, 65, 75 and their static imports, plus their CSS and the fonts those CSS files reference; gzip level 9 per file. `tools/size_baseline.json` holds `{landing, play}`; **first value = the first builder's measurement on master**, committed with message "size baseline: first measurement". Gate: fail above baseline + 10%. Raised only by a commit starting "size baseline:" with the reason. Chunks reached only through a nested dynamic import (e.g. M3a's skills chunk) are printed separately, not gated |
| `facts.py` | Computes: sounds = length of `src/ui/sounds.json` (43); lessons = files in `engine/content/lessons/` (108); levels = distinct `level` values in them (7); clips = distinct `id` values in `engine/content/audio_index.json` (7,909); audio MB = sum of `public/audio/*.ogg` sizes / 1,048,576, rounded. Exact patterns: `README.md`: `(\d+) letter sounds`, `Levels 1-(\d+) \((\d+) lessons\)`, `([\d,]+) voiced clips \(about (\d+) MB`, `the ([\d,]+) voice clips \((\d+) MB\)`; `index.html`: `(\d+) sounds, (\d+) levels, (\d+) lessons`; `src/ui/landing.js`: `levels, (\d+) lessons`, `The (\d+) sounds`, `English has (\d+) sounds`. Each pattern must match at least once; every group must equal its fact; a missing pattern fails, naming file and pattern. `README.md:98`'s "about 105 MB" (dist size) and `landing.js:100`'s "14 lessons" are not matched. The first run corrects README's 7,925 to 7,909 |
| Overlay | Delete `engine-overlay/` and `tools/sync_engine.py`. Edit `vite.config.js:10` (drop the overlay test glob), `tools/check_audio_complete.py:78` (drop the overlay scan), `README.md:57` and `:78` (replace `engine-overlay/fx.js` / `hatch.js` with `engine/app/src/fx.js` / `hatch.js`), `tools/engine-compat/patch_hatch.py:2` and `engine/app/src/onboarding.js:43` (comments). Keep `tools/sync_sounds_v5.py` (isolated sounds only, run by hand; needed for the "v" pick) |
| `check_offline.py` | Change line 16 to count audio entries in `sg-v1` (the media cache) and code entries in `sg-code-*` |
| Stale notes | `engine/content/audio_needed_l5_7.json` → `{"note": "rendered; see audio_index.json"}`; comment `screens/session/kit.js:6`; remove "put the site live" from `TODO.md`; first line of `plan/PROGRESS.md`: "Stale since 2026-10-09; see plan/falou-gauntlet/PLAN-v5.md" |
| Working tree | Leave untracked `.ogg` alone; do not commit modified `tools/engine-compat/app/shots/*.png`; stage by path |

**Exit tests (M1a)** (rewrites from build critic r4)
1. The latest master CI run is green and its log contains the pass lines of `check_ph_keys.py`, `check_practice_links.py` and `vitest`.
2. A script parses `ci.yml`: `deploy.needs` contains `test`; `deploy.if` requires a push to master; `pages.yml` is absent. One observation: the first green master run deploys.
3. `facts.py --check` exits 0 on master; with "109 lessons" planted in README it exits 1 naming the line; with `index.html`'s sentence removed it exits 1 naming the missing pattern.
4. `tests/test_sw_two_builds.py`: build A (`SG_BUILD_ID=a`), visit, wait until `registration.active` is A; switch the server to B; open a page, wait until `registration.waiting` exists; **close every page**; open a new page; poll until `registration.active.scriptURL` is B's and `caches.keys()` has `sg-code-b` and not `sg-code-a`; go offline; play 5 clips (`w:cat`, `w:sat`, `ph:s:pure`, `ui:good`, and the first `read:L1.08:A:0`) that were played on A.
5. `tests/test_sw_timeout.py`: a test server accepts connections for `index.html` and `*.json` and never answers; after one online visit, `#/play` renders within 5 s. Second case: `context.set_offline(True)`.
6. `tests/test_size_gate.py`: in a scratch copy of `dist/`, append 120 KB of random bytes to the content chunk; `size_budget.mjs` exits 1; untouched, exits 0 and prints both numbers.
7. `tests/test_sw_caches.py`: seed `sg-v1` with 3 audio entries and 1 `/assets/` entry (via `caches.open('sg-v1').put(...)` on the old worker) and a cache `other-site-cache`; install the new worker; close every page; open a page; check: `other-site-cache` exists, the 3 audio entries are still in `sg-v1`, the `/assets/` entry is gone, `sg-code-<id>` exists.
8. `check_offline.py`, `check_sw_stamp.py` and `test ! -d engine-overlay` pass in CI.

### M1b. What people see first

**Owed first: River voice budget** (lines below). Without it, M1b's new lines ship text-only and `tools/check_audio_complete.py` gets an allow-list for them.

| Item | Specification |
|---|---|
| Wrong pick | Add `--miss: #6B7280; --miss-tint: #EEF0F2; --miss-text: #374151` (text contrast at least 4.5:1 [check]) to `engine/app/src/garden.css` (Sound Garden's skin; lines 11 and 20 hold its `--oops`). Point `.opt.wrong` (`style.css:106`, `motion.css:59`, `path.css:26-27,36`), `.tilebtn.wrong` (`style.css:116`), `.slot.wrong` (`style.css:119`), `.fb.oops` (`motion.css:62`) at `--miss*`. Remove the shake at `motion.css:58`. **Remove the "Oops" label at `path.css:25`.** Keep `--oops` itself and `style.css:312` (position colour). `teacher.wrong` voice kept |
| L5 to L7 label | "Practice. Read and check yourself." on the lesson list and session start (`screens/session/index.js`, `levels.js`, landing); no clip |
| Share tags | `public/og.png` 1200x630 from the landing hero art (`tools/make_og.py`); absolute `og:url`, `og:image`, canonical `https://orenda-project.github.io/sound-garden/`; `twitter:card`; `sitemap.xml` (useful only once Search Console is verified). No `robots.txt` |
| QR card + start sheet | `tools/make_print.py` → `public/print/qr-card.pdf` (A5: QR to `…/sound-garden/#/play`, garden picture, three icons, "Free. No sign-up. Learn to read English.") and `public/print/start.pdf` (A4, 4 picture steps). Black-and-white safe |
| In-app bar | `src/inapp.js`: user agent contains `; wv)`, `FBAN`, `FBAV`, `Instagram`, `Line/` or `MicroMessenger` → thin bar on landing and `#/play`: "open outside" icon, "Open in Chrome for sound and saving", copy-link button; × hides it (`sg-inapp-hidden`) |
| Older child card | third card "Older child (9+)" using the existing adult face (`FACES.adult` in `onboarding.js`) [build spec to confirm a better existing face]; Track B profile "Reader N"; no avatar step; calm screen "Let's start reading." + the three lines |
| Grown-up card | unchanged; spoken label "A grown-up who wants to read" |
| Install | manifest: `id: "./"`, `orientation: "any"`, separate `any` and `maskable` icon entries, two screenshots (1080x1920 of Home and a lesson, made by `tools/make_app_shots.py`, which exists); `src/install.js`: download icon + "Install" + spoken label, shown after `beforeinstallprompt`; iPhone picture sheet "Share, then Add to Home Screen". Checked against the W3C manifest member list by `tools/check_manifest.py` |
| `check_words.py` | scans `teacher_lines.json`, `ui_lines.json`, `guide.json` and the visible text of 12 screens reached by routes and taps listed in `tools/check_words_paths.json` (landing `#/`; who-is-reading; avatar; first lesson screen; a gate; a spell; end of lesson; Home A; Home B; `#/play/grown-ups`; privacy; `#/play/lesson/L5.01`); allow-list: the guide's quoted advice |

**New spoken lines (M1b):** "Older child", "A grown-up who wants to read", "Install", "Let's start reading." (4).

**Exit (pass/fail):** (1) DOM after a wrong pick: no shake, no `::after` "Oops" content, background equals `--miss-tint`, `style.css:312` button colour unchanged; (2) L5.01 shows the label; (3) after the first deploy, a script fetches the live HTML: absolute `og:image`/`og:url`, image 1200x630 under 300 KB; (4) three user agents (Chrome no bar; `; wv)` bar; `FBAN` bar); (5) "Older child (9+)" → Track B profile, no avatar step, no mascot; (6) `check_manifest.py` passes; (7) both PDFs one page; QR decodes to the play URL; (8) `check_words.py` passes.
**Person checks (logged in `docs/devices.md`):** WhatsApp preview from a fresh number; install on the named phone and the Chromebook opens its own window and runs lesson 1 offline; the in-app bar on one real WhatsApp link.

### M2. Speak and close

| Item | Specification |
|---|---|
| Turn close | every row of 3.2 in the files named there |
| Progress line | on the end-of-lesson screen (`celebrate.js` / end of `session.js`): the next three **lessons** in this track's path (`path.js allSittings`, grouped by lesson id). Label: "Lesson N (letters)" from the lesson's new letters; if none, the lesson title (e.g. L2.12 "Compound words"); after L4.16 it continues with "Practice 5.01 …"; at the very end "You have finished every lesson." Text, with the letters tappable to hear |
| My turn hook | in the step loop at `session.js:122`: after a step named `meet`, `blend` or `read` completes, if it is the first such step in the sitting and the profile has not chosen "Not now" today, run `myturn(ctx, word)` with that step's word (meet: the letter's sound; blend: its first word; read: its first sentence) |
| `audio.js` | add `playBlob(url)` that uses the same `current` slot, `halt()` and blocked-autoplay handler as `play()` |
| `myturn.js` | pre-screen first time: Track A Sprig `listening` pose; Track B mic icon; "Sprig would like to hear you. Your voice stays on this phone." (Track B: "We would like to hear you. Your voice stays on this phone."); OK / Not now. "Not now" = "Say it out loud" for the rest of the day (teacher plays, two buttons, nothing recorded). `navigator.permissions.query({name:'microphone'})` first; only `denied` switches to "Say it out loud" permanently. Stream opened on screen open; record on tap (ring, 4 s ceiling); first 150 ms skipped; tracks stopped right after; teacher clip then `playBlob` in one promise chain. Errors (`NotFoundError`, `NotReadableError`, `SecurityError`, `AbortError`, `OverconstrainedError`), no `MediaRecorder`, no `getUserMedia`, insecure context, artifact build → "Say it out loud", no error shown. `audio/webm;codecs=opus`, else `audio/mp4`, else hide. Cleanup on `router.js` `onLeave`, `visibilitychange`, zero-byte `onstop`: revoke URL, empty chunks, stop tracks. Never write the blob to IndexedDB or Cache. Event `ev: "self"` held in memory until M3b-2 |
| Driver | extend the existing engine-compat drivers (`tools/engine-compat/tools/drive_*.py`, the build spec names the file) to reach each 3.2 turn type |

**New spoken lines (M2):** pre-screen (2 versions), "You listened to yourself. Well done.", "Say it out loud", "I said it right", "Again", "Not now", "Next:" (8).

**Exit (pass/fail):** fake media in three states (granted, denied, no device): every screen reaches its next button; no audio blob in IndexedDB, Cache Storage or the network log; DOM checks for every 3.2 row; My turn appears in L1.02 A sitting A and in L2.05 and not in L1.01, L2.14 or any `check` sitting; progress line for L1.02, L1.08, L2.11 (next includes L2.12 "Compound words"), L4.15 (next includes "Practice 5.01") and L7's last session ("You have finished every lesson.").
**Person checks:** device rows (pre-prompt, record, loud on the speaker, mic indicator off); a child uses My turn 3 times in one lesson (yes/no).

### M3a. Skills from the app lexicon

- `tools/build_skills.py` writes `engine/content/skills.json` (101 skills `<grapheme>:<sound>` from `gpc.json` and `levels/L*.json g2p`; `x:k+s` and `qu:k+w`; a map from options' lower-case Arpabet and IPA to course ids) and `engine/content/word_skills.json` (word → skill ids in order) from the app lexicon (2,106 words). It prints the skill count and fails if not 101.
- `word_skills.json` is imported only by `import()` from `learner.js` (its own chunk, printed by the size gate, prefetched on idle).
- Foils use their `p` only, for `confusedWith`. The 39 story words with no lexicon entry are listed and not counted.
- **Exit:** every distinct target (1,252) and every lexicon story word has a skill list; every id exists in `skills.json`; `tests/word_skills_golden.json` (30 words written by the builder from `lexicon.json`, incl. `ship`, `cake`, `kick`, `tat`, `queen`, `box`, signed off by the owner) matches; `c`, `k`, `ck` → sound `k`; the new chunk is a separate file and its gzip size is printed.

### M3b-1. Database upgrade and backfill (no hooks)

1. **Fixtures first:** play L1.02 to L1.05 on a fresh profile on the live site; a script exports the four v1 stores to `tests/fixtures/db-v1-live.json`. Second fixture: one passed sitting with no `at`.
2. `db.js`: `VERSION = 2`; `onupgradeneeded` branches on `oldVersion` (`< 1` four v1 stores; `< 2` `events` keyPath `id`, indexes `pid`, `[pid, day]`; `skills` keyPath `id`, index `pid`). `onblocked` → "Please close the other Sound Garden window" + Retry. `onversionchange` → if a sitting is running (new flag `window.__engine.inSitting`, set by `session.js` at sitting start and end), finish it first; then close, set `dbp = null`, reload.
3. Old v1 tabs keep working until closed. IndexedDB unavailable → events in memory, dropped; lessons never wait on a write.
4. **Skills record:**
```
{ id: "<pid>|<skill>", pid, skill: "a:a", skillSchema: 1,
  tap: {n, k}, tiles: {n, k}, heard: {n, k}, heardWeak: {n, k}, self: {n},
  real: {n, k}, madeUp: {n, k},
  days: [<last 10 local days with evidence>],
  pL, prior: "p1", taughtDay, retrievedDay, migrated }
```
   (n = first tries with evidence, k = right.) Version names kept apart: database `VERSION` (2), `eventSchema` (1), `skillSchema` (1).
5. **Backfill, rebuildable:** `rebuildSkills(pid)` clears that profile's skills and rebuilds from `progress.sittings` (passed sittings with `new` → skill with zero counts, `taughtDay` = local date of `rec.at`, or null; `migrated: true`) and from `events` once they exist. Runs once after upgrade in idle time, and again when `skillSchema` changes.
6. Roll-up: last 20,000 events per learner; older fold into counters, 500 at a time, idle only. `navigator.storage.persist()` after the first finished lesson.
7. **Rollback story:** the database version never goes down: `tools/check_db_version.py` compares `VERSION` in `db.js` with `git show origin/master:engine/app/src/db.js` and fails if lower. A bad hook is fixed by a **hot-fix deploy**: page code reaches a phone on its next page load; a worker change waits as in M1a. A bad backfill: bump `skillSchema`.

**Exit:** upgrade over `db-v1-live.json`: profiles, progress, cards, stickers, village deep-equal as JSON; skills exist with `migrated: true`; Home shows the same garden. Missing-`at` fixture: no throw, `taughtDay` null. Two pages: second shows the blocked screen; an old-build page open during upgrade changes no data. `rebuildSkills` twice gives the same result. `check_db_version.py` passes.

### M3b-2. Hooks: gate, spell, warm; `learner.js`

- `session.js:103-104`: write the event **before** `if (!r.judged) return;` (unjudged results become events with `judged: false`); keep the return for the Leitner call.
- `gate.js`: `gate()` returns `{judged, correct, attempts, picks: [{w, cell, pos, t}], rt}`, `pos = order.indexOf(res)`; timeouts `{timeout: true}`, no `w`.
- `spell.js`: `spellWord()` and the letter step return `tries: [{placed, n, k}]` and `rt`; `warm.js` returns its pick and position.
- `record` writes one event per entry in `picks`/`tries` (or one event), then Leitner. Cards gain `born` (local date).
- Event:
```
{ id: "<pid>:<t>:<seq>", pid, t, day: <local YYYY-MM-DD>, eventSchema: 1,
  sit, step, item, kind: "real|made-up|letter|heart|sound",
  ev: "tap|tiles|heard|self", judged, first, correct,
  pick: { w, pos, cell } | null,
  layout: { cards, cells: [...] } | { n, k, r: {<grapheme>: count} },
  confusedWith, at, rt, replays, prior: "p1" }
```
- **`learner.js`** (built here): on each event with `first: true` and evidence, update counters and BKT per 4.1 to 4.3; write the skill record; flush buffered `self` events from M2.
- **Exit:** every `gate-answer`, `spell-word`, `spell-letter`, `warm-pick` mark maps 1:1 to an event (retries included, `first: false`); timeouts give an event with no pick; `learner.js` unit tests for the formulas in 4.2 using `cat`, `ship`, `tat`; median write time printed, fails only above 10 ms on the runner (the phone number is a person check).

### M3b-3. Hooks: the other screens

- `choice()` returns `{picked: id, pos, tries, rt}`; `l1oral.js` (3 calls), `l1review.js` (2), `l1mastery.js`, `levelcheck.js`, `attack.js`, `check.js`, `blend.js` (2) pass picks into `record`. `blend.js:56` (helper judgement, no picks) writes an event `ev: "heard"`, `pick: null`, every sound of the word.
- `tests/graded_marks.json`: the builder greps every `mark(` in `engine/app/src` and lists the graded ones; the owner signs the list.
- **Exit:** in a full driver run of L1.01 to L1.14 and one sitting each of L2 to L4, every listed mark maps 1:1 to an event.

### M3c. Local day, day limit, next-day warm-up

- `localDay(d = new Date())` (`YYYY-MM-DD` from `getFullYear/getMonth/getDate`) replaces the three UTC sites. Stored `prog.days` are left as they are; "days practised" may move by one for past play.
- Day rule: as in the top table, enforced in `path.js states()` from events and `skills.taughtDay`. Placed lessons (M4) do not count. Limit lifted by the adult setting.
- Next-day warm-up: the first sitting of a new local day starts with the new items of **the most recent earlier day that had new items** (cards with that `born`), using a different word with the same sound when one exists.
- **Exit:** Playwright `timezoneId: 'Asia/Karachi'` and `page.clock`: play at 23:30 and 00:30 local, day follows local date; Track A L1.02: the third sitting with a new sound (sitting C, `t`) opens the next local day; Track B L1.02 (s, a, t in one sitting) runs as the day's only new-sound sitting; L3.03 (3 new sounds) likewise for both tracks; L2.12 (0 new sounds) never blocked; after a skipped day the warm-up shows the items from two days ago. **Person check:** `docs/playtest-m3.md`, days 2 and 3 warm-ups finished (yes/no).

---

## 6. Direction-depth milestones

Each gets its own build spec and critic pass when it starts.

### M4. Placement (opt-in) and the first 20-word check
- "I can read some" (fourth button on Who is reading?; also in the grown-up area). Stages from `english-reading-course/course/level-0/placement-test.md`: letter-sound grid; 5-tier decoding ladder (tiles first, then read-and-pick); oral stages only with a listener (M7). First checkpoint under 90%, never skip a gap. Placed sittings `{passed: true, placed: true, at}`; placed letters known for spell foils; placement lands in Track B.
- **20-word check:** `engine/content/outcome20.json` (10 real, 10 made-up, L1 and L2), per the top rule.
- **Exit:** at least 8 real and 8 made-up per tier; 20 profiles from a table written from the course's own placement rows by someone other than the builder; random guesser no higher than L1.05 in 50 seeds; non-reader under 3 minutes.
- **What still will not hold a bored 9-year-old:** no video; no game layer; the day limit stops him on a good day (an adult can lift it); stories are short (70 words on average) and 55 have adult text; Level 1 and 2 words are short; flat child-like pictures; a garden landing; flowers may feel like homework. The progress line and placement help; nothing else adds variety beyond the two proposals in section 2.

### M5. Thin grown-up view
- Grown-up door (3.3); letter cards with three icon counts (ear, tiles, finger) "3 of 4"; a dot for "still growing"; spoken labels; the first 20-word result. Urdu labels: proposal after review.
- **Exit:** golden files for 10 fixtures in `tests/fixtures/children/`; every label has a clip; contrast 4.5:1; banned-word scan. Owner review separate.

### M6a. Stories checked, questions
- Extend `tools/check_decodable.py` to `read.A/B` (110 stories): graphemes taught by that lesson; a heart word before its own lesson is a leak (catches L2.01 "put", heart word of L2.06). Fixes by a one-word swap (person) or "read together". Sound-level check only if grapheme checking proves too weak (known gap: a soft c in "city").
- 220 tap questions (2 per story, 3 word choices, literal), from the L1 app questions and the L2 to L4 questions in `english-reading-course`; River clip per question, per level.
- Read to me as 3.3. Off-ramp page: 46 practice texts, then links only [memory; check each]: StoryWeaver, Bloom Library, Unite for Literacy; "Read them with a grown-up."
- **Exit:** checker flags L2.01 "put" and planted leaks; 0 flags on the fixed 110; 220 questions each with its answer in its story; offline cold open of a story per level.

### M6b. Helper
- (a) sound + one spoken mouth cue (51 lines); (b) contrast pair from the child's own `confusedWith`, 4 rounds; (c) build 2 words, word hidden; (d) read them, plus one unseen word when the lexicon has one; (e) optional story (thin sounds: 3 checked sentences each until M10); (f) step back on a later day if (b) or (c) is missed on 2 days (`depends.json`, 101 rows, teacher check). (a) to (d) about 2 minutes [estimate, untested].
- Limits: cannot hear and correct the child; no fatigue signal; `confusedWith` may be accent.
- **Exit:** all 31 L1 sounds build (a) to (d) with at least 6 items; `a|i` fixtures get the a/i pair 10 of 10; (f) fires on the second failing day only. Person check: a child finishes one round alone.

### M7. Listen with me
- First use: spoken explanation, accent guard (4.5), worked example ("cat"/"cot"), 3-word practice on known audio (shown as "practice done", not a score).
- Word by word: word big (no picture); ear (teacher); Same (thumbs up) / Not the same (curved arrow); misreading ear buttons without spellings, plus Something else (question mark); labels spoken on first use; picture after judging.
- 10 words: 4 unsure-sound, 2 recent, 2 well known, 2 made-up.
- **Misreading pool:** `tools/count_misreading_pool.py` (written in M7's build spec) prints both counts: a target counts if at least 2 foils differ from it in **exactly one sound position (same length `p`)** and have a `w:` clip → **313** [checked by my script]; using the `cell` label without `+` instead → **334** (build critic r4). The script reports which definition M7 uses (recommended: the `p` comparison, because `cell` labels are inconsistent: `final` vs `coda`, `chain`). Made-up targets (338) and qu, ff, x have none; 667 new clips would give made-up and thin-sound targets up to 3 each [checked]; until then those words use Same / Not the same only.
- **Exit:** every word in a 10-word set has its buttons; `confusedWith` only for a picked misreading; accent pairs at quarter weight. Person check: a listener who reads little English finishes 10 words alone. S2b: second rater.

### M8. One-phone classroom
- **Whole-class screen:** the phone faces the class (or is held up); one word or sound at a time in very large letters; the teacher taps "Play" and the teacher's voice says it through the phone speaker; the class repeats together; the teacher taps "Next". Six to ten items per round, taken from the lesson the class is on. No per-child scoring in whole-class mode; nothing recorded.
- **Daily check (honest load):** checking all 45 children with 3 words each is 135 judgments, about 15 minutes a day [estimate]. Instead the screen offers **5 children a day in rotation**, one at a time beside the teacher, about 20 seconds each [estimate]; each child is checked about every 9 school days.
- Class of N "Child 1..N" with numbered avatars; switch grid 4 per row; printable counts page (print CSS). An optional nickname per child, typed by the teacher in the grown-up area only, kept on the phone: needs a `check_finch.py` amendment (text input allowed only in the grown-up area).
- **Exit:** 45 fixtures; switch under 2 s (driver); PDF one page. Person check: one timed real run (approvals in section 10 for a Taleemabad class).

### M9. Full report and the 28-day repeat
- Plain reasons from `confusedWith` and position; "may be remembering words"; step-back note; "taps looked patterned"; next step (Advance / Practise / Re-teach); share through the grown-up door.
- 28-day repeat of the 20 words (top rule): "then 6 of 20, now 14 of 20", real and made-up apart, with "This shows change, not what caused it."
- **Exit:** golden files for 10 fixtures; PDF one page; banned-word scan.

### M10. Stories for thin sounds
- v, y, z, zz, qu, ff first: 2 each (12), Claude Haiku 4.5 from the allowed word list, extended checker, full human read (`stories/review-log.json`), River after the read, one picture each (FLUX.2 klein + style LoRA, human pick).
- **Exit:** every thin sound has 2 stories passing checker and human read.

### M11. Pattern pages (a bet)
- Prerendered `sounds/<pattern>/index.html`; app stays on `#/play`; not precached; outside the size gate. **Worker change:** failed navigations under `/sounds/` return a small `offline.html` (precached) instead of `./index.html`.
- **Exit:** Playwright crawl, 0 failed requests at every depth; offline miss shows `offline.html`.

### M12a. Listening witness (Whistle, both tiers)
- Whistle's 16.9 MB file lives in the repo and is served from our origin (it also lands in every clone and in each `dist/` upload). Opt-in by an adult; size shown first; cache `sg-model-whistle` (deletable); outside the size gate. English reading only; keyword-biased to the target, its foils and the M7 misreadings; a confident match adds a quiet star ("I heard you") and a small heard-like update; anything else shows nothing; never marks wrong. Later idea: word timestamps to light words as the child reads.
- Pages cannot send cross-origin isolation headers, so WASM runs single-threaded; `coi-serviceworker` is not used (it conflicts with our worker).
- **Exit:** W0 and S7 to S10 pass on that device; no negative message in any code path (test).

### M12b. Local language model (big screen only)
- Chromebooks and laptops, opt-in, offline after one download. Jobs: choose and explain helper pieces; talk with the adult. Text a child will read passes a JS port of the extended checker first, else a pre-built piece. Never judges speech.
- Limits: a model of hundreds of MB cannot live in the repo (100 MB file limit); another host is a call to another site, which needs one named exception in `check_finch.py` and in the worker's same-origin rule, and a line on the privacy page; storage quota is shared with other Orenda-Project sites. Own cache `sg-model-llm`, streamed in, deletable. See question 6.

---

## 7. How we will know a new student arrived

| Likely | Bet | We can see | We cannot see |
|---|---|---|---|
| QR cards handed out by people the owner knows | pattern pages; share previews; install prompt | Search Console clicks once verified; what people tell us; classroom use seen in person | visits from QR, WhatsApp, direct links; learner numbers; returns; installs; anything per child |

No analytics, by promise. No learner numbers are claimed.

---

## 8. Model table

| Job | Tier | Primary | Fallback | Runs where | Learner download | Licence | Spike first |
|---|---|---|---|---|---|---|---|
| Learner model | phone | BKT per sound (4.2, random-guess assumption) | counters | browser | under 5 KB [target] | own | S2 |
| Skills of a word | phone | app lexicon `g`/`p` | none | build + lazy chunk | 20 to 40 KB gzip [estimate] | own | M3a |
| Decodability check | build; big-screen device | extended `check_decodable.py`; JS port (M12b) | human read | build; device | 0 / small | own | S3, BS6 |
| Story writing (thin sounds) | build | Claude Haiku 4.5, then Sonnet | Qwen3 14B to 32B, logit masking (spark) | build | 0 | commercial API; Qwen3 Apache-2.0 [memory] | S4 |
| Teacher voice (new clips) | build | ElevenLabs River `eleven_v4` | proposal: Kokoro af_river (4,803 keys already) or Qwen3-TTS, owner blind listen first | build | 2 to 15 KB per clip | ElevenLabs terms **unchecked** | S5 (optional) |
| Isolated sounds | phone | 43 human-picked clips | none | static | existing | as made | none |
| Clip QA | build | Whisper two-stage + signal gates | wav2vec2-xlsr | build | 0 | MIT [memory]; Apache-2.0 [report 05] | none; ear final |
| Pictures | build | FLUX.2 klein 4B + style LoRA | SDXL + LoRA | spark / GTX 1070 | WebP 10 to 15 KB | Apache-2.0 [search]; OpenRAIL [search] | S6 |
| Urdu labels | build | Claude draft + native review | NLLB-200 draft | build | small | NLLB-200 [memory: CC-BY-NC, check] | S12 |
| Read-aloud judge | phone | a person (M7) | self-tap (not counted) | phone | 0 | n/a | S2, S2b |
| Listening witness | both (phone only if S7 to S10 pass on the named phone) | Cactus Whistle, in repo | Vosk small, closed grammar | browser WASM, single-thread on Pages | 16.9 MB [verified] | Apache-2.0 weights and engine [verified]; Vosk Apache-2.0 [memory] | W0, S7 to S10 |
| Local language model | big screen | Chrome built-in (Chromebook Plus, desktop) | small open model (SmolLM2-360M, Qwen2.5-0.5B, Gemma 3 270M [memory, sizes unverified]) via WebGPU, WASM fallback | Chromebook/laptop, opt-in | built-in: managed by Chrome (22 GB free); open: under 400 MB [target] from a named host (Q6) | built-in: Google terms [unverified]; open: each model card (BS4) | BS1 to BS6 |
| Live phoneme diagnosis; Web Speech API | none | — | — | — | — | — | refused |

---

## 9. Spikes in run order

| # | Spike | Pass | If it fails | Needs |
|---|---|---|---|---|
| **W0** | Whistle's own browser demo on the owner's Chromebook and a cheap Android; record `crossOriginIsolated` on the demo; then the same model in a 30-line test page on our Pages site (single-thread for sure); an adult reads 20 course words (10 L1, 5 L2, 5 made-up); a child too if the owner agrees (information only) | demo loads in under 10 s on the Android; on our page, single-thread, a 3-second clip transcribed in at most 2 s on the Chromebook and at most 4 s on the Android; at least 16 of 20 adult reads give the target; no tab reload | no Whistle on that device; try Vosk | both devices, 30 min |
| BS3 (start early, takes 7 days) | storage: `persist()` in a tab and in the installed window; `estimate()` measured (shared origin); a 100 MB test file present after 7 days and 3 restarts | granted in the installed window; quota at least 2x the candidate model; file present | M12b dropped | Chromebook |
| S0 | named phone: `#/play` offline, cold start, one sitting | usable in under 6 s on 3G after first visit [target]; 0 crashes in 10 sittings | split the content chunk per level before M3b | phone |
| BS1 | Chrome built-in `LanguageModel.availability()` from a normal page | available or downloadable | expected on non-Plus; use BS2 | Chromebook |
| BS2 | small open model, single-thread WASM and WebGPU; memory by ChromeOS Task Manager (Shift+Esc), tab row peak; speed = time to 64 tokens | download at most 400 MB; cached load at most 30 s; peak at most 1.5 GB; at least 5 tokens/s; 0 crashes in 10 runs | no language-model job | Chromebook |
| BS4 | licence on each model card (URL and date) | free public use allowed | dropped | none |
| S1 | event writes on the phone | median under 10 ms; 10k events under 5 MB | batch writes | S0 |
| S2 | replay on real logs after the M3c playtest and after M7; frozen priors; compare "still growing" with the owner's own list (written first), heard marks, tiles; count position bias at 60% accuracy or more | at least 2 of the top 3 in the owner's list or heard marks; 0 sounds "still growing" that the child got right on 2 later days by tiles or heard | counters only; retune | logs on the owner's machine only |
| S2b | owner's listener vs a trained reading teacher on the same consented recordings | whole-word agreement at least 80%; vowel and accent-pair agreement reported | heard weight cut to tap level | consent; a teacher |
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
| Winter School lesson plans or placement items; our stories for WSP rung 6 | WSP programme owner | |
| M8 or QR cards in a Taleemabad class or programme | programme owner + safeguarding contact | as a usage push |
| Any message to a teacher | Kamal's fresh go; pull only | reminders, rankings, supervisor feeds |
| Class counts to any organisation | Kamal + programme owner; cells under 10 "<10" | per-child data |
| Winter School letter order | a question for its owner | changing our order |

---

## 11. What we will not do

| Not doing | Why |
|---|---|
| Paywall, ads, accounts, login, age question | free, no-login promise |
| Red, shake, "Oops", "wrong" to a child | a false "wrong" teaches the wrong lesson |
| Speech as a gate; any machine marking speech wrong | no child-speech evidence |
| A picture next to an unread word | the child would guess from the picture |
| Storing or sending a recording | voice stays on the device |
| A language model on the phone tier | size, RAM, WebGPU on cheap Android unproven |
| A model's text shown to a child without the checker | LLMs break spelling rules |
| New art | lead ruling |
| Streak loss, guilt reminders, usage pushes | never loss-framed; never push teachers |
| Non-River voice for new clips without the owner's blind listen | his ear is final |
| Moving the app off `#/play`; 404 redirects | not indexed; installed apps use the hash |
| Analytics | privacy promise |
| `coi-serviceworker` | conflicts with our worker |
| Re-syncing from Sound Out | forked; only `sync_sounds_v5.py`, run by hand |

---

## 12. Owed by the owner

| Owed | Needed before |
|---|---|
| **River voice budget** (12 lines for M1b and M2 now; about 15 more before M5; about 22k characters for M6; about 4k for the 667 misreading clips in M7) | **M1b** |
| Test phone in `docs/test-phone.md` (make, model, RAM, Android, Chrome) | M2 done |
| His Chromebook in `docs/test-chromebook.md` (make, model, RAM, Plus or not, ChromeOS, Chrome) | W0 |
| 30 minutes for W0 with both devices | M12a (run it early, during M1a) |
| Sign off the 30-word golden list | M3a done |
| Playtest: 3 days in a row after M3c; one session each for M2, M4, M6b, M7, M8 | each "done" |
| Pick the "v" sound; listen to the 65-clip sample | M6b |
| Read ElevenLabs commercial terms | M1b (first new clips) |
| One listener who reads little English tries Listen with me | M7 done |
| A native Urdu speaker confirms the accent pair list | M7 done |
| A reading teacher for one hour (S2b) | M7 done |
| Orenda-Project admin verifies Search Console | not blocking |
| Hand out 20 QR cards | after M1b |
| Answer question 6 (model host) | M12b |

---

## 13. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone and which Chromebook are the test devices? | The cheapest Android in the house and your Chromebook; fill the two `docs/` files. |
| 2 | Can your children play 3 days in a row after M3c, and who listens (one person who reads little English; one teacher for S2b)? | Yes, 10 to 15 minutes a day; a sibling or parent; one teacher you know for one hour. |
| 3 | River budget now (12 lines for M1b and M2), then about 26k characters through M7? | Yes. At Sound Out decision (65)'s rate ($0.10 to $0.30 per 1k characters, unverified) about $3 to $8 in total. |
| 4 | Keep the day rule: at most 2 new sounds a day, or one sitting of 3 or 4 alone? | Yes; the adult can lift it. |
| 5 | May playtest logs and consented recordings of your children stay on your machine for S2, S2b and S7 to S10, then be deleted? | Yes; never in the repo or on any server. |
| 6 | Where may the big-screen language model come from? | One named host only (an Orenda-Project model repository on Hugging Face), fetched only after the adult taps "Download the helper", named on the privacy page, one named exception in `check_finch.py` and the worker. Whistle stays in our repo. Moving that tier off Pages is the fallback. |

Also owed, not a question: ask the Winter School owner about letter order and our stories; build nothing for WSP until they answer.

---

## 14. Rough size (builder-sessions)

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
| Big-screen spikes | 3 |
| M12a | 3 |
| M12b | 5 to 7 |
| **With big-screen tier** | **about 66** |

Each milestone's first task (its verified build spec and critic pass) is inside these numbers. Owner time is extra; the 3-day playtest and BS3's 7 days stretch the calendar.

---

## 15. Start here (for whoever picks this up next)

**First five things to do, in order**
1. **Run W0 (30 minutes, no code):** open Whistle's own browser demo on the owner's Chromebook and a cheap Android, read the 20 course words, write the numbers into `docs/spikes/W0.md`. It decides whether listening is possible on these devices at all.
2. **Start BS3** on the Chromebook the same day (it needs 7 days to finish).
3. **Write M1a's build spec by running the code:** build master, run every checker, measure the `#/play` size, try the `facts.py` patterns and the service-worker plugin on a scratch build. Get a critic pass on that spec.
4. **Build M1a** in this order: CI install and the deploy job (master goes green); `facts.py`; overlay removal; service worker with the cache adoption and its four tests; size gate with the first baseline.
5. **Write and build M1b**, starting with the wrong-pick change (including `path.css:25` "Oops"), because it is visible to every child today.

**Three owner answers that unblock the most**
1. **The test phone and the Chromebook (Q1):** they gate W0, S0, every "done", and every phone number in the plan.
2. **The River voice budget and the ElevenLabs terms (Q3):** they gate M1b, M2 and all spoken lines after them.
3. **Three days of playtest with his children (Q2):** the only source of real answer logs; without it S2 cannot run and the learner model stays a guess.
