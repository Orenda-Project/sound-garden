# Sound Garden: next phase plan (v3)

Date: 2026-11-30. This plan stands alone. v1 and v2 are kept unchanged beside it.
Inputs: reports 01 to 05, PLAN-v1, PLAN-v2, round-1 and round-2 critics, the lead's rulings, the owner's new request (open models, a model on the learner's computer, an icon on a Chromebook), and my own checks of the code (marked **[checked]**). A figure nobody has verified is marked **[unverified]**. **[memory]** means known from before and not re-checked.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns."

---

## What changed since v2, and which critic caused it

| Change | Caused by |
|---|---|
| "Speaking from lesson 1" is now true from M2: a minimal "My turn" (record, hear yourself beside the teacher, "I said it right") moves to right after M1, with no learner model needed. Before M2 we no longer claim it | Loop critic r2 (contradiction: "from the first lesson" vs "from M5") |
| Turn close specified for every turn type from M2, with **no new art** (no leaf per turn): letters lit, word played, praise line, right card shown on a second miss | Loop critic r2; build critic r2 §7.1 (leaf art does not exist) |
| Opt-in tap placement ("I can read some") moves up to right after the weakness record, so an older child reaches their level on day one. A plain list of what still will not hold a bored 9-year-old | Loop critic r2 (9-year-old still loses); lead ruling 2 |
| "Listen with me" blame fixed: after "not the same", the listener picks what the child said from 2 or 3 one-sound misreadings (ear buttons) or "something else". Only the changed sound gets negative evidence. First-use explanation with a worked example and a 3-word practice on known audio | Diagnosis critic r2 §3, §4.3; loop critic r2 (no first-use line) |
| Learner model guards: "knows it" needs made-up-word or tile evidence, not real words alone; option position tracked and randomised everywhere; exact guess formulas per tap layout and for tiles | Diagnosis critic r2 §4; build critic r2 §3.3-3.5 |
| Helper length stated honestly (about 2 minutes for steps a-d, story optional); thin sounds get decodable sentences until their stories exist; those stories come first in the story milestone | Loop critic r2; diagnosis critic r2 §6 |
| Amira, Read Along and Teach Your Monster claims corrected; new section "Where we still lose, and why we accept it" | Diagnosis critic r2 §8, §7 |
| Record hook named: `gate()` and `spellWord()` return the pick, position, retries and time; `ctx.record` and the three screens that call it their own way write the event | Build critic r2 correction 1 |
| Service worker: audio in its own long-lived cache, code cache versioned, previous code cache kept until next launch, 3.5 s network timeout, precache failures counted | Build critic r2 correction 2 |
| Overlay trap decided: `engine-overlay/` files are identical to their copies in `engine/app/src` [checked]; retire `sync_engine.py` and the overlay folder; edit `engine/app/src` only | Build critic r2 correction 3 |
| Skill data from the app's own lexicon (2,106 words, all with letters and sounds [checked]); foil alignment work dropped | Build critic r2 correction 4 |
| New-sound pacing: a day limit on sittings that bring a new sound, in `path.js`; "day" is the phone's local date (today the code uses UTC [checked]); pacing split out as its own small unit; it is new code (no limit exists today) | Build critic r2 correction 6 |
| Database upgrade has a rollback story: never lower the version; a write kill switch; a CI check that the version never goes down; what an old tab does | Build critic r2 correction 8 |
| "Read to me" lights sentence by sentence where sentence clips exist (L1, L2, L4), the whole text for L3 (one clip per text); word-by-word only when a word is tapped | Build critic r2 §7.8 |
| Extend the existing `check_decodable.py` to stories (plus a "heart word before its lesson" rule) instead of a new checker | Build critic r2 §7.7 |
| Facts fixed: 111 stories, **7,820 words, max 145** [checked]; L1.02's A text is 3 words (not a story); L2 to L4 story questions live in `english-reading-course`; play first load **about 500 to 600 KB gzip** measured on a stale build, to be re-measured, with a budget | Build critic r2 §1 |
| M1 split into M1a (CI, service worker, size gate, facts, overlay) and M1b (what a child and adult see). All 15 builder questions answered in the plan | Build critic r2 §4, correction 7 |
| M1b gains a printed QR card and a one-page "how to start" sheet; every growth item labelled "likely" or "bet" | Loop critic r2; lead ruling 8 |
| Install icon (Chromebook, desktop Chrome, Android) in M1b | Owner's new request; lead ruling 9 |
| New optional "big-screen tier" for Chromebooks and laptops (one-time model download, offline): its own late milestone, early spikes with pass/fail numbers, never blocking the phone tier | Owner's new request; lead ruling 9 |
| Grown-up gate decided: report and Listen with me open by press-and-hold with a spoken label (not the written sum); settings, share and outside links stay behind the sum | Build critic r2 §7.4 |
| Estimate raised to about 43 builder-sessions for the phone tier, plus about 8 for the big-screen tier | Build critic r2 §8 |
| Cactus Whistle facts verified by the coordinator (engine and runtime binaries Apache-2.0, browser build, English and 6 European languages only); Whistle is the listening witness on **both** tiers; first spike W0 is the blog's in-browser demo on the owner's Chromebook and a cheap Android with 20 course words, before any integration | Coordinator's verified facts; owner's request |
| v2's six disagreements accepted by the lead and folded in | Lead |

---

## 0. One-page summary

**What the learner will feel**
- The first tap is a sound. No questions, no sign-up, no paywall, ever.
- From M2, every lesson has a spoken step: "My turn" records the child, plays the teacher and then the child, and the child taps "I said it right". No machine judges it.
- Every turn closes warmly: the word's letters light up with their sounds, the word plays, and a praise line plays. A wrong pick fades to grey; after a second miss the right card glows and plays. Nothing turns red.
- An older child or anyone who taps "I can read some" gets a short tap-and-tile check and starts at their level, in the plainer grown-up look (no mascot, fewer and longer sittings, adult story text where one exists).
- Shaky sounds come back as "flowers to water": about 2 minutes of teaching (the sound with a cue, two close words, build, read), then an optional short story.

**What the grown-up will see**
- Icons with spoken labels on Home and the report (press and hold to hear).
- "Listen with me": one minute, the adult holds the phone while the child reads. If a word sounds different from the teacher's, the adult picks what the child said from two or three sound buttons.
- A report by sound that keeps "you heard", "built with tiles" and "tapped" apart.
- An "Install" button that puts Sound Garden on the phone's home screen or a Chromebook's shelf, in its own window, working offline.
- Sharing only when the adult presses it. A printed QR card and a one-page "how to start" sheet for handing to other families.

**What we build, in order** (sizes in section 12)

| # | Milestone | Exit in one line |
|---|---|---|
| M1a | CI, offline cache, size gate, facts, one source folder | CI green on master with deploy after CI; audio survives a deploy; `#/play` size measured and gated |
| M1b | What people see first | No red; L5 to L7 labelled practice; share preview; QR card and start sheet; in-app browser bar; older-child card; install icon |
| M2 | Speak and close | "My turn" in every lesson; every turn type closes the same warm way |
| M3 | Weakness record | 3a skills from the app lexicon; 3b event record and safe database upgrade; 3c day pacing and next-day warm-up |
| M4 | Placement (opt-in) | "I can read some" places at the first point under 90% |
| M5 | Thin grown-up view | Counts by sound, three evidence kinds apart |
| M6 | Helper and stories in | Stories checked and indexed with tap questions; four-step helper plus optional story for every L1 sound |
| M7 | Listen with me | Person-heard evidence with misreading pick, first-use practice |
| M8 | One-phone classroom | Many children on one phone, fast switch, daily check, printable page |
| M9 | Full report | Plain reasons, next step, printable sheet, share |
| M10 | Stories for thin sounds, then more | v, y, z, zz, qu, ff first |
| M11 | Pattern pages (a bet) | Real prerendered pages |
| M12 | Big-screen tier (optional) + witness | Whistle listening witness (both tiers, English only, never marks wrong) and a small local language model on Chromebooks and laptops, after spikes pass. Spike W0 (Whistle's own browser demo, 20 course words) runs first, during M1 |

**Gate on every milestone from M2 on:** a real child uses the build on the named phone before it is "done". The next milestone may be built against test fixtures while the child plays, so the calendar does not block the queue.

---

## 1. Ground truth

### 1.1 Facts checked in the code

| Fact | Evidence |
|---|---|
| Cards hold `box`, `wrongRun`, `due`; the picked card's type goes only to an in-memory trace | [checked] `scheduler.js`, `gate.js:138`, `audio.js:11` |
| `ctx.record(item, kind, r)` keeps `{item, kind, correct, mode}` and calls Leitner review; `gate()` returns `{judged, correct, attempts}` and drops which card was picked | [checked] `session.js:103-106`, `gate.js:135,145,160` |
| "Today" is the UTC date: `new Date().toISOString().slice(0, 10)` | [checked] `session.js:165` |
| No new-sound day limit exists anywhere | [checked] grep of `path.js`, `session.js`, `home.js` |
| Each Level 1 lesson already gives one sitting per new letter (`appSittings.A[].new`) | [checked] L1.02 to L1.12 |
| Database upgrade has no version branch, no `onblocked`, no `onversionchange` | [checked] `db.js` |
| App lexicon: `lexicon.json` + the three `levels/L*.json` lexicons = 2,106 words, every one with letters `g` and sounds `p`; every option target (1,292 entries) is in it | [checked] script |
| Option shapes: 831 true 2x2 (onset, vowel, both), 291 two "chain" foils, 122 (final, onset, both), about 50 others | [checked] `options*.json` |
| Foils that already have a word clip: 1,502 of 3,552. Targets with at least 2 one-sound misreadings already voiced: 327 | [checked] script against `audio_index.json` |
| Gate shuffles the cards at random each time (`gate.js:89`); `optionset.js` uses a seeded shuffle, so the same item can show in the same layout again | [checked] |
| Letter pick in Spell: target + 2 foils from letters met = 3 cards; 2 cards in the first lessons | [checked] `screens/spell.js:16` and `foilsFor` |
| Spell checks the exact letter order | [checked] `spell.js` (critic quote confirmed) |
| Stories: 111 texts under `read.A/B`, L1 in `lessons/L1.*.json`, L2 to L4 in `levels/L2-4.json` (the same L2 to L4 data is also copied in `lessons/L2-4.*.json`; **`levels/` is the source**). **7,820 words, max 145** (space-split). L1.02's A text is 3 words | [checked] |
| Story questions in the app: 36 strings, 3 per L1 lesson. L2 to L4 questions are only in `~/Documents/free_work/english-reading-course/course/level-N/lessons/*.md` | [checked] |
| Story audio: 476 `read:` clips, one per sentence for L1, L2, L4; one per whole text for L3 | [checked] `audio_index.json` (L3 count from build critic) |
| The alien-word line already exists (`ui:alienWord`) | [checked] |
| A wrong pick is red and shakes: `.opt.wrong` (oops tint, `#8E2F1F` edge, shake), `.tilebtn.wrong`, `.slot.wrong` (`--bad` border), `.fb.oops`; and `style.css:312` paints the third card's play button in the oops colour all the time | [checked] |
| Grown-up gate: a two-digit multiplication in digits, never spoken | [checked] `grownup.js:1,12` |
| Service worker: one cache `sg-v1` for code and audio; `skipWaiting` + `clients.claim`; activate deletes every other cache; network-first with no timeout; precache errors swallowed | [checked] `public/sw.js` |
| Manifest: `start_url ./#/play`, `display standalone`, `orientation portrait`, icons 192 and 512 "any maskable" | [checked] `public/manifest.webmanifest` |
| `engine-overlay/` holds 10 files; all 10 are byte-identical to their copies in `engine/app/src` today. `tools/sync_engine.py` copies them over `engine/app/src` and its `--source` mode overwrites `engine/content/*.json` from Sound Out | [checked] |
| `audio_needed_l5_7.json` is only named in a comment in `screens/session/kit.js`; no code reads it | [checked] |
| CI fails first at `check_ph_keys.py`: `engine_compat.py` imports `playwright`, `ci.yml` never installs it | Build critic r2 confirmed it with `gh run view` and a simulated missing module [I checked the import and the workflow] |
| Play first load: build critic summed every file `#/play` loads from the 2026-10-14 `dist/`: **499 KB gzip code and CSS, about 560 to 600 KB with fonts**. That build is stale | Build critic r2 [I checked the two largest chunks: 355 KB + 87 KB] |
| Live site: `https://orenda-project.github.io/sound-garden/` | [checked earlier; build critic via `gh api`] |
| Kokoro: decision 30 (owner, 2026-10-10) chose Kokoro for easy L2 to L7 clips; 4,803 of 9,105 clip keys are Kokoro | [checked] |
| Fork base: `engine/VERSION` says `3283e35`; synced from Sound Out `88e82d30` on 2026-10-14 and v5 sounds on 2026-10-16; forked, no sync promise | [checked] |

### 1.2 Chrome's built-in model (for the big-screen tier)

From Chrome's own pages, fetched today:
- `developer.chrome.com/docs/ai/prompt-api` (updated 2026-10-21): the Prompt API is listed for the web at Chrome 148 and for extensions at Chrome 138. Needs Windows, macOS 13+, Linux, or **ChromeOS on Chromebook Plus devices only**; at least 22 GB free; a GPU with more than 4 GB of VRAM, or 16 GB RAM and 4 cores on CPU; an unmetered connection for the first download. **"Chrome for Android, iOS, and ChromeOS on non-Chromebook Plus devices are not yet supported."**
- So an ordinary 4 GB Chromebook cannot use it. Whether "Chrome 148" means stable for all pages is not stated on the page [unverified].

### 1.2b Cactus Whistle (the listening witness, both tiers)

Verified today by the coordinator from cactuscompute.com/blog/whistle, the Hugging Face card `Cactus-Compute/whistle` and the GitHub repo `cactus-compute/cactus`:

| Confirmed | Not stated anywhere (keep [unverified]) |
|---|---|
| One 16.9 MB file; published 2026-10-02 | Any accuracy on children or accented speech (it is reported ahead of Whisper base on LibriSpeech and behind it on TED-LIUM and AMI; no numbers readable) |
| Weights Apache-2.0; engine Apache-2.0 **including the prebuilt runtime binaries** (closes the earlier licence gap) | ChromeOS support |
| Languages: English, German, French, Spanish, Italian, Dutch, Polish. **No Urdu**: it listens only to English reading | Whether it uses WebGPU |
| Word timestamps; keyword biasing through a keywords list; speech embeddings every 80 ms | Streaming |
| Browser build and a WASI component; the blog has a "runs locally in your browser" demo; card tagged webassembly | Phoneme output |
| Input 16 kHz mono; clips below a loudness threshold return an empty transcript (useful against silence) | Speed on anything but an Apple M4 Pro |

Earlier Sound Out spike (research-06, adult TTS clips, desktop CPU): correct words with keyword biasing; "cake" accepted as "take" at 0.83; isolated sounds and letter names unusable.

Rule on every tier: Whistle is a **silent witness**. A confident match to the target adds a small cheer and a small update; anything else shows nothing. **It never marks a child wrong.** Later idea only: its word timestamps could light words as the child reads aloud.

### 1.3 Owed by the owner

| Owed | Why | Needed before |
|---|---|---|
| Test phone (make, model, RAM, Android, Chrome version) in `docs/test-phone.md` | speed and memory numbers | M2 done (M1a and M1b do not wait) |
| **His Chromebook: make, model, RAM, "Chromebook Plus" or not, ChromeOS version** in `docs/test-chromebook.md` | big-screen spikes | big-screen spikes BS1 to BS4 |
| Playtest: his children, 3 days in a row after M3, then a session for each of M2, M4, M6, M7, M8 | no child has used the app | each milestone from M2 |
| One listener who reads little English tries Listen with me once | the design is for that person | M7 done |
| River voice budget (about 22k characters [estimate], section 11 question 3) | cue lines, questions, sentences, listener lines | M6 content run |
| Pick the "v" sound; listen to the 65-clip sample | open since 2026-10-14 | M1b |
| Read ElevenLabs commercial terms | never checked | M6 |
| Ask an Orenda-Project admin to verify the site in Google Search Console | sitemap and search clicks need it | M1b (not blocking) |
| Print and hand out 20 QR cards to families he knows | the one growth step most likely to bring a new learner | after M1b |

---

## 2. Bars, corrected claims, and where we still lose

| Bar | What it really shows (as fetched by the critics) | What we take |
|---|---|---|
| **Falou** (loop and feel) | speaking from minute one; a pass or fail on every item; situations; paywalls; red X | speak every lesson; close every turn; never a paywall or red |
| **Amira Learning** (diagnosis) | Listens to the child read aloud; "listens for what was read correctly, skipped, or changed"; finds "gaps in sound-spelling links"; a reinforcement-learning "Decide" step picks the next move; claims 90+ scaffolds. **It names no error categories** (it mentions "error types" in miscue analysis only) and does not publish its detection rule. Evidence for ESSA rates it "Moderate", 2 studies, 15,602 students, effect +0.15 (from a search result; the critic could not open the page). Sold to school districts, not families | a person hears the child; errors feed targeted practice |
| **Google Read Along** (help) | Word-level pronunciation help; the Android app runs offline; **its page says voice is sent to Google servers in limited cases**; it does not say it finds unlearned sounds; the 64% pilot figure has no sample size on the page | free, no login, offline on Android |
| **Teach Your Monster** (cheapest remediation) | "Graphemes that a child is struggling with will be repeated in the mini games more often" (confirmed on its page); no parent view of learned sounds on that page; an account in practice | missed sounds come back more often |

**Claims removed or corrected**

| Earlier text | Now |
|---|---|
| "Amira's page names error categories" (v2) | It names none |
| Amira "+0.64 on 178 readers" (teardown) | That study was Project LISTEN, Amira's predecessor (per a search result). Not used as Amira evidence |
| "Listen with me is the strongest evidence in the record" (v2) | A plausible method with known listener errors; weighted above taps by assumption until the replay (S2) |
| Read Along is the "no cloud audio" model | Read Along itself sends voice to Google in limited cases |
| Guess 0.05 / slip 0.10 for heard evidence | Guesses until the S2 replay |
| "Read to me with each word lit" | Sentence lighting where sentence clips exist; L3 whole text |

### Where we still lose, and why we accept it

| We lose on | To whom | Why we accept it for now |
|---|---|---|
| Sound-level evidence from the child's own voice | Amira | Machine judging of a young South Asian child's isolated sounds is not shown to work (report 05 cites a 2026 benchmark, PEDBench; not re-checked by us), and a false "wrong" teaches the wrong lesson. We use a person's ear with a misreading pick, which gets to the changed sound for one-sound errors. The Whistle witness (both tiers) waits for its spikes, never marks wrong, and has no accuracy figures on children or accents |
| Choosing the next practice adaptively across many scaffolds | Amira | One fixed four-step helper with a step-back rule is something we can build, check and explain to a parent. Its rule is open; Amira's is hidden |
| Variety for older children (videos, situations, competition) | Falou | No new art and no video budget. Placement and the grown-up look remove the "cat and sat" weeks; they do not add variety |
| Speech recognition on the word | Read Along | Same reason as row 1; Read Along also sends audio off the device in some cases, which we will not do |
| Real-text reading after Level 4 | any book-based product | The 111 stories end at Level 4; the off-ramp is the 46 practice texts plus a link list. We say so |

**Fitness for this child** (free, offline, no login, cheap phone, no school device): Amira cannot be used by this child at all; Read Along fits but does not find unlearned sounds; Teach Your Monster needs an account. These are access wins, not proof our method is good.

### Falou mechanic, our version, honestly

| Falou | Ours | Better or worse |
|---|---|---|
| Speak in the first minute | Lesson 1 asks the child to say the sound (existing); "My turn" recording in every lesson from M2 | Same from M2; "it heard you" only when a person listens |
| Pass or fail per item | Warm close per turn; no fail screen | Aim: same pace without shame. Not tested with a child |
| Situations | 111 stories with small situations; 55 adult texts | Worse in range |
| Short videos | none | Worse; accepted (no budget) |
| Personal start (questions) | Opt-in tap placement from M4 | Different; no questions to a child |
| Weak-word list | Flowers to water, four teaching steps | Aim: better; not tested |
| Streak | Garden only grows | Better for children |
| 160 to 290 MB | landing about 97 KB; play about 500 to 600 KB gzip before audio [stale build] | Better, still too heavy for 2G; budget in M1a |

---

## 3. Screens

### 3.1 First three minutes (person 1: mother, 6-year-old)

| # | Screen | Spoken? | Milestone |
|---|---|---|---|
| 1 | Landing: garden picture, one big "Play" button with a play icon, small "Install" button (if the browser offers it) | "Play" button speaks on press-and-hold | M1b |
| 2 | "Who is reading?": three cards with faces: "A child", "Older child (9+)", "A grown-up" | each card already has `data-say`; the new card gets one River line | M1b |
| 3 | Child: avatar picker (existing). No name asked; profile is "Child 1" | existing | today |
| 4 | Lesson 1 starts straight away (existing first-sitting flow). Home is seen after it | existing | today |
| 5 | Turn: hear a sound, tap it; or read-and-pick. Close as 3.2 | | M2 |
| 6 | "My turn": say the sound; hear teacher then yourself; "I said it right" | yes | M2 |
| 7 | End of lesson: existing celebration (sticker, seed to bloom) + row of word cards read today | | M2 |
| 8 | Home: garden; the big "next" button is the lesson node that pulses (existing) | node labels speak | today |

### 3.2 Turn close (all turn types, no new art) — M2

| Turn | Right | First miss | Second miss |
|---|---|---|---|
| Read-and-pick (gate) | card turns the existing "good" teal; letters light one by one with sounds (existing `repairSay`, short form); word plays; praise line (`teacher.right`) | picked card fades grey (no red, no shake); "Let's look again, sound by sound" (`ui:gateRepair`); sounds light and play | right card glows teal, its sounds light and play once; "We'll meet this one again" (`ui:gateReview`); next |
| Letter pick (spell) | letter turns teal; its sound plays | grey; teacher models the sound (`teacher.wrong`, existing) | right letter glows and plays; next |
| Build with tiles | slots turn teal; word plays | wrong slot border grey; the tile goes back to the tray; sound of the right letter plays | right letters fill in, glow, word plays; next |
| My turn | after "I said it right": letters light, word plays, praise | "Again": teacher plays, record once more | after 2 takes: praise for trying (`ack`), next |
| Blend with "I'll listen" | as gate right | "Not yet": teacher models (existing) | next |
| Listen-with-me word (M7) | child sees a star on the card | nothing shown to the child | nothing shown to the child |

Exit (DOM, not screenshots): after each turn type the driver finds the lit-letters class, the played clip in the trace, and no element with `animation-name: shake` or an oops colour.

### 3.3 Other screens specified

| Spot | On screen | Milestone |
|---|---|---|
| Flowers to water (Home) | strip under the garden, up to 3 flowers (existing flower art turned slightly down), each with its letter; tap starts the helper; done = flower upright. Track B: list "Sounds to practise" with play icons. First use: one spoken line "These are sounds to practise. Tap one." | M6 |
| A skipped day | nothing changes; garden as it was; "Welcome back" (existing) | today |
| Tap a word in a story | letters light with their sounds, then the word clip plays; no picture or meaning before the word is read | today (check in M6) |
| Read to me | sentence clips play in order with each sentence lit (L1, L2, L4); L3 plays its one clip with the whole text lit | M6 |
| Day limit reached | small sun picture, closed gate (existing icons), Sprig asleep (existing pose); spoken: "That's the new sounds for today. Let's play with the ones you know." Buttons: Stories, Flowers, Sound it out | M3c |
| Made-up words | "alien word" tag and `ui:alienWord` (both exist) | today |
| Grown-up entry for report and Listen with me | a grown-up icon on Home; press and hold 3 seconds (a ring fills, spoken "For grown-ups"); no reading needed. Settings, privacy changes, share and outside links stay behind the written sum | M5 |

Banned on any screen: BKT, Leitner, grapheme, phoneme, CVC, foil, pseudo, Arpabet, pL, witness, weak, fail, wrong, poor, behind. (Scan defined in M1b.)

---

## 4. Evidence and the learner model

### 4.1 Evidence kinds

| Kind | From | Weight (until S2 replay) |
|---|---|---|
| `heard` | Listen with me (with misreading pick); "I'll listen" on blend | strongest by assumption: guess 0.05, slip 0.10 [assumed] |
| `tiles` | Spell build, helper build, placement | strong: guess by formula below; slip 0.10 [assumed] |
| `tap` | read-and-pick, letter pick, placement | weak: guess by formula; slip 0.10 [assumed] |
| `self` | My turn "I said it right" | never moves a sound; shown as effort only |

### 4.2 Guess formulas (exact)

| Layout | Formula | Examples |
|---|---|---|
| Read-and-pick, any option set | For the sound at position P: **g = 1 / (1 + m_P)**, where m_P = number of foils whose sound list (`p`) equals the target's everywhere except at P. If m_P = 0, the item gives **no evidence** about that sound. Positions come from comparing `p` lists, not from the `cell` label | 2x2 {onset, vowel, both}: onset g = 1/2, vowel g = 1/2, final: no evidence. Two foils changing the same place: 1/3 |
| Letter pick | g = 1 / number of cards | 3 cards: 1/3; first lessons, 2 cards: 1/2 |
| Build with tiles (exact order) | k slots, n tiles: **g = (n − k)! / n!** | 3 slots, 5 tiles: 1/60; lesson 1, 3 slots, 3 tiles: 1/6 |
| Placement | same as the layout used | |

### 4.3 Rules

1. "Still growing" needs at least 5 judged tries **and** tries on at least 2 different local days **and** (BKT below 0.6 **or** a person heard the changed sound wrong on 2 different days). No rule skips the floor.
2. **"Knows it" needs a next-day pass AND at least one right answer that is not a real word picked by tap: a made-up word (any kind), a tile build, or a heard read.** Real-word taps alone never make "knows it".
3. Real and made-up words are counted apart and shown apart.
4. Tap updates only the sound at the changed position (rule 4.2). Tiles and heard update every sound in the word, except heard with a misreading pick (4.4).
5. **Option position:** every read-and-pick and letter pick uses a fresh random order (replace the seeded shuffle in `optionset.js` for judged items). Each tap event stores the position picked (0 to 3). If at least 14 of the last 20 taps are in one position **and** tap accuracy in those 20 is under 60%, tap evidence from that session gets weight 0 and the adult report says "taps looked patterned today" [threshold to tune on S2].
6. Priors fixed and versioned; `pL` stored with the prior version. Counters always kept; if S2 shows BKT and counters disagree, the report shows counters.

### 4.4 Listen with me evidence

| Listener taps | Evidence |
|---|---|
| "Same" | positive on every sound of the word |
| "Not the same" → a misreading button | negative on the one changed sound; positive on the others; `confusedWith` = target sound and the misreading's sound at that position |
| "Not the same" → "Something else" | weak negative (one quarter of a heard miss) on each sound; low confidence; never enough alone for "still growing" |
| Child self-corrects | the listener is told (first use): "If your child fixes it, tap what they said last" |

### 4.5 What each kind cannot know

| Kind | Cannot know |
|---|---|
| tap | whether the child can say the sound; any sound no foil changed; whether one right tap was luck; a mis-tap vs a confusion; reading speed |
| tiles | whether the child can read (it is spelling from hearing); copying, if the word is visible (it is hidden during the build) |
| heard | a sound the listener cannot hear (vowels, for a listener with little English); accent vs error; two-sound errors (they go to "something else") |
| self | anything |

---

## 5. Milestones

### M1a. CI, offline cache, size gate, facts, one source folder

**The 15 builder questions, answered**

| # | Question | Answer |
|---|---|---|
| 1 | Which base? Which branches are dead? | `master`. Delete `wip/m2` (dead, superseded) and the merged `port-sound-out` (local and remote) and its worktree. Remove the leftover agent worktree. Leave `brag-video` and `scrub-names` untouched (owner's decisions pending) |
| 2 | CI: install Playwright or drop the import? Which Node? | Add `pip install playwright==<pinned version>` (Python package only, no browsers) to `ci.yml`. Keeps both checkers unchanged. Node 22 in every workflow |
| 3 | Pages after CI: how? | One workflow file: `ci.yml` gets a `deploy` job with `needs: test`, only on push to `master`. Delete `pages.yml` |
| 4 | Which numbers does `facts.py` own, in which files? | Sounds 43, levels 7, lessons 108 (62 checked, 46 practice), stories 111, story words 7,820, clip keys 9,105. Files: `README.md`, `TODO.md`, `index.html` meta description, `src/ui/landing.js`. Format: a dict in `tools/facts.py` computed from the data; `--check` greps each file for each number pattern and fails naming file and line |
| 5 | Which stale notes? Safe to delete? | `engine/content/audio_needed_l5_7.json`: only a comment names it (`screens/session/kit.js:6`); replace its content with one line "rendered; see audio_index.json" and fix the comment. `TODO.md`: remove "put the site live". `plan/PROGRESS.md`: add a first line "Stale since 2026-10-09; see plan/falou-gauntlet/PLAN-v3.md" |
| 6 | The untracked `.ogg` files? | Leave them untracked and uncommitted. They are not in the index and not in git. `facts.py` counts indexed clips only |
| 7 | Wrong-pick style: which selectors, colours, voice? | That is M1b (question answered there) |
| 8 | L5 to L7 label wording, spoken? | M1b |
| 9 | In-app bar details | M1b |
| 10 | Older child card | M1b |
| 11 | `og:image`, `robots.txt`, sitemap | M1b |
| 12 | Size gate: which files, fonts, baseline? | Build `master` fresh. Load `#/play` in Playwright with cache disabled; sum transfer sizes (gzip) of every JS, CSS and font request until the first lesson button is visible. Store in `tools/size_baseline.json`. CI fails if `#/play` exceeds baseline + 10% **or** 650 KB gzip with fonts, whichever is lower. Target for later work: 450 KB [target] by splitting the content chunk per level |
| 13 | Service worker design | Section below |
| 14 | `check_words.py` scope | M1b |
| 15 | Overlay trap | `engine-overlay/*` is identical to `engine/app/src` today [checked]. Delete `engine-overlay/` and `tools/sync_engine.py` (content and code), and write in `engine/FORK.md`: "edit `engine/app/src` and `engine/content` only; Sound Out fixes are copied by hand, file by file". Add a CI check that `engine-overlay/` does not come back |

**Service worker (new design)**
- Two caches: `sg-code-<build id>` (app shell, JS, CSS, fonts, JSON) and `sg-media-1` (audio, word pictures, practice PDFs). Media is never deleted by a deploy.
- On activate: delete code caches older than the **previous** one. Keep the previous code cache until the next launch, so an open lesson can still load a lazy chunk from the old build.
- New code takes over on the next launch, not mid-lesson: no `skipWaiting` while a client is in a lesson; the page shows nothing and updates on next open.
- Network-first requests race a 3.5 second timeout, then serve the cache.
- Precache counts failures and stores the count; `tools/check_offline.py` runs in CI against `dist/` and fails if any listed asset is missing.

**Exit test (M1a)**
1. `gh run list --branch master --limit 3 --json conclusion`: 3 successes; the log shows `check_ph_keys.py` and `check_practice_links.py` passed.
2. A test commit that breaks a check produces no deploy job run.
3. `facts.py --check` exits 0; plant "109 lessons" in README, exits 1 naming the line.
4. SW test (Playwright): play 5 clips, deploy a new build id, reload: the 5 clips load with the network off. A lesson open across a deploy loads its next lazy chunk.
5. With network throttled to "never respond", `#/play` shows from cache within 5 seconds.
6. `size_budget` prints the landing and `#/play` numbers and fails when a 100 KB file is planted.
7. `engine-overlay/` and `sync_engine.py` are gone; CI check passes.

### M1b. What people see first

| Item | Decision | Where |
|---|---|---|
| Wrong pick (question 7) | `.opt.wrong`, `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops` use a neutral grey (`--muted` family, text contrast at least 4.5:1); shake removed; `style.css:312` third-card play button uses the normal play colour. `teacher.wrong` voice kept (it models the answer, it does not say "wrong") | `style.css`, `motion.css` |
| L5 to L7 label (question 8) | Lesson list and session start: "Practice. Read and check yourself." No new clip: L5 to L7 learners read | `screens/session/index.js`, `levels.js`, landing |
| Share tags (question 11) | `og:image` = `public/og.png`, 1200x630, built by a script from the existing landing hero art; absolute `og:url`, `og:image`, canonical: `https://orenda-project.github.io/sound-garden/`. **No `robots.txt`** (crawlers read it only at the domain root, which we do not control [memory]). `sitemap.xml` yes; useful once the site is verified in Search Console (owed) | `index.html`, `public/` |
| QR card and start sheet | One A5 card: QR to `https://orenda-project.github.io/sound-garden/#/play`, the garden picture, three icons (phone, tap, ear) and one line in English: "Free. No sign-up. Learn to read English." One A4 "how to start" sheet: 4 picture steps (open the camera, point at the QR, tap Play, press Install). Black and white safe. Urdu version is a proposal needing native review | `public/print/qr-card.pdf`, `public/print/start.pdf`, built by a script |
| In-app browser bar (question 9) | Detect `; wv)`, `FBAN`, `FBAV`, `Instagram`, `Line/`, `MicroMessenger` in the user agent; show on landing and `#/play` a thin bar with an "open outside" icon and "Open in Chrome for sound and saving" plus a copy-link button; dismiss with ×, remembered in local storage; not spoken. Rumi's own data says forwarded links mostly open in the phone's browser, so this is a minority path | new `src/inapp.js` |
| Older child card (question 10) | Third card "Older child (9+)" with the existing adult face; creates a Track B profile named "Reader N"; no avatar step; Track B onboarding text changed from adult wording to neutral ("Let's start reading.") | `onboarding.js` |
| Install icon | Manifest: `orientation` from `portrait` to `any` (big screens), `display: standalone`, `id`, separate `maskable` and `any` icons (today both icons are marked "any maskable"), screenshots for the install sheet. An "Install" button that appears only when `beforeinstallprompt` fires (Chrome on Android, ChromeOS, desktop); on iPhone a small picture sheet "Share → Add to Home Screen". Opens in its own window; offline from M1a | `public/manifest.webmanifest`, `src/install.js` |
| `check_words.py` (question 14) | Scans strings in `teacher_lines.json`, `ui_lines.json`, `guide.json`, and the visible text of 12 named screens walked by Playwright. Allow-list: the guide's quoted advice ("Do not say 'wrong'") | `tools/check_words.py` |

**Exit test (M1b)**
1. Driver clicks a wrong card: computed `animation-name` is `none`, background is the grey token, no oops colour anywhere on screen.
2. Driver opens L5.01: the text "Practice. Read and check yourself." is visible.
3. Script fetches the live HTML: `og:image` and `og:url` are absolute, image is 1200x630 and under 300 KB. Person check once from a WhatsApp number that has never seen the link.
4. Driver with three user agents: Chrome (no bar), `; wv)` (bar), `FBAN` (bar). Person check from one real WhatsApp message.
5. "Older child (9+)" creates a Track B profile with no avatar step and no mascot in lesson 1.
6. Manifest passes a schema check; on the named phone and on the owner's Chromebook, Install puts an icon on the home screen or shelf, it opens in its own window, and lesson 1 runs with the network off (person check, rows in `docs/devices.md`).
7. QR card scans to the play link on 2 phones; both PDFs are one page each (page count check).
8. `check_words.py` passes.

### M2. Speak and close

**What changes:** every lesson has "My turn" after the blend step and after one story line; every turn closes as in 3.2.

**My turn (minimal)**
- Before the first use: pre-screen with the existing Sprig "listening" pose (it exists in the buddy set [checked name in r2 critic: "listening pose" from Sound Out; confirm in `buddy.js`]; if not, the plain mic icon): "Sprig would like to hear you. Your voice stays on this phone." Buttons "OK" and "Not now".
- Check `navigator.permissions.query({name: 'microphone'})` first. Only `denied` switches to "Say it out loud". A dismissed prompt (also `NotAllowedError`) asks again next time.
- Open the stream when the My turn screen opens; record on tap (ring fills, 4 s ceiling); ignore the first 150 ms; stop all tracks right after; play the teacher clip then the child's take in one promise chain through `audio.js` (same `current` slot and `halt()`).
- Errors `NotAllowedError` (when `denied`), `NotFoundError`, `NotReadableError`, `SecurityError`, `AbortError`, `OverconstrainedError`, no `MediaRecorder`, no `getUserMedia`, insecure context, the artifact build: all go to "Say it out loud" (teacher plays, then the two buttons), with no error shown to the child.
- Format: `audio/webm;codecs=opus` (Android Chrome); keep `audio/mp4` check for Safari.
- Cleanup: revoke the blob URL, empty chunks, stop tracks on screen leave (`router.js` `onLeave`), on `visibilitychange`, and on a zero-byte `onstop`. Never `IndexedDB.put` or `Cache.put` a recording.
- Event: `ev: "self"`, buffered in memory until M3 exists.

**Exit test**
1. Chromium with fake media: granted, denied, no device: every screen reaches its next button; no audio blob in IndexedDB, Cache Storage or the network log.
2. DOM checks per turn type as in 3.2.
3. Device table rows (named phone + one other): pre-prompt shown, record works, playback loud on the speaker (not the earpiece), mic indicator off after recording.
4. Owner playtest: the child uses My turn at least 3 times in one lesson without being told again (yes/no).

### M3. Weakness record

**M3a. Skills from the app lexicon (1 session)**
- Source: the app's own lexicon (`engine/content/lexicon.json` + `levels/L*.json` lexicons; 2,106 words with `g` and `p`). Not `lexicon_full`.
- `engine/content/skills.json`: 101 skill ids `<grapheme>:<sound>` (course ids from `gpc.json` and `levels/L*.json` `g2p`), plus a table mapping options' lower-case Arpabet and IPA to course sound ids (needed to name a foil's sound).
- Word skills computed at build into a **separate dynamic chunk** (never a static import, so the first load does not grow), prefetched on idle.
- Foils need only their `p` list (already in `options.json`) to name `confusedWith`. No foil alignment.
- The 39 story words with no lexicon entry are not counted and not playable by tap; listed in the build output.
- Exit: every option target and every lexicon story word has a skill list; every id exists in `skills.json`; a test list of 30 words with expected ids (in the plan's test file) matches exactly; `c`, `k`, `ck` → sound `k`.

**M3b. The record (4 sessions)**

Hooks (named):
- `gate.js`: `gate()` returns `{judged, correct, attempts, picks: [{w, cell, pos, t}], rt}` (every pick, first and retry, with on-screen position and time).
- `screens/spell.js`: `spellWord()` returns the tiles placed per try, tray size n, slots k, time.
- `ctx.record(item, kind, r)` in `session.js:103` writes one event per pick in `r.picks` (or one for `r` when there are none); the three screens that call it their own way (`screens/warm.js`, `screens/spell.js`, `screens/blend.js`) pass the new fields.
- A light `ctx` for flows outside a sitting (helper, placement, Listen with me, classroom), modelled on `practice-hub.js:173`; one module `engine/app/src/flowctx.js` used by all of them.

Event:
```
{ id: "<pid>:<t>:<seq>", pid, t, day: <phone local date YYYY-MM-DD>, schema: 3,
  sit, step, item, kind: "real|made-up|letter|heart|sound",
  ev: "tap|tiles|heard|self", first, correct,
  pick: { w, pos, cell },                 // tap only
  layout: { cards, m: {<sound>: m_P} } | { n, k },   // for the guess formula
  confusedWith, at: <position index>,      // from p-list comparison
  rt, replays, prior: "p1" }
```
Skill state: lifetime counts by kind, real/made-up counts, distinct days (last 10), `pL`, `prior`, `taughtDay`, `retrievedDay`, `migrated`. Cards gain `born` (date first created). Anything "this week" or "last 7 days" is computed from events through the `[pid, day]` index, capped at the last 2,000 events per request.

**Database upgrade, step by step**
1. `VERSION = 2`; `onupgradeneeded` branches on `oldVersion`: `< 1` creates the v1 stores; `< 2` creates `events` (`pid`, `[pid, day]`) and `skills` (`pid`).
2. `onblocked`: screen "Please close the other Sound Garden window" with Retry. `onversionchange`: if a sitting is running, finish it and then close and reload; else close and reload.
3. Old tabs running v1 code cannot be changed; they keep working until closed; the new tab waits on the blocked screen.
4. If IndexedDB fails (private mode, some WebViews), events go to memory and are dropped; lessons never wait on a write.
5. Backfill per profile in idle time: each passed sitting with `new` sounds → skill with `n` zero, `taughtDay` = the local date of `rec.at`, `migrated: true`.
6. Roll-up: last 20,000 events kept; older fold into counters, 500 at a time, idle only.
7. `navigator.storage.persist()` after the first finished lesson.
8. Compound index needs Chrome 58+ (listed in `docs/devices.md`).

**Rollback story:** the database version never goes down. If M3b has a bug, the fix ships forward; a setting `eventsOff` in a hot-fix build stops event writes while keeping version 2. A CI test reads the last released `db.js` version and fails if the new one is lower. Never redeploy pre-M3 code.

**M3c. Day pacing and next-day warm-up (1 session)**
- `day` = phone local date everywhere, including `prog.days` (fix `session.js:165`).
- Rule in `path.js states()`: **after 2 sittings that bring a new sound on one local day, the next sitting with a new sound opens tomorrow.** Sittings with no new sound, review, stories, flowers and Sound it out stay open. Counting by sound: `k` and `ck` after `c` are new letters for the same sound; whether they count is owner question 4 (recommended: they do not count).
- Next-day warm-up: the first sitting of a new local day starts with yesterday's new items (cards with `born` = yesterday), tap or tiles, first try counts.

**Exit test (M3)**
1. Driver: rows in `events` equal the `gate-answer`, `spell-word` and `warm-pick` entries in `window.__engine.trace`, one per pick including retries.
2. Migration: seed `tests/fixtures/db-v1.json` through a script that opens version 1; open v2; profiles, progress, cards, stickers, village deep-equal as JSON; skills exist with `migrated: true`; Home shows the same garden.
3. Two tabs: second shows the close-other-window screen; an old-build tab open during the upgrade does not corrupt data.
4. Clock: at 23:30 and 00:30 Pakistan time the day follows the phone's local date; the day limit opens the third new-sound sitting the next local day.
5. 10,000 events: median write under 2 ms on a laptop in CI; under 10 ms on the named phone [target, blocked on `docs/test-phone.md`].
6. Owner form `docs/playtest-m3.md`: did the child finish the day 2 and day 3 warm-ups (yes/no).

### M4. Placement (opt-in)

"I can read some" on the "Who is reading?" screen and in the grown-up corner. Night one stays a lesson for everyone else (owner decision 3).

| Course stage (`english-reading-course/course/level-0/placement-test.md`) | In the app |
|---|---|
| 0 intake | dropped for children |
| 1 oral sound games | only with a listener; else skipped, L1.01 stays in the path |
| 2 letter-sound grid | hear a sound, tap the letter (letter-pick formula) |
| 3 decoding ladder, 5 tiers, real + made-up | **build with tiles first**, then read-and-pick |
| 4 one-minute reading | with a listener only (M7); else on paper |

- Rule: first checkpoint under 90%; never skip a gap; stop a tier after 2 misses in a block.
- "Placed" record: `{passed: true, placed: true, at}` per sitting before the start point; placed letters become `known` for spell foils; `taughtDay` = placement day; their items join the next-day warm-up.
- Placement lands in Track B look.

**Exit:** the bank build prints counts and fails if a tier has fewer than 8 real or 8 made-up items; 20 scripted profiles land on the lesson in `tests/placement-table.json`, 20 of 20; a random-tap guesser places no higher than L1.05 in 50 seeds; a non-reader finishes in under 3 minutes; owner playtest with one child who reads some (yes/no: "started at a sensible place").

**What still will not hold a bored 9-year-old (honest):** no videos; no competition or game layer beyond the garden; stories are short (70 words on average) and only 55 have adult text; Level 1 to 2 words are short by nature; pictures are flat and child-like; the landing page is a garden. Placement removes weeks of "cat and sat"; it does not add variety.

### M5. Thin grown-up view

Opened from the grown-up icon by press-and-hold (3.3). Each taught sound as a big letter card with a play icon; under it three icon counts: ear ("heard"), tiles ("built"), finger ("tapped"), each as "3 of 4". A dot on "still growing" sounds. Every heading and icon speaks when held (River, about 15 lines). Words shown are only "heard", "built", "tapped", "practise" (no "evidence types", no "still growing" as text; the dot carries it, with a spoken label). Urdu: proposal, after native review.

**Exit:** 10 fixtures in `tests/fixtures/children/*.json` show the same counts as the database; every label has a clip; contrast 4.5:1; `check_words.py` passes; owner reads his child's page and marks it true or not (person check).

### M6. Helper and stories in

**M6a. Stories (3 sessions)**
- Index `engine/content/stories/index.json` (read from the content chunk; no `public/stories/` copy): 110 texts (L1.02's 3-word text excluded), lesson, track, words, skills.
- **Extend `tools/check_decodable.py`** to read `read.A/B` text: each word's graphemes must be taught by that lesson; **a heart word before its own lesson is a leak** (this catches "put" in L2.01, taught as a heart word in L2.06). Leaks listed; each fixed by a one-word swap by a person, or the text is marked "read together" and not used by the helper. A sound-level check is built only if grapheme checking proves too weak.
- Tap questions on meaning: 2 per story, 3 word choices, literal, answer word present in the story; drafted from L1 app questions and the L2 to L4 questions in `english-reading-course`. 220 questions; River clip per question, per level, loaded on demand (not in the core prefetch).
- Off-ramp after L4: the 46 L5 to L7 practice texts, then a page "More to read, free" with links only [memory; check each link and licence]: StoryWeaver, Bloom Library, Unite for Literacy. It says: "These books use all the letter patterns. Read them with a grown-up." This is a handoff, not a path, and the plan says so.

**M6b. Helper (4 sessions)**

| Step | On screen | Uses | Time [estimate] |
|---|---|---|---|
| (a) Sound + one cue | letter big; teacher's sound (43 clips); one spoken mouth cue | `ph:<x>:pure`; new cue line | 15 s |
| (b) Contrast pair | two cards without pictures; teacher says one; child taps; 4 rounds; the pair from the child's own `confusedWith`, else the commonest foil for that sound | options pairs; `w:` clips | 30 s |
| (c) Build 2 words | Spell tray; **the word is hidden while building** | `spell.js` | 40 s |
| (d) Read those 2 words | read-and-pick, or aloud with a listener | `gate.js` | 20 s |
| (e) Optional story | button "Read a story with this sound"; a story decodable from this child's taught set with the sound at least 4 times. **Thin sounds (v, y, z, zz, qu, ff): 3 decodable sentences instead**, until M10 stories exist | index; sentence clips | 60 to 120 s |
| (f) Step back | runs on a **later day**: if (b) or (c) is missed twice on two different days, the next helper for that sound starts with the sound it depends on, and the report says "We went back to 'c' first." | `depends.json` (101 rows) | — |

**Length:** steps (a) to (d) are about 2 minutes; that is one helper round. The story is a separate, optional button. No cut-off in the middle of a step.

**New content:** 51 cue lines (31 L1 + 20 L2); 18 thin-sound sentences (3 x 6), checked by the extended checker; 101 dependency rows (teacher check); about 40 made-up words for thin sounds with River clips.

**Exit:** checker flags the L2.01 "put" and any planted heart-word-before-lesson; 220 questions each with its answer in the story; for all 31 L1 sounds steps (a)-(d) build with at least 6 items; fixtures with `a|i` confusion get the a/i pair 10 of 10; step (f) fires on the second failing day, not the first; offline cold open of a story from each level; owner playtest: the child finishes one helper round without help (yes/no).

### M7. Listen with me

**First use (once, spoken, with pictures):** "Your child reads a word. Tap the ear to hear our teacher say it. Is it the same? If not, tap what your child said." Worked example on screen: word "cat"; the ear plays "cat"; a recorded "child" reads "cot" (River saying the misreading); the listener is shown tapping "Not the same", then the "cot" ear button. Then a **3-word practice on known audio** (River saying 2 right and 1 misread word): the listener must mark it; if they miss, the example replays once. Result kept as `listenerCheck: 3/3` (shown in the report).

**Word by word (default):**
1. Word big for the child; no picture.
2. Listener taps the ear: teacher's word plays.
3. Two big buttons: thumbs-up "Same", curved arrow "Not the same".
4. After "Not the same": 2 or 3 ear buttons, each a one-sound misreading (first, middle or last sound changed), plus "Something else" (a question-mark icon). The listener taps the one that sounds like the child.
5. Picture (if any) appears after the listener has judged.

**Misreadings: computable from the app's own data.** They are the item's one-sound foils in `options.json` (a foil whose `p` differs from the target's at exactly one position). 327 targets already have at least 2 such foils with a recorded word clip [checked]; the first Listen-with-me word pool uses only these, so **no new audio is needed to start**. Extending the pool needs up to 1,151 short foil-word clips [checked count; about 6k characters, estimate].

**Words per minute:** 10: 4 from unsure sounds, 2 made-up, 2 recently learned, 2 well known (ends on wins). Whole-text mode for a reading listener stays as in v2, without the misreading step (taps on words → `something else` weight) [simpler; tune later].

**Close:** the child sees their 10 word cards, a star on each one read; the listener sees "Thank you" and "8 of 10 the same". Evidence as 4.4.

**Exit:** first-use example and practice run in a driver; misreading buttons appear for 100% of pool words; events carry `confusedWith` only for a picked misreading; a listener who reads little English finishes 10 words alone (person check); S2 replay compares heard marks with tiles (reported).

### M8. One-phone classroom

As v2 M6: class of N children "Child 1..N" with numbered avatars; switch grid, 4 per row, under 2 s per switch on the named phone; whole-class mode; daily check = Listen with me with 3 words per child; printable class page (counts only, one A4, print CSS, no PDF library); words Advance / Practise / Re-teach. **Exit:** 45 fixture children; driver switch under 2 s; PDF page count 1; a driver 3-word check under 20 s per child (floor), plus one real timed run by a teacher (person check; a Taleemabad class needs the approvals in section 8).

### M9. Full report

Adds plain reasons ("mixes up a and i in the middle of words", from `confusedWith` and `at`), "may be remembering words" when made-up lags, the step-back note, the listener check score, one next step (Advance / Practise / Re-teach), "taps looked patterned" when rule 4.3.5 fired, share (text, local QR, one A4 page; behind the written sum because it leaves the app). **Exit:** 10 fixtures; PDF page count 1; banned-word scan; owner marks each line true or not.

### M10. Stories for thin sounds, then more

First, exactly v, y, z, zz, qu, ff: 2 stories each (12), generated by Claude Haiku 4.5 from the allowed word list, checked by the extended `check_decodable.py`, read in full by a person (log in `stories/review-log.json`), voiced in River after the read, one picture each (FLUX.2 klein + style LoRA, human pick). Then other sounds with fewer than 2 stories. **Exit:** every thin sound has at least 2 stories that pass checker and human read; the helper's step (e) switches from sentences to stories for them.

### M11. Pattern pages (a bet)

Real prerendered files `sounds/<pattern>/index.html`; app stays on `#/play`; each page links to `../../#/play/lesson/Lx.xx`; 0 failed requests at every depth; not precached; excluded from the size gate; the service worker returns a small "You are offline" page (not the landing page) for an uncached pattern page. Bet: search takes months and we cannot count visits.

### M12. Big-screen tier (optional; Chromebooks and laptops only; never blocks the phone tier)

**What it is:** on a Chromebook or laptop, an adult can turn on "Extra help on this computer". Sound Garden downloads a model once, keeps it in browser storage, and uses it offline. Nothing leaves the device. The phone tier is unchanged.

**Listening witness on both tiers.** Whistle (1.2b) is the witness on the big screen **and**, if spikes W0 and S7 to S10 pass on the named phone, on the phone tier too (opt-in, lazy 16.9 MB download with the size shown first). It is not a language model, so the "no language model on the phone tier" rule does not apply to it. English reading only.

**Jobs**
| Job | Model | Rule |
|---|---|---|
| Listening witness (both tiers) | Cactus Whistle (16.9 MB) keyword-biased to the target, its foils and the M7 misreadings; fallback Vosk small, closed grammar | a confident "yes" adds a small cheer and a small `heard`-like update; anything else shows nothing; **never marks speech wrong** |
| Choose and explain helper pieces; talk with the adult | a small local language model (Chrome's built-in model where available; else a small open model via WebGPU or WASM) | picks among pre-built pieces (pairs, words, stories) and writes the adult explanation; **any text for the child to read must pass the on-device decodability checker** (a JS port of the extended `check_decodable.py` rules and the taught set) before it is shown; if it fails, a pre-built piece is used |

**Early spikes (run during M1 to M3, cheap, owner's Chromebook)**

| # | Spike | Pass | Fail means |
|---|---|---|---|
| **W0 (first, cheapest)** | Open the Whistle blog's in-browser demo on the owner's Chromebook and on a cheap Android phone; an adult reads 20 course words aloud (10 L1 CVC, 5 L2, 5 made-up), then a child reads the same 20 if the owner agrees; no integration work | the demo loads and runs on both devices; at least 16 of 20 adult reads transcribed as the target; note load time, any crash, and the child result as information only | no integration on that device; try Vosk demo |
| BS1 | Chrome built-in model on the owner's Chromebook: `LanguageModel.availability()` from a normal web page | returns available or downloadable on that device | expected on non-Plus Chromebooks per Chrome's page (1.2); use BS2 only |
| BS2 | Small open model in the browser on a 4 GB Chromebook (candidates [memory, sizes unverified]: SmolLM2-360M-Instruct, Qwen2.5-0.5B-Instruct, Gemma 3 270M), WebGPU first, WASM fallback | download at most 400 MB; load from cache at most 30 s; peak tab memory at most 1.5 GB; at least 5 tokens per second; 0 tab crashes in 10 runs | no language model job; witness only |
| BS3 | Storage: `navigator.storage.persist()` granted when installed; `estimate()` quota at least 2x the model; model still there after 7 days and 3 restarts; behaviour when the disk is nearly full | all four hold | download on each use is not allowed; job dropped |
| BS4 | Licence of each candidate on its own model card | licence allows free public use and redistribution of outputs; noted with card URL and date | candidate dropped |
| BS5 | Whistle WASM on the Chromebook with the S7-S10 tests (load, memory, child-speech accept/reject with a person as truth, silence) | as section 9 S7 to S10 | no witness |
| BS6 | Checker on device: the model writes 20 child sentences for 3 sounds; the JS checker rejects every undecodable one (compared with the Python checker) | 100% agreement with the Python checker | no child-facing generated text |

**Milestone exit (after spikes pass):** opt-in screen shows the download size and a Wi-Fi hint; the model loads offline after one download; witness never shows a negative; 0 child-facing generated texts that fail the checker in 200 tries; the phone tier's size gate is unchanged.

---

## 6. How we will know a new student arrived

| Likely to bring a learner | Bet | We can see | We cannot see |
|---|---|---|---|
| Printed QR card handed out by people the owner knows (M1b) | Pattern pages (M11) | Search Console clicks (once verified) | visits from QR, WhatsApp or direct links |
| One-phone classroom (M8), if a teacher finds it | Share preview fixes (they help people who already have the link) | what a teacher or parent tells us | learner numbers, returning users, installs |
| Word of mouth from a family whose child read | Install prompt (keeps learners, adds none) | classroom use the owner sees in person | anything per child |

No analytics, by promise. We do not claim learner numbers.

---

## 7. Model table

| Job | Tier | Primary | Fallback | Runs where | Learner download | Licence | Spike first |
|---|---|---|---|---|---|---|---|
| Learner model | phone | BKT per skill, guess by formula (4.2), versioned priors | counters | browser | under 5 KB [target] | own code | S2 replay |
| Skills of a word | phone | app lexicon `g`/`p` | none (unlisted = not diagnosed) | build + lazy chunk | small [estimate 20 to 40 KB gzip] | own data | M3a exit |
| Decodability check | phone (build) / big screen (device) | extended `check_decodable.py`; JS port for M12 | human read | build time; device in M12 | 0 / small | own code | S3, BS6 |
| Story writing (thin sounds) | build | Claude Haiku 4.5, then Sonnet | Qwen3 14B to 32B, logit masking, spark server | build time | 0 | commercial API; Qwen3 Apache-2.0 [memory] | S4 |
| Teacher voice (new clips) | build | ElevenLabs River `eleven_v4` | proposal only: Kokoro af_river (4,803 keys already) or Qwen3-TTS; owner blind listen first | build time | 2 to 15 KB per clip [checked range] | ElevenLabs terms **unchecked** | S5 (optional) |
| Isolated sounds | phone | 43 human-picked clips | none | static | existing | as made | none |
| Clip QA (pre-filter) | build | Whisper two-stage + signal gates | wav2vec2-xlsr alignment | build / spark | 0 | MIT [memory]; Apache-2.0 [report 05] | none; ear is final |
| Pictures (thin-sound stories) | build | FLUX.2 klein 4B + style LoRA | SDXL + LoRA | spark / GTX 1070 | WebP 10 to 15 KB [target] | Apache-2.0 [search]; OpenRAIL [search] | S6 |
| Urdu labels | build | Claude draft + native review | NLLB-200 draft | build time | small | NLLB-200 [memory: CC-BY-NC, check] | S12 |
| Read-aloud judge | phone | a person (Listen with me + misreading pick) | "I said it right" (self, not counted) | phone | 0 | n/a | S2 |
| Listening witness (English reading only) | **both** (phone only if spikes pass on the named phone) | Cactus Whistle | Vosk small | browser WASM, opt-in, lazy | 16.9 MB [verified]; Vosk 40 to 50 MB [memory] | Whistle weights and engine incl. runtime binaries Apache-2.0 [verified by coordinator]; Vosk Apache-2.0 [memory] | W0, then BS5 / S7 to S10 |
| Local language model | **big screen** | Chrome built-in (Chromebook Plus and desktop only, per Chrome's page) | small open model via WebGPU/WASM | Chromebook/laptop, opt-in | built-in: managed by Chrome (22 GB free needed); open: under 400 MB [target] | built-in: Google terms [unverified]; open: per model card (BS4) | BS1 to BS4, BS6 |
| Live phoneme diagnosis | none | none | none | n/a | 0 | n/a | S11 (expected fail) |
| Web Speech API | not used | n/a | n/a | n/a | n/a | sends audio to Google by default [search] | refused |

---

## 8. Needs approval (Taleemabad, Rumi, teachers, Balochistan)

| Item | Who | Never |
|---|---|---|
| Rumi link, class code through Rumi, Rumi `reading-assessment` hint | owning Rumi team + Kamal's fresh go | |
| Showing Winter School lesson plans or placement items | WSP programme owner | |
| Offering our stories to WSP rung 6 | WSP programme owner | |
| M8 in a Taleemabad class with children | programme owner + safeguarding contact | |
| Any message to a teacher | Kamal's fresh go; pull only | reminders, usage pushes, rankings, supervisor feeds |
| QR cards handed out through a Taleemabad programme | programme owner | handing them out as a usage push |
| Class counts to any organisation | Kamal + programme owner; cells under 10 "<10" | per-child data |
| Winter School letter order | a question for its owner | changing our order |

---

## 9. Spikes in run order

| # | Spike | Pass | If it fails | Needs |
|---|---|---|---|---|
| S0 | Named phone baseline: `#/play` offline, cold start, one sitting (Chrome remote debugging) | usable in under 6 s on 3G after first visit [target]; 0 crashes in 10 sittings | cut the content chunk per level before M3 | phone |
| W0 | Whistle in-browser demo, owner's Chromebook + cheap Android, 20 course words (section M12) | demo runs on both; at least 16 of 20 adult reads right | no Whistle integration on that device | Chromebook, phone, 15 minutes |
| BS1-BS4 | Big-screen spikes (section M12) | as listed | big-screen jobs dropped | Chromebook |
| S1 | Event writes on the phone | median under 10 ms; 10k events under 5 MB | batch writes | S0 |
| S2 | **Replay on real logs** after the M3 playtest and after M7: frozen priors; compare "still growing" with the owner's own list (written first), heard marks and tiles | at least 2 of the model's top 3 in the owner's list or heard marks; 0 sounds called "still growing" that the child got right on 2 later days by tiles or heard | show counters only; retune | logs exported to the owner's machine, never uploaded |
| S3 | Extended checker | flags L2.01 "put" and planted leaks; 0 false flags on the 110 stories outside known leaks after fixes | fix the rule | none |
| S4 | Story yield for 6 thin sounds | at least 60% pass in 3 repair rounds | masked Qwen | API key |
| S5 | Blind listen (optional) | owner cannot tell or prefers | River only | owner 20 min |
| S6 | Picture LoRA | 80% no retry on 30 prompts; style 4/5 | SDXL | spark |
| BS5 / S7-S10 | Witness on Chromebook: load and memory; child speech accept at least 90% of correct reads, false accept at most 10%, with a person as truth; silence at most 2 of 100; misreading list cuts false accepts at least 30% | as stated | no witness | consent to record his children, kept off the repo |
| BS6 | On-device checker agreement | 100% | no generated child text | BS2 |
| S11 | Phoneme-level truth | precision 85% (expected fail) | confirms refusal | S8 data |
| S12 | Urdu label review | 95% approved | more rounds | native reviewer |

---

## 10. What we will not do, and why

| Not doing | Why |
|---|---|
| Paywall, ads, accounts, login, age question | free, no-login promise |
| Red, shake, "wrong", "weak", "fail" to a child | a false "wrong" from a guess teaches the wrong lesson |
| Speech as a gate; a machine marking speech wrong, on any tier | no child-speech evidence; owner decision |
| A picture next to a word not yet read (including Listen with me) | settled rule; the child would guess from the picture |
| Storing or sending a recording | voice stays on the device |
| A language model on the phone tier | size, RAM, WebGPU on cheap Android unproven |
| A model writing text a child reads without the decodability check | LLMs break spelling constraints (report 05) |
| New art (leaf per turn, new Sprig poses) | lead ruling; use existing art |
| Streak loss, guilt reminders, usage pushes | never loss-framed; never push teachers |
| A non-River voice for new clips without the owner's blind listen | his ear is final |
| Moving the app off `#/play`; a 404.html redirect | 404s are not indexed; installed apps and saved links use the hash |
| Analytics to count students | privacy promise |
| Re-syncing from Sound Out | forked; `sync_engine.py` retired |

---

## 11. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone and which Chromebook are the test devices? | The cheapest Android in the house (2 to 3 GB RAM) and your Chromebook; write make, model, RAM, "Plus" or not, OS and Chrome version in `docs/`. |
| 2 | Can your children play 3 days in a row after M3, and who can be the Listen-with-me listener, including one person who reads little English? | Yes: 10 to 15 minutes a day; a sibling or parent; one family member who reads little English tries it once in M7. |
| 3 | River budget for about 22k characters (51 cue lines, 220 question prompts, 18 sentences, about 55 listener and report lines; the Listen-with-me pool starts with already-voiced words)? | Yes. At the rate in Sound Out decision 65 ($0.10 to $0.30 per 1k characters, unverified) about $2 to $7. Re-voicing the 4,803 Kokoro clips is a separate later decision. |
| 4 | Do `k` and `ck` (after `c`) count as new sounds for the day limit? | No: same sound, new spelling. Then L1.06 brings one new sound. |
| 5 | May playtest logs be exported from your phone to your machine for the replay, then deleted? | Yes; never into the repo or any server. |
| 6 | Ask the Winter School owner about letter order and whether they want our checked stories? | Yes, ask; build nothing for WSP until they answer. |

---

## 12. Rough size (builder-sessions)

| Milestone | Size | Biggest unknown |
|---|---|---|
| M1a | 2 | service worker change across a deploy |
| M1b | 2 | install behaviour on ChromeOS and Android |
| M2 | 4 (close of turn 2, My turn 2) | mic on old Android |
| M3 (3a 1, 3b 4, 3c 1) | 6 | hooks in four screens; upgrade tests |
| M4 | 3 | item bank from the course markdown |
| M5 | 2 | spoken labels |
| M6 (6a 3, 6b 4) | 7 | leak fixes, 220 questions |
| M7 | 3 | first-use practice; misreading buttons |
| M8 | 3 | switch speed for 45 profiles |
| M9 | 2 | kind wording |
| M10 | 2 | yield for thin sounds |
| M11 | 3 | asset paths at depth |
| Spikes (phone) | 4 | owner time |
| **Phone tier total** | **about 43** | |
| Big-screen spikes BS1 to BS6 | 2 to 3 | the owner's Chromebook model |
| M12 | 5 to 6 | WebGPU on the Chromebook |
| **With big-screen tier** | **about 51** | |

---

## 13. Disagreements

With the lead:
1. **"Speaking from lesson 1" before M2.** Lesson 1 already asks the child to say sounds aloud (meet-a-sound and blend), with no recording and nothing closing on it. I do not claim "the child speaks from lesson 1" as a feature until M2 ships My turn; before that it is "the child is asked to say the sound".
2. **Chrome's built-in model on "ordinary Chromebooks".** Chrome's own page (updated 2026-10-21) says ChromeOS support is Chromebook Plus only, with 22 GB free and more than 4 GB VRAM or 16 GB RAM. BS1 stays in the plan as a quick check of the owner's device, but the plan treats a small open model (BS2) as the realistic path for ordinary 4 GB Chromebooks, and treats even that as unproven.
3. **Whole-text Listen with me.** The ruling asks for the misreading step after "not the same". In whole-text mode (a reading listener taps words) a per-word misreading menu would turn one minute into five. I kept the misreading step in word-by-word mode (the default) and gave whole-text taps the weak "something else" weight. If the lead wants the menu there too, it costs listener time.

With the critics:
4. **Story word count.** Build critic r2 is right (7,820, max 145, space-split); my v2 figure used a regex that split contractions. Fixed.
5. **Older child card.** Build critic r2 asks what it adds, since Track B already skips the avatar. It adds the entry point: a 9-year-old will not tap "A grown-up". It uses existing art and changes only the onboarding wording.
6. **`robots.txt`.** Build critic r2 says it has no effect on a project site [memory, and I agree]. Dropped rather than kept as a harmless file, so nobody counts it as an SEO fix.
