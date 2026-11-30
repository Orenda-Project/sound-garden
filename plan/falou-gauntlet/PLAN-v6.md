# Sound Garden: next phase plan (v6)

Date: 2026-11-30. This plan stands alone.
**v6 changes one thing from v5:** the owner decided the AI does the listening and the teaching, as in Falou where the learner speaks and the app checks. A person listening is now an optional extra and the fallback. The plan is organised around three parts: the **student profile**, the **agent** and the **report**. M1a and M1b are unchanged from v5 (a builder is starting M1a now).

Markers: **[checked]** = seen in the repo. **[unverified]** = nobody has checked it. **[memory]** = known from before, not re-checked. **[estimate]** = a planning number. **[lead's bar]** = a pass number chosen by the lead, not measured.

Owner's goal: "get more students and teach them; understand every student, where they are weak; send a custom helper to learn; do whatever, build whatever for this kid so it learns." And today: "an agent which reviews every part of the student, tracks everything about the student, creates a profile."

## How to read this plan

| Milestones | Depth |
|---|---|
| M1a, M1b, M2, M3 (all parts) | Specified as far as the repo could be checked on paper. |
| M4 to M12 | Direction depth: direction, data, exit test, risks. |

For every milestone the first builder task is to turn its section into a build spec verified by running the code; that spec gets a critic pass before code is written.

Names: **Sound Out decision (N)** = entry N in `~/Documents/free_work/sound-out/plan/decisions.tsv` ((3) night one is a lesson, placement opt-in; (14) at most 2 new sounds a day, "learned" needs a next-day retrieval; (18) River voice; (30) Kokoro for easy L2 to L7 clips). **Track A** = child look (Sprig). **Track B** = plain look. These words never appear on screen.

### Rules used the same way everywhere

| Rule | The one truth |
|---|---|
| **New sounds per day** | At most 2 new sounds a day; a single sitting that by itself brings 3 or 4 may run as the only new-sound sitting that day. Spellings of a sound already met do not count. The adult can lift the limit. Source: Sound Out decision (14), a design choice. |
| **Where "My turn" appears** | Once per sitting, right after the first `meet`, `blend` or `read` step. None in L1.01, L2.14, L3.18, L4.15, L4.16 or in check, listen, mastery and attack-check sittings [checked]. |
| **What the AI listens to** | Words and sentences only (after `blend` and `read`). Never isolated sounds or letter names (the earlier spike showed Whistle cannot judge them). After `meet`, My turn stays a self-tap. |
| **The AI never says "wrong"** | A heard misreading leads to the teacher saying the word sound by sound and "Try again". Unclear audio never counts against the child. |
| **The 20-word check** | For every learner, once, at the end of the third finished lesson (or after placement); tiles and read-and-pick, plus reading aloud to the AI where AI listening is on; shown only to the adult; repeated 28 days later. M4 first run, M9 repeat. |

---

## What changed since v5

| Change | Why |
|---|---|
| AI listening (Cactus Whistle in the browser) is the main spoken path and moves into M2 with My turn | Owner decision today |
| W0 becomes a **gate** with pass numbers and two written fallbacks | Lead ruling 4 |
| The helper is fed by what the AI heard once a second source confirms it (v6.1); listening and next practice run without a second person | Lead ruling 2 |
| "Listen with me" (a person) is an optional extra and the fallback (no mic, model fails, spike fails); the classroom keeps it as the teacher's check | Lead ruling 3 |
| New evidence kind `ai`, with weights | Lead ruling 1 |
| Accent guard for the machine: misreadings on merged sound pairs are not counted | Lead ruling 8 |
| A larger phoneme model on Chromebooks is a later, unproven spike (M12a) | Lead ruling 5 |
| The plan is organised as **profile → agent → report**, inside the existing milestones; no new milestone | Owner, today |
| Summary, order, sizes, model table, Falou table, "Where we still lose", owner questions and "Start here" updated to agree | Lead ruling 7 |
| M1a and M1b: **no change** | Lead ruling 7 |
| **v6.1 — after the listening critic** | A critic found the machine cannot yet be trusted alone on a child with a local accent. Machine hearing is now provisional evidence (3.5); the adult gets an "It was right" control; nothing relies on the machine hearing vowels, th or v/w; the W0 gate is stronger (4 to 6 children, hand-labelled natural errors, 200+ readings, rules written first); W0 size 1 to 2 |

---

## 0. One-page summary

### The three parts

| Part | What it is | Where it is built |
|---|---|---|
| **The student profile** | Everything the app can really know about one learner, kept on the device: the record for each sound, what the AI heard, mix-ups, speed, what helped, what the learner chose to read, days practised | Starts in M2 (what the AI heard), grows in M3 (the weakness record) and every milestone after |
| **The agent** | The part that reads the profile before each sitting, decides what to teach, listens and responds during the sitting, and updates the profile and tomorrow's plan after it | Starts as rules in M2 and M3c, grows in M6b (the helper); on Chromebooks and laptops a small language model may help (M12b) |
| **The report** | What the agent tells the grown-up, in plain kind words | M5 (thin view), M9 (full report) |

**What the learner will feel**
- No sign-up, no paywall, no typing for learners. Landing: Play and Install. Then "Who is reading?" (A child / Older child (9+) / A grown-up). Then the first lesson.
- From M2, if W0 passes: after a blend or a story line the learner taps the microphone and reads aloud. The app listens on the device. If it hears the word, the letters light up and a warm line plays. If it hears a likely misreading, the teacher says the word sound by sound and asks the learner to try again; after two tries it moves on and keeps a quiet note. A note from the machine alone never starts practice or reaches the grown-up: a tap, a tile or the same misreading on another day must agree (3.5). If it cannot hear clearly, it never counts against the learner: it plays the teacher's word and offers "I said it right".
- Nothing ever turns red or says "wrong".
- At most 2 new sounds a day (one exception above). The end-of-lesson screen names the next three lessons.
- From M4, "I can read some" places a learner at their level. From M6b, sounds the agent found shaky come back as "flowers to water": about 2 minutes of teaching [estimate, untested], chosen from confirmed mix-ups (taps, tiles, or what the AI heard once a second source agrees).

**What the grown-up will see**
- A grown-up learner taps "A grown-up" (exists today).
- The grown-up area (press and hold the grown-up icon: at 0.5 s "For grown-ups. Keep holding.", opens at 3 s, from M5) shows the report: for each sound, "heard by the app", "built", "tapped", and two or three plain sentences, e.g. "Amna read 14 words to the app this week. In her taps and tiles, 'a' and 'i' are still mixing in the middle of words. Tomorrow starts with those two."
- The adult can see, export and delete the whole profile.
- Anything the app heard by machine appears here only once a second source agrees, and carries a small "It was right" button on the sound's card and on its report sentence; pressing it removes that evidence and lowers trust in machine hearing for that sound for that child (3.5).
- **What the machine can honestly diagnose at Level 1 today:** whether the whole word was read, and a few consonant swaps (for example b/p). It cannot yet diagnose vowel mix-ups (a/i, for example), th or v/w, because the accent list is unconfirmed. Those mix-ups can come only from taps and tiles.
- "Listen with me" with a person is an optional extra (M7).

**Order**

| # | Milestone | Depth | Part | Exit in one line |
|---|---|---|---|---|
| — | **W0 gate** (run now, during M1a) | spike | — | From hand-labelled readings of 4 to 6 children, decides whether M2 includes AI listening on phones, on Chromebooks only, or not at all |
| M1a | CI, offline cache, size gate, facts, one source folder | specified | — | unchanged from v5 |
| M1b | What people see first | specified | — | unchanged from v5 |
| M2 | **Speak, listen and close** | specified | profile starts; agent "during" | My turn per the rule; AI listening per the W0 result; every turn closes |
| M3a to M3c | Weakness record | specified | **profile** | the per-sound record, safe database upgrade, local day, day rule, next-day warm-up |
| M4 | Placement (opt-in) + first 20-word check | direction | profile | places at the first point under 90% |
| M5 | Thin grown-up view | direction | **report** | counts by sound, evidence kinds apart, two or three sentences; machine items only once confirmed, each with "It was right" |
| M6a | Stories checked, questions | direction | profile (reading) | extended checker, 220 questions |
| M6b | Helper | direction | **agent** | teaching chosen from confirmed mix-ups |
| M7 | Listen with me (optional extra and fallback) | direction | profile | person-heard evidence, accent guard |
| M8 | One-phone classroom | direction | counts only | many learners on one phone |
| M9 | Full report + 28-day repeat | direction | report | reasons, next step, before and after |
| M10 | Stories for thin sounds | direction | — | v, y, z, zz, qu, ff first |
| M11 | Pattern pages (a bet) | direction | — | prerendered pages |
| M12a | Phoneme model on Chromebooks (later spike) | direction | — | unproven; never marks wrong |
| M12b | Local language model (big screen) | direction | agent, report | after BS1 to BS6 |

### W0 outcomes (written plainly)

| W0 result | What ships |
|---|---|
| **Passes on the phone and the Chromebook** (each device against the written rules in section 9) | The order above. AI listening is in M2 for everyone with a microphone. |
| **Fails on the phone, passes on the Chromebook** | AI listening ships in M2 **on Chromebooks and laptops only** (detected by ChromeOS or a desktop browser and at least 4 GB `navigator.deviceMemory`). On phones, My turn stays a self-tap and "Listen with me" moves back to v5's place as the phone's spoken check, before the helper. |
| **Fails on both** | The plan falls back to v5's order: My turn as a self-tap in M2, the helper fed by taps, tiles and (optional) a person, and AI listening returns only as a later spike. |

**Child gate:** from M2 on, a milestone is "done" when a real child has used it on the named test phone (or the Chromebook for the big-screen path).

---

## 1. The student profile, the agent, and their limits

### 1.1 What the profile holds

Only fields the app can really fill. No guesses about personality, no labels about the child.

| Field | Starts filling in | Evidence it comes from | What the agent does with it |
|---|---|---|---|
| Sounds met, with the day each was taught | M3b-1 (backfill), M3c | lessons passed | keeps the day rule; picks the next-day warm-up |
| Per sound: right and total first tries, by kind (`ai`, `tiles`, `tap`, `heard` by a person, `self`) | M2 (`ai`, `self`, buffered), M3b-2 (all) | answers | decides "not met / still growing / knows it"; picks helper sounds |
| Per sound: real words and made-up words apart | M3b-2 | answers | spots "may be remembering words" |
| Mix-ups: target sound and the sound heard or picked instead, with position (first, middle, last), date and whether confirmed | M2 (AI heard), M3b-2 (taps) | `ai` misreadings (provisional until confirmed, 3.5), foil picks and tile misses | picks the contrast pair in the helper and writes the adult's sentence, from confirmed mix-ups only |
| "To help with" list: sounds with a confirmed mix-up (a machine-heard misreading plus a tap or tile miss on that sound, or the same misreading on a different local day, 3.5) | M2 | `ai` plus a second source | first candidates for flowers to water |
| Speed: median answer time per sound; time from tap to speech | M3b-2 | `rt` on answers | a right but slow sound gets one more review |
| Listening: words read to the app, heard clearly, unclear | M2 | `ai` | if unclear 3 times in a row, switches the rest of the sitting to self-tap (noise); reports it |
| My turn use: takes, "Not now" | M2 | `self` | stops offering on a day after "Not now" |
| Tapping pattern flag | M3b-2 | tap positions | sets tap weight to 0 for that session |
| Days practised, sittings per day, minutes per sitting | today (`prog.days`), M3c (local day) | sittings | plain line in the report; no streak |
| Placement result | M4 | placement answers | start point |
| 20-word check results, first and after 28 days | M4, M9 | check answers | before-and-after in the report |
| Stories opened, finished, read-to-me used, questions right | M6a | story events | offers the next story; picks stories for the helper |
| What helped: helper rounds run, and the same sound's result on the next day | M6b | helper events + next-day answers | prefers the helper step that was followed by a next-day pass; steps back when nothing helped |
| Step-backs | M6b | helper | tells the adult "we went back to 'c' first" |
| Person-heard marks (optional) | M7 | `heard` | extra evidence; never required |

### 1.2 What the agent does

| When | Phones (rules over the profile) | Chromebooks and laptops (big-screen tier, M12b) |
|---|---|---|
| **Before a sitting** | picks the warm-up (most recent earlier day's new items, M3c); decides whether a new sound is allowed today (day rule); picks up to 3 helper sounds (M6b) | same rules; a small language model may choose among the pre-built helper pieces for those sounds |
| **During** | listens (AI, M2); answers each turn (warm close, sound-by-sound retry, or "I couldn't hear clearly"); after a misread, the teacher's repair (exists); after 3 unclear in a row, switches to self-tap for the sitting | same |
| **After** | updates the profile (`learner.js`, M3b-2); sets tomorrow's plan (warm-up, flowers); writes two or three plain sentences for the adult **from fixed templates, from confirmed evidence only** (M5, M9) | a small language model may write the adult's sentences from the profile (checked by the banned-word scan); **any text a child will read must pass the decodability check on the device first, or a pre-built piece is used** |

Honest split: on phones the "agent" is rules and templates, not a model that reasons. The only model on the phone is the listener (Whistle). A language model runs only on the big-screen tier, if its spikes pass.

### 1.3 Hard limits (stated once)
- The profile lives only on the device and belongs to the family.
- It is never sent anywhere by itself.
- The adult can see it, export it (one file) and delete it, in the grown-up area.
- Any classroom or organisation use sees counts only, never one child's profile (cells under 10 shown "<10").
- Kind words only: never "weak", "fail", "wrong", "poor" or "behind", to the child or the adult.
- Audio is processed on the device and never leaves it. Recordings are not kept after the turn, unless the adult opts in for a spike; then they stay on the device until the adult exports or deletes them.

---

## 2. Ground truth

### 2.1 Facts checked in the repo (unchanged from v5 unless marked)

| Fact | Evidence |
|---|---|
| `.record(` calls: 15 in 10 files: `session.js:130`; `screens/attack.js:96`; `screens/spell.js:36,79`; `screens/check.js:42`; `screens/l1mastery.js:69`; `screens/l1review.js:40,63`; `screens/warm.js:35`; `screens/levelcheck.js:39`; `screens/l1oral.js:41,53,68`; `screens/blend.js:56,61` | [checked] |
| `record()` at `session.js:103` starts with `if (!r.judged) return;` | [checked] |
| `choice()` in `screens/l1steps.js:26` emits `mark('l1-pick')`, returns no pick | [checked] |
| `gate()` returns `{judged, correct, attempts}`; timeout `{judged: attempt > 1, correct: first ?? false, timeout: true}` | [checked] |
| Sitting step loop at `session.js:122` | [checked] |
| `audio.js` plays index keys only; no blob playback | [checked] |
| UTC dates at `session.js:165`, `onboarding.js:236`, `screens/session/run.js:67` | [checked] |
| Sprig `listening` pose exists (`buddy.js:8`) | [checked] |
| App lexicon 2,106 words with `g` and `p`; 1,252 distinct option targets; 338 made-up targets | [checked] |
| Option foils carry their sounds (`p`); a target with at least 2 one-sound foils **that also have a recorded clip**: 313 (same-length `p` differing in one position) or 334 (using the `cell` label) | [checked], build critic r4 |
| `repairSay` (sounds one by one, then the word) exists in `gate.js:37-45` | [checked] |
| 101 skills; 110 usable stories (7,820 words); 7,909 distinct audio files | [checked] |
| Wrong-pick styling incl. `path.css:25` "Oops" label | [checked] |
| Service worker, CI, overlay, size, facts details | see M1a |

### 2.2 Cactus Whistle (verified by the coordinator)
16.9 MB; weights and engine incl. runtime binaries Apache-2.0; English and six European languages, no Urdu; word timestamps; keyword biasing; browser build and in-browser demo; 16 kHz mono; quiet clips return an empty transcript. **Not stated:** accuracy on children or accents, ChromeOS, WebGPU, streaming, phonemes, speed beyond an Apple M4 Pro. Earlier Sound Out spike on adult TTS clips: real words right with keyword biasing; "cake" accepted as "take" at 0.83; isolated sounds and letter names unusable. On GitHub Pages it runs single-threaded (no isolation headers).

### 2.3 Chrome's built-in model
Prompt API page (updated 2026-10-21): web at Chrome 148; ChromeOS on Chromebook Plus only; 22 GB free; more than 4 GB VRAM or 16 GB RAM; not Android. "148 = stable for all pages": [unverified].

---

## 3. AI listening (the main spoken path)

### 3.1 The keyword list for one turn

| Word kind | Keywords given to Whistle | Source |
|---|---|---|
| Option target (real or made-up) | the expected word + its one-sound misreadings (foils whose `p` differs in exactly one position), minus any misreading whose changed pair is on the accent list (3.4) | `options*.json`; the machine needs only the spelling, **not** a recorded clip |
| Story sentence (read step) | the sentence's words; scoring per word (word timestamps) | lesson `read` text |
| Word with no option entry or no one-sound foils | the expected word only | — |
| Isolated sound, letter name | not listened to | Whistle cannot judge them |

The 313 / 334 figures count targets whose misreadings also have a **recorded clip**, which a person's ear buttons need (M7). The machine does not need clips, so its misreading coverage is larger; the exact count is printed by `tools/count_misreading_pool.py --any-clip` in M2's build spec [not yet counted].

### 3.2 One turn, on screen

| What the app hears | What the learner sees and hears | Evidence |
|---|---|---|
| The expected word | letters light one by one with their sounds; "I heard you read it." (Track A: Sprig cheers); the word plays once | `ai` positive on every sound of the word |
| A listed misreading (first try) | no red, no "wrong"; the teacher says the word sound by sound (`repairSay`); "Try again." | a **provisional** note on the changed sound only (3.5); positive on the others; the mix-up saved with its position, marked provisional |
| A listed misreading again (second try) | the teacher says the word once more; "We'll practise this one again."; next | second try is recorded, weight 0 (it was helped); the note stays provisional; the sound goes on "to help with" only once confirmed (3.5) |
| Nothing usable (silence, noise, a word not on the list, empty transcript) | "I couldn't hear that clearly." The teacher's word plays; buttons "I said it right" and "Again" | **no evidence**; "I said it right" is a self-tap (`self`, never moves a sound) |
| Three unclear turns in a row | "It's noisy here. Let's just say them." My turn is a self-tap for the rest of the sitting | none |

Result time: the app shows the answer within 1.5 s of the end of speech on the phone (W0 pass number).

### 3.3 Turning it on
- Whistle's 16.9 MB file is in the repo, served from our own origin, cached in `sg-model-whistle` (deletable in the grown-up area).
- First My turn after a blend or read: pre-screen (Track A Sprig `listening` pose; Track B mic icon): "Sound Garden can listen and help you read. It needs a 17 MB download, once. Your voice stays on this phone." Buttons OK / Not now. Until the model has loaded, My turn is the self-tap version.
- **Fallbacks to self-tap My turn and the optional person (M7):** no microphone; microphone denied; no `MediaRecorder` or `getUserMedia`; the in-app WhatsApp browser; model fails to download or load; device not cleared by W0 (fallback rows in section 0).

### 3.4 Accent guard for the machine
Until a native Urdu speaker has confirmed the list, **sound pairs that local accents commonly merge are not counted as misreadings**: such misreadings are removed from the keyword list, so hearing them falls under "nothing usable" (no evidence, no "try again"). The interim list comes from `english-reading-course/course/level-0/urdu-speakers.md`: th and t, th and d, v and w, short vowel contrasts (bit/bet/bat), an added vowel before a cluster. Tap and tile evidence on those sounds counts as normal. When the native speaker confirms or edits the list, pairs not on it are counted again.

**What this leaves the machine at Level 1.** Level 1 words are mostly consonant, vowel, consonant, and the middle vowel is where most mix-ups fall. So the machine can honestly say only whether the whole word was read, and a few consonant swaps that are on the foil list and not on the accent list (for example b/p). It cannot say that a vowel, th or v/w mix-up was heard, so no sentence, template, example or exit test may rely on it; those mix-ups come from taps and tiles.

### 3.5 Machine hearing is provisional; evidence weights for `ai`

**The rule (stated once; it applies everywhere machine evidence is used: profile, "to help with", helper, report, S2).** A misreading heard by the model is *provisional*. By itself it never marks a sound "still growing", never starts a drill ("to help with", flowers to water, helper steps) and never appears in the grown-up's report. It becomes *confirmed* only with a second source: (a) a tap or tile miss on the same sound, or (b) the same misreading heard again on a different local day. Until then it stays a quiet note on the device. A heard correct word is not affected by this rule.

**"It was right" control.** In the grown-up area (M5), on the card of any sound and on any report sentence that rests on machine hearing, there is a small "It was right" button. Pressing it deletes the machine misreading notes for that item and lowers trust in machine hearing for that sound for that child: the first press halves `aiTrust` for that sound, the second sets it to 0 (machine hearing ignored for that sound, for that child only). It never touches tap or tile evidence; an item that was also confirmed by a tap or tile miss stays, now resting on that evidence alone.

- Guess (machine accepts a misread as right) starts at the false-accept rate measured in W0 (at most 0.1 by the gate); slip (machine misses a right reading) starts at the miss rate measured in W0. Both are tuned again on the S2 replay.
- A heard misreading is a provisional note against the changed sound only: weight 0 until confirmed, then full weight times `aiTrust`. A heard correct word is positive evidence for every sound. Unclear audio is no evidence. Second tries carry no weight.
- `ai` counts toward "knows it" like a tile build (rule 5.3.2) only when the turn was a made-up word or a word the learner had not seen that day.

---

## 4. Bars and where we still lose

| Bar | What its pages say | What we take |
|---|---|---|
| Falou | the learner speaks and the app checks; situations; videos; streak; paywalls; red X | the learner speaks and the app checks words; no red, no paywall |
| Amira | listens to the child read; notes read correctly, skipped, changed; no published error categories or rule | the app listens and feeds practice |
| Read Along | works offline after download; uses Google speech recognition; does not say where voice is processed; no published sound diagnosis | free, offline |
| Teach Your Monster | struggling graphemes repeated more often (round-2 critic; not re-checked) | missed sounds come back |

### Falou mechanic, our version

| Falou | Ours | Better or worse |
|---|---|---|
| Speak, the app checks, pass gate | read a word or line aloud from M2; the app checks words on the device; never a gate; unclear never counts | same idea for words if W0 passes; worse on sentences (no sentence score); better on false "wrong" |
| Red X on fail | teacher's sound-by-sound retry | better |
| Situations, videos | 110 stories, 55 adult texts; no video | worse |
| Streak | garden only grows; progress line | better for children |
| Weak-word list | the agent's "to help with" list fed by confirmed mix-ups (machine hearing plus a second source), then the helper | aim: better; untested |
| Cloud recognition | on-device, single-threaded, no audio leaves | better on privacy; slower |

### Where we still lose, and why we accept it

| We lose on | To whom | Why we accept it now |
|---|---|---|
| Machine accuracy on children's and accented speech is unknown; W0 tests 4 to 6 children, not a community | Amira (claims custom models) | W0 is a gate with hand-labelled natural errors and rules written first; its 90% and 10% bars are the lead's choice, not measured norms; S2 re-checks on real logs |
| False accepts: the app may praise a misread word (earlier spike: "cake" heard as "take") | — | misreadings are in the keyword list to reduce this; W0 caps false accepts at 10% of hand-labelled misreadings (lead's bar); praise is kind, not a score |
| Sound-level checking (which sound inside a word was said wrongly) | Amira | we only know which listed one-sound misreading was heard; isolated sounds are not checked; a phoneme model is a later, unproven Chromebook spike |
| What the machine can diagnose at Level 1 is small: whether the whole word was read, and a few consonant swaps (for example b/p). It cannot diagnose vowel, th or v/w mix-ups while the accent list is unconfirmed | — | protects against marking an accent as a mistake; taps and tiles still show these mix-ups, and the report says so |
| The machine may mishear a right consonant as a swap (a false mix-up) | — | a machine misreading is provisional, needs a second source before it counts, and the adult has "It was right" (3.5) |
| Retention and variety (tap, build, read aloud; no video, no game) | Falou | two cheap proposals: a Sound it out bonus round, and a story-time shelf of existing stories and passages |
| Adult content (same Level 1 words; 55 adult texts) | Falou | no budget for new adult content |
| Interface language (English labels and prompts; browser prompts in English) | — | icons and spoken labels; Urdu after native review |
| River's voice vs children's accents [memory] | — | accent guard |
| One-phone class of 45 | — | M8: 5 children a day in rotation for the person check; AI listening cannot separate voices in a noisy room |
| Speed for a fast learner (day limit) | — | design choice; the adult can lift it |
| Real text after Level 4 | book products | a handoff, not a path |
| 16.9 MB model download on weak data | — | asked once, cached, optional |
| Any evidence that a child reads better | anyone with a study | the 20-word check shows change, not cause |

---

## 5. Screens, turn close and evidence (as v5, with AI listening)

### 5.1 Turn close (M2)

| Turn type | Right | First miss | Second miss |
|---|---|---|---|
| Read-and-pick (`gate.js`) | card teal; letters light with sounds; word plays; praise | grey, no shake, no "Oops"; "Let's look again, sound by sound"; sounds light and play | right card glows; sounds play; "We'll meet this one again" |
| Picture or sound pick (`choice()`) | teal; clip plays; praise | grey; target clip again; `teacher.wrong` models | right card glows and plays |
| Letter pick (`spell.js`, `warm.js`) | teal; sound plays; praise | grey; teacher models | right letter glows and plays |
| Build with tiles (`spell.js`) | slots teal; letters light; word plays; praise | wrong slot grey; tile back; right sound plays | right letters fill in; word plays |
| Blend "I'll listen" (person, `blend.js`) | as read-and-pick | "Not yet": teacher models | next |
| **My turn with AI listening** | section 3.2 | section 3.2 | section 3.2 |
| My turn self-tap (after `meet`; or fallback) | after both clips: star, "You listened to yourself. Well done."; "I said it right" lights the letters | "Again": teacher plays, record again | after 2 takes: `teacher.ack`, next |

### 5.2 Evidence kinds

| Kind | From | Weight |
|---|---|---|
| `ai` | AI listening (M2) | section 3.5 |
| `tiles` | spell builds, helper, placement | guess 1/C(n−k+r, r) (≥ 0.5 → none); slip 0.1 [assumed] |
| `tap` | read-and-pick, `choice()`, letter pick | guess 1/(1+m) per position; letter pick 1/cards; slip 0.1 [assumed] |
| `heard` | a person (M7, optional; blend "I'll listen") | guess 0.1, slip 0.15 [assumed]; quarter weight for "something else" and accent pairs |
| `self` | "I said it right" | never moves a sound |

Only first tries carry evidence. All guess formulas assume random guessing; S2 tunes them. Position guard: 14 of the last 20 taps in one place and accuracy under 60% → tap weight 0 for the session (misses position bias at 60% or more).

### 5.3 Rules
1. "Still growing": at least 5 first tries with evidence on that sound, on at least 2 local days, and (BKT below 0.6, or a full-weight `heard` misread of that sound on 2 different days, or a confirmed `ai` misread of that sound, 3.5).
2. "Knows it": a next-day pass and at least one right first try that is a made-up word, a tile build with guess below 0.5, an `ai` read of a made-up or not-yet-seen-today word, or a full-weight person-heard read.
3. Real and made-up counted apart. `x` and `qu` one skill each.

---

## 6. Specified milestones

Each starts with its verified build spec and a critic pass.

### M1a. CI, offline cache, size gate, facts, one source folder — **unchanged from v5**

| Item | Specification |
|---|---|
| CI install | `ci.yml` after `actions/setup-python` (line 11): `pip install playwright==1.62.0 pytest==8.3.4` [pytest version: pick the current one when building], then `python -m playwright install --with-deps chromium`. Node: `node-version: 22` |
| New CI steps (after the existing nine) | `python3 tools/facts.py --check`; `test ! -d engine-overlay`; `python3 tools/check_db_version.py` (from M3b-1 on); `npm run build`; `node tools/size_budget.mjs` (extended); `python3 tools/check_sw_stamp.py`; `python3 tools/check_offline.py`; `pytest tests/`; existing checkers and `npx vitest run` |
| Deploy after CI | `test` job ends with `actions/upload-pages-artifact@v3` (path `dist`). New `deploy` job: `needs: test`; `if: github.event_name == 'push' && github.ref == 'refs/heads/master'`; `permissions: {pages: write, id-token: write}`; `environment: {name: github-pages, url: ${{ steps.d.outputs.page_url }}}`; `concurrency: {group: pages, cancel-in-progress: false}`; step `actions/deploy-pages@v4` id `d`. Delete `pages.yml` |
| Branches | `git worktree remove ../sound-garden-port`; for `.claude/worktrees/agent-aa15eb91bec9aac5c` check `git -C <path> status` first, `--force` only if clean or its changes are listed in the commit message. Tag `archive/wip-m2` and `archive/port-sound-out`; push both tags; delete both branches locally and on origin. Leave `brag-video`, `scrub-names` |
| Build id | `public/sw.js` line 5 becomes `const BUILD = '__SG_BUILD__';`, all cache names built from it. A Vite plugin (`closeBundle`) replaces the placeholder in `dist/sw.js` with `process.env.SG_BUILD_ID` if set, else 10 hex of SHA-1 over `dist/asset-manifest.json` + `dist/index.html` + `dist/manifest.webmanifest` + the pre-stamp `sw.js`. `tools/check_sw_stamp.py` fails if `__SG_BUILD__` remains |
| Caches | Media cache = `sg-v1` kept by name (adopted, nothing copied). Code cache = `sg-code-<BUILD>`. Install precaches app files into `sg-code-<BUILD>`, counts failed adds at `/__sg/precache-failures`. Activate deletes only `sg-code-*` not current; then, in batches of 50, deletes from `sg-v1` any `/assets/`, `index.html`, `asset-manifest.json`, `manifest.webmanifest` or `.json` entry. Never touches names without `sg-`. Never deletes `sg-model-*` |
| Fetch rules | Media `/\/(audio|img|practice)\/|\.(ogg|webp|pdf)$/` → `sg-v1`, cache-first. Hashed `/assets/` and fonts → `sg-code-<BUILD>` cache-first. `index.html`, JSON, manifest → network-first, `fetch(r, {cache: 'no-cache'})` raced against 3.5 s, then cache. `prefetch` writes to `sg-v1` |
| Update path | Remove `skipWaiting()` and `clients.claim()`. Page code updates on the next load; worker changes wait. When Home opens with no lesson running and `registration.waiting` exists, the page posts `{type: 'activate'}`, the worker calls `skipWaiting()`, the page reloads on `controllerchange`. A first-time visitor's first page is not controlled; word clips from that session are cached from the second load |
| Size gate | Keep `manifest: 'asset-manifest.json'`. Extend `tools/size_budget.mjs` to read `dist/asset-manifest.json`; `#/play` set = static imports from `index.html` + dynamic imports at `src/play.js` lines 33, 35, 65, 75 and their static imports + their CSS + referenced fonts; gzip 9 per file. `tools/size_baseline.json` first value = first measurement, commit "size baseline: first measurement"; fail above baseline + 10%; raised only by a "size baseline:" commit with a reason. Nested dynamic chunks printed, not gated |
| `facts.py` | sounds = length of `src/ui/sounds.json` (43); lessons = files in `engine/content/lessons/` (108); levels = distinct `level` (7); clips = distinct `id` in `audio_index.json` (7,909); audio MB = `public/audio/*.ogg` bytes / 1,048,576 rounded. Patterns: `README.md`: `(\d+) letter sounds`, `Levels 1-(\d+) \((\d+) lessons\)`, `([\d,]+) voiced clips \(about (\d+) MB`, `the ([\d,]+) voice clips \((\d+) MB\)`; `index.html`: `(\d+) sounds, (\d+) levels, (\d+) lessons`; `src/ui/landing.js`: `levels, (\d+) lessons`, `The (\d+) sounds`, `English has (\d+) sounds`. Each must match; each group must equal its fact; a missing pattern fails naming file and pattern. First run corrects README 7,925 → 7,909 |
| Overlay | Delete `engine-overlay/` and `tools/sync_engine.py`; edit `vite.config.js:10`, `tools/check_audio_complete.py:78`, `README.md:57` and `:78`, `tools/engine-compat/patch_hatch.py:2`, `engine/app/src/onboarding.js:43`. Keep `tools/sync_sounds_v5.py` (run by hand) |
| `check_offline.py` | line 16 counts audio in `sg-v1`, code in `sg-code-*` |
| Stale notes | `audio_needed_l5_7.json` → `{"note": "rendered; see audio_index.json"}`; comment `screens/session/kit.js:6`; remove "put the site live" from `TODO.md`; first line of `plan/PROGRESS.md`: "Stale since 2026-10-09; see plan/falou-gauntlet/PLAN-v6.md" |
| Working tree | leave untracked `.ogg`; do not commit modified `tools/engine-compat/app/shots/*.png`; stage by path |

**Exit tests (M1a):** (1) latest master CI run green, its log shows `check_ph_keys.py`, `check_practice_links.py` and `vitest` passed; (2) script parses `ci.yml`: `deploy.needs` has `test`, `deploy.if` requires push to master, no `pages.yml`; first green run deploys; (3) `facts.py --check` exits 0; "109 lessons" planted → exit 1 naming the line; `index.html` sentence removed → exit 1 naming the pattern; (4) `tests/test_sw_two_builds.py`: build A, visit, active A; switch to B; wait for `registration.waiting`; close every page; new page; poll until active is B and `caches.keys()` has `sg-code-b` not `sg-code-a`; offline; play `w:cat`, `w:sat`, `ph:s:pure`, `ui:good`, `read:L1.08:A:0`; (5) `tests/test_sw_timeout.py`: server never answers `index.html`/JSON; after one online visit `#/play` renders within 5 s; also `set_offline(True)`; (6) `tests/test_size_gate.py`: 120 KB random bytes appended to the content chunk in a scratch `dist/` → exit 1; untouched → exit 0 and two numbers; (7) `tests/test_sw_caches.py`: seed `sg-v1` with 3 audio and 1 `/assets/` entry plus `other-site-cache`; install new worker; close every page; open a page: `other-site-cache` exists, 3 audio entries in `sg-v1`, `/assets/` entry gone, `sg-code-<id>` exists; (8) `check_offline.py`, `check_sw_stamp.py`, `test ! -d engine-overlay` pass in CI.

### M1b. What people see first — **unchanged from v5**

Owed first: River voice budget; without it the new lines ship text-only with an allow-list in `tools/check_audio_complete.py`.

| Item | Specification |
|---|---|
| Wrong pick | add `--miss: #6B7280; --miss-tint: #EEF0F2; --miss-text: #374151` (contrast at least 4.5:1 [check]) to `engine/app/src/garden.css`; point `.opt.wrong` (`style.css:106`, `motion.css:59`, `path.css:26-27,36`), `.tilebtn.wrong` (`style.css:116`), `.slot.wrong` (`style.css:119`), `.fb.oops` (`motion.css:62`) at `--miss*`; remove the shake at `motion.css:58`; remove the "Oops" label at `path.css:25`; keep `--oops` and `style.css:312`; keep `teacher.wrong` |
| L5 to L7 label | "Practice. Read and check yourself." on the lesson list and session start; no clip |
| Share tags | `public/og.png` 1200x630 (`tools/make_og.py`); absolute `og:url`, `og:image`, canonical `https://orenda-project.github.io/sound-garden/`; `twitter:card`; `sitemap.xml`; no `robots.txt` |
| QR card + start sheet | `tools/make_print.py` → `public/print/qr-card.pdf` (A5) and `public/print/start.pdf` (A4, 4 picture steps); black-and-white safe |
| In-app bar | `src/inapp.js`: UA contains `; wv)`, `FBAN`, `FBAV`, `Instagram`, `Line/`, `MicroMessenger` → thin bar, "Open in Chrome for sound and saving", copy-link; × hides it (`sg-inapp-hidden`) |
| Older child card | "Older child (9+)", existing adult face [build spec may pick a better existing face]; Track B profile "Reader N"; no avatar; calm screen "Let's start reading." + the three lines |
| Grown-up card | unchanged; spoken label "A grown-up who wants to read" |
| Install | manifest `id: "./"`, `orientation: "any"`, separate `any`/`maskable` icons, two 1080x1920 screenshots (`tools/make_app_shots.py`); `src/install.js`: download icon + "Install" + spoken label after `beforeinstallprompt`; iPhone picture sheet; `tools/check_manifest.py` |
| `check_words.py` | scans line files and 12 screens listed in `tools/check_words_paths.json`; allow-list: the guide's quoted advice |

**New spoken lines (M1b):** "Older child", "A grown-up who wants to read", "Install", "Let's start reading." (4).
**Exit:** (1) wrong pick: no shake, no "Oops", `--miss-tint`, `style.css:312` unchanged; (2) L5.01 label; (3) after first deploy, live HTML has absolute og tags and a 1200x630 image under 300 KB; (4) three UAs; (5) older-child profile, no avatar, no mascot; (6) `check_manifest.py`; (7) PDFs one page, QR decodes; (8) `check_words.py`. Person checks in `docs/devices.md`.

### M2. Speak, listen and close

**Before M2 starts: W0 result recorded in `docs/spikes/W0.md`** (section 0 decides which version of M2 is built).

| Item | Specification |
|---|---|
| Turn close | every row of 5.1 |
| Progress line | as v5: next three lessons by lesson id in this track; label "Lesson N (letters)" or the lesson title when no new letters; continues into "Practice 5.01 …"; ends "You have finished every lesson." |
| My turn hook | in the step loop at `session.js:122`: after the first `meet`, `blend` or `read` step of a sitting, unless "Not now" was chosen today, run `myturn(ctx, item)` (meet: the letter, self-tap only; blend: its first word; read: its first sentence) |
| `audio.js` | add `playBlob(url)` using the same `current` slot, `halt()` and blocked-autoplay handler |
| `myturn.js` (self-tap version) | as v5: permission check (`navigator.permissions`), stream on screen open, record on tap (4 s ceiling, first 150 ms skipped), tracks stopped, teacher clip then `playBlob`, "I said it right" / "Again"; all errors → "Say it out loud" with no error shown; cleanup on leave, `visibilitychange`, zero-byte `onstop`; never store the blob |
| **`listen.js` (AI listening)** | loads Whistle (WASM, single-threaded) from `sg-model-whistle` after the pre-screen OK (3.3); resamples the take to 16 kHz mono; builds the keyword list (3.1, accent guard 3.4); returns `{heard: "expected" | "misreading" | "unclear", word, changedPos, ms}`; `myturn.js` shows 3.2. The take is dropped after the turn unless the adult opted in to "keep recordings for testing" (grown-up area), in which case it is stored in IndexedDB store `recordings` on the device only |
| `tools/count_misreading_pool.py` | prints three counts: targets with any one-sound misreading (machine), and the two clip-based counts (313 / 334) |
| Profile writes | `ai` and `self` events held in memory and written once M3b-2 exists (until then, machine misreadings are kept as provisional notes in `progress.aiNotes` with their local day; a note joins `progress.toHelp` only when the same misreading is heard on a different local day or a tap or tile miss exists on that sound, 3.5) |
| Driver | extend an engine-compat `drive_*.py`; a fake listener returns `expected`, `misreading`, `unclear` on cue |

**New spoken lines (M2):** pre-screen (2 versions, with the download line), "You listened to yourself. Well done.", "Say it out loud", "I said it right", "Again", "Not now", "Next:", "I heard you read it.", "Try again.", "We'll practise this one again.", "I couldn't hear that clearly.", "It's noisy here. Let's just say them." (14).

**Exit (pass/fail):** fake media in three states (granted, denied, no device): every screen reaches its next button; no audio in IndexedDB (except the opt-in store when on), Cache Storage or the network log; with the fake listener: `expected` → letters lit and positive event; `misreading` → `repairSay` runs, provisional note on the changed sound only; a misreading heard once (or twice in one turn) → note only: not on `toHelp`, in no adult-facing count; the same misreading on a later local day (fake clock) → confirmed, sound on `toHelp`; a misreading plus a tap or tile miss on that sound → confirmed; `unclear` → no evidence event, self-tap offered; accent-list misreading → treated as `unclear`; DOM checks for every 5.1 row; My turn appears in L1.02 sitting A and L2.05, not in L1.01, L2.14 or check sittings; AI listening never runs after `meet`; progress line as v5. **Person checks:** on the named phone (and the Chromebook) a child reads 10 words with listening on; the result shows within 1.5 s; no crash.

### M3a to M3c. Weakness record (the profile, part 1) — as v5, with `ai`

- **M3a** skills from the app lexicon (`tools/build_skills.py`, 101 skills, `x:k+s`, `qu:k+w`, word skills as a lazy chunk; golden list of 30 words signed by the owner).
- **M3b-1** database upgrade and rebuildable backfill: real live v1 fixture; `VERSION = 2`; stores `events`, `skills`, and **`recordings`** (opt-in only, empty by default); `onblocked`, `onversionchange` with `window.__engine.inSitting`; skills record:
```
{ id: "<pid>|<skill>", pid, skill, skillSchema: 1,
  ai: {n, k}, tap: {n, k}, tiles: {n, k}, heard: {n, k}, heardWeak: {n, k}, self: {n},
  real: {n, k}, madeUp: {n, k}, mixups: [{with, pos, day, src, confirmed}], aiTrust: 1, toHelp: bool, rtMedian,
  days: [...], pL, prior, taughtDay, retrievedDay, migrated }
```
  `tools/check_db_version.py` compares with `origin/master`; hot-fix deploy story as v5; export and delete of the whole profile in the grown-up area (one JSON file).
- **M3b-2** hooks for gate, spell, warm; `session.js:103-104` records before the `judged` return; `learner.js` (BKT + counters, all five kinds, 5.2 and 3.5); flushes buffered `ai` and `self` events from M2.
- **M3b-3** hooks for `choice()` screens, l1oral, l1review, l1mastery, levelcheck, attack, check, blend; `tests/graded_marks.json` signed by the owner.
- **M3c** `localDay()` at the three UTC sites; day rule in `path.js states()`; next-day warm-up from the most recent earlier day with new items; tests with `timezoneId: 'Asia/Karachi'`.

Exit tests: as v5, plus: every `ai` event from M2 is flushed into `events` and counted in the right skill; a misreading event changes only the changed sound's record; a provisional note changes no skill state, no `toHelp` and no report line; an "It was right" press removes the note and lowers `aiTrust` on that sound only.

---

## 7. Direction-depth milestones

Each gets its own build spec and critic pass when it starts.

- **M4 Placement and the first 20-word check:** as v5; where AI listening is on, the decoding ladder also asks the learner to read 5 words per tier aloud (unclear = skipped, never failed).
- **M5 Thin grown-up view (the report, part 1):** letter cards with counts by kind (app heard, built, tapped; person-heard if used); the "to help with" sounds; two or three sentences from fixed templates (e.g. "{name} read {n} words to the app this week." / "'{a}' and '{i}' are still mixing in the {middle} of words." only when taps or tiles show it / "'{b}' and '{p}' sounded mixed up when {name} read aloud." only for a confirmed machine-heard consonant pair that is not on the accent list / "Tomorrow starts with those."); an "It was right" button on the card and sentence of anything that rests on machine hearing (3.5); export and delete buttons; banned-word scan; golden files for 10 fixtures, including one where pressing "It was right" removes the sentence and one with a machine-only note that shows nothing.
- **M6a Stories checked, questions:** as v5 (extended `check_decodable.py`, 220 questions, read-to-me, off-ramp). Story events (opened, finished, read-to-me, questions) go into the profile.
- **M6b Helper (the agent, grown):** chooses sounds from the profile (confirmed mix-ups first: taps, tiles, or machine hearing confirmed per 3.5; never a machine-only note). Steps: (a) sound + one cue; (b) the confirmed contrast pair (from `mixups`); (c) build 2 words; (d) read them **aloud to the app** (AI listening; self-tap where off; what it hears is again provisional) plus one unseen word; (e) optional story (thin sounds: 3 checked sentences until M10); (f) step back on a later day if (b) or (d) is missed on 2 days. "What helped" recorded: the next-day result after each step mix. About 2 minutes [estimate, untested]. Exit: as v5, plus a fixture whose tap and tile mix-ups are a/i gets the a/i pair 10 of 10; a fixture with one machine-only b/p note gets no drill; the same note on a second local day gets the b/p pair.
- **M7 Listen with me (optional extra and fallback):** as v5 (person, misreading ear buttons, accent guard, practice), offered in the grown-up area; it becomes the phone's main spoken check only under W0's "fails on the phone" row. Size reduced from 4 to 3.
- **M8 One-phone classroom:** as v5: whole-class screen (one item at a time, very large, the phone's speaker plays the teacher, the class repeats, "Next"); per-child check = Listen with me by the teacher, 5 children a day in rotation (45 × 3 = 135 judgments, about 15 minutes, is too many) [estimate]; AI listening is not used for the class check (a noisy room, many voices); counts only for any organisation; `check_finch.py` amendment for the teacher's optional nicknames.
- **M9 Full report and 28-day repeat:** reasons from confirmed mix-ups and positions; "what helped"; next step (Advance / Practise / Re-teach); the 20-word before-and-after with "This shows change, not what caused it."
- **M10 Stories for thin sounds:** as v5.
- **M11 Pattern pages (a bet):** as v5 (worker change for an offline page under `/sounds/`).
- **M12a Phoneme model on Chromebooks (later spike, unproven):** a larger phoneme-level model (for example a wav2vec2 phoneme model [memory, size and browser fit unverified]) tries direct sound-level checking on the Chromebook only. Never marks wrong; feeds `ai` evidence only if S11 passes. Expected to fail on precision (report 05).
- **M12b Local language model (big screen):** as v5; its jobs are the agent's "choose among helper pieces" and "write the adult's sentences"; child-facing text only after the on-device decodability check; model host per question 6.

---

## 8. Model table

| Job | Tier | Primary | Fallback | Runs where | Learner download | Licence | Gate first |
|---|---|---|---|---|---|---|---|
| **Listening (main spoken path)** | phone and big screen (per W0) | Cactus Whistle, keyword list = expected word + one-sound misreadings | self-tap My turn + optional person (M7); Vosk small closed grammar as an alternative model if W0 fails on Whistle only | browser WASM, single-thread, on device | 16.9 MB once [verified] | Apache-2.0 weights and engine [verified]; Vosk Apache-2.0 [memory] | **W0** |
| Learner model (profile) | phone | BKT per sound + counters, five evidence kinds | counters | browser | under 5 KB [target] | own | S2 |
| Agent (phone) | phone | rules and templates over the profile | — | browser | 0 | own | M6b exit |
| Agent helper (big screen) | big screen | Chrome built-in (Chromebook Plus, desktop) | small open model via WebGPU, WASM fallback [memory, sizes unverified] | Chromebook/laptop, opt-in | built-in managed by Chrome; open under 400 MB [target] from a named host | Google terms [unverified]; model cards (BS4) | BS1 to BS6 |
| Phoneme-level checking | big screen, later | phoneme model [memory] | none | Chromebook | unknown | check card | S11 (expected fail) |
| Skills of a word | phone | app lexicon `g`/`p` | none | build + lazy chunk | 20 to 40 KB [estimate] | own | M3a |
| Decodability check | build; big-screen device | extended `check_decodable.py`; JS port | human read | build; device | 0 / small | own | S3, BS6 |
| Story writing (thin sounds) | build | Claude Haiku 4.5, then Sonnet | Qwen3 with logit masking | build | 0 | commercial API; Apache-2.0 [memory] | S4 |
| Teacher voice | build | ElevenLabs River | proposal: Kokoro or Qwen3-TTS after owner's blind listen | build | 2 to 15 KB per clip | ElevenLabs terms **unchecked** | S5 (optional) |
| Isolated sounds | phone | 43 human-picked clips | none | static | existing | as made | none |
| Pictures | build | FLUX.2 klein 4B + LoRA | SDXL + LoRA | spark / GTX 1070 | WebP 10 to 15 KB | Apache-2.0 [search]; OpenRAIL [search] | S6 |
| Urdu labels | build | Claude draft + native review | NLLB-200 draft | build | small | NLLB-200 [memory: CC-BY-NC, check] | S12 |
| Web Speech API, cloud recognition | none | — | — | — | — | — | refused (audio would leave the device) |

---

## 9. Spikes in run order

| # | Spike | Pass | If it fails | Needs |
|---|---|---|---|---|
| **W0a (quick first look)** | The earlier version: on both devices, 2 children, 20 course words each, plus 20 deliberate misreadings each (said on purpose with an adult's help) | at least 18 of 20 correct readings accepted; at most 2 of 20 misreadings accepted | stop early; do not run W0 | both devices, two children, 45 minutes. **A quick look only: it can stop us early, it never passes the gate (acted misreadings are clearer than real ones)** |
| **W0 (gate)** | On the owner's Chromebook **and** a cheap Android phone, on **our own page** (the 30-line single-thread page on our Pages site; Whistle's own demo is only a warm-up). **4 to 6 children** aged 5 to 7 each read a fixed list of at least 40 words on each device (L1, L2 and some made-up words, using the keyword lists of 3.1): **at least 200 readings in total on each device**. Their **natural reading errors** are kept, not only acted ones. The clips stay on the device, and one person who cannot see the machine's output hand-labels every clip: right, which sound is wrong, or unclear; the machine's answers are then compared with the labels offline. **The pass rules are written in `docs/spikes/W0.md` before the first child reads.** Recordings kept for this test only, with consent | on each device, over the hand-labelled readings: at least **90%** of correct readings accepted and at most **10%** of misreadings accepted as correct (**both are the lead's chosen bars, not measured**); results also printed per child and per sound pair; result within **1.5 s** of the end of speech on the phone; **no crash**; record `crossOriginIsolated`, load time and the unclear count (the written rules set its limit) | section 0 fallback rows | both devices, 4 to 6 children, about 2 hours plus labelling, consent |
| BS3 (start early, 7 days) | storage persistence and quota on the Chromebook | as v5 | M12b dropped | Chromebook |
| S0 | named phone baseline | as v5 | split the content chunk | phone |
| S9 | silence and room noise: 100 clips | at most 2 accepted as any listed word | raise the confidence threshold; re-run W0 | none |
| S10 | value of the misreading list | false accepts fall at least 30% vs the expected word alone | expected word only | W0 data |
| BS1, BS2, BS4 | Chrome built-in; small open model; licences | as v5 | M12b reduced or dropped | Chromebook |
| S1 | event writes on the phone | as v5 | batch writes | S0 |
| S2 | replay on real logs (now including `ai` events) after the M3c playtest | as v5; plus: `ai`-heard mix-ups agree with tile results on at least 7 of 10 of the consonant pairs the machine may hear [estimate bar] (vowels, th and v/w cannot be tested this way) | counters only; retune | logs on the owner's machine |
| S2b | person vs reading teacher (only if M7 is used as a fallback) | as v5 | heard weight cut | consent, a teacher |
| S3, S4, S5, S6, BS6, S12 | as v5 | as v5 | as v5 | as v5 |
| S11 | phoneme model on the Chromebook (M12a) | precision at least 85% on a confusion (expected fail) | stays off | W0 data |

---

## 10. Needs approval, and what we will not do

**Needs approval** (unchanged): any Rumi link or class code; Winter School materials or our stories for WSP; M8 or QR cards in a Taleemabad class (programme owner + safeguarding); any message to a teacher (fresh go, pull only); class counts to any organisation (cells under 10 "<10"); the Winter School letter order is a question for its owner.

**Will not do:** paywall, ads, accounts, login; red, shake, "Oops", "wrong"; speech as a gate; a machine saying a child is wrong; a report sentence or a drill that rests on machine hearing alone; isolated sounds judged by the machine; audio sent off the device or stored without opt-in; cloud recognition or the Web Speech API; a language model on phones; child-facing model text without the decodability check; new art; streak loss and usage pushes; a non-River voice without the owner's blind listen; moving the app off `#/play`; analytics; `coi-serviceworker`; re-syncing from Sound Out.

---

## 11. Owed by the owner

| Owed | Needed before |
|---|---|
| Test phone and Chromebook named (`docs/test-phone.md`, `docs/test-chromebook.md`) | **W0** |
| **4 to 6 children (with consent) for about 2 hours of W0 on both devices (the quick look uses two of them for 45 minutes), and one person to hand-label the clips** | **W0, which decides M2** |
| River voice budget (4 lines M1b, 14 lines M2, then about 26k characters through M7) and the ElevenLabs terms | M1b |
| Sign off the 30-word golden list and the graded-marks list | M3a, M3b-3 |
| Playtest: 3 days in a row after M3c; one session each for M2, M4, M6b, M8 | each "done" |
| A native Urdu speaker to confirm the accent pair list (until then the machine ignores those pairs) | M6b done |
| Pick the "v" sound; listen to the 65-clip sample | M6b |
| One listener who reads little English (only if M7 becomes the phone fallback) | M7 done |
| Orenda-Project admin verifies Search Console | not blocking |
| Hand out 20 QR cards | after M1b |
| Answer question 6 (model host) | M12b |

---

## 12. Open questions for the owner (with my recommended answer)

| # | Question | Recommended answer |
|---|---|---|
| 1 | Which phone and which Chromebook are the test devices? | The cheapest Android in the house and your Chromebook; fill the two `docs/` files. |
| 2 | Which 4 to 6 children read for W0, who hand-labels the clips, and can your children play 3 days in a row after M3c? | Your own two children for the quick look, then enough more, with their parents' agreement, to reach 4 to 6; recorded with agreement, kept on the device, deleted after; a person who is not the builder labels (a native Urdu speaker if you can find one). |
| 3 | River budget now: 18 lines for M1b and M2, then about 26k characters? | Yes; at Sound Out decision (65)'s rate ($0.10 to $0.30 per 1k characters, unverified) about $3 to $8 in total. |
| 4 | If W0 fails on the phone but passes on the Chromebook, ship listening on Chromebooks only? | Yes; phones keep My turn and the optional person until a better phone result. |
| 5 | Until a native speaker confirms the accent list, should the app ignore misreadings on vowels, th and v/w (so it never marks an accent), even though that hides real vowel mix-ups from the machine? | Yes; taps and tiles still catch them; find the native speaker soon. |
| 6 | Where may the big-screen language model come from? | One named Orenda-Project repository on Hugging Face, fetched only after the adult taps "Download the helper", named on the privacy page; Whistle stays in our repo. |

---

## 13. Rough size (builder-sessions)

| Milestone | Size | Change from v5 |
|---|---|---|
| W0 gate | 2 | was 1 in v6, part of big-screen spikes in v5: 4 to 6 children, hand-labelling and the offline replay add a session |
| M1a | 3 | — |
| M1b | 3 | — |
| M2 | 7 | +2 (AI listening moved here from M12a) |
| M3a, M3b-1, M3b-2, M3b-3, M3c | 1 + 3 + 2 + 2 + 1 | — (profile export and delete fit in M3b-1) |
| M4 | 4 | — |
| M5 | 2 to 3 | — (templates for the sentences) |
| M6a | 4 | — |
| M6b | 5 | — |
| M7 | 3 | −1 (optional) |
| M8 | 3 | — |
| M9 | 2 | — |
| M10 | 3 | — |
| M11 | 3 | — |
| Phone spikes | 4 | — |
| **Phone tier** | **about 58** | +3 |
| Big-screen spikes | 2 | −1 (W0 moved out) |
| M12a (phoneme spike) | 2 | −1 |
| M12b | 5 to 7 | — |
| **With big-screen tier** | **about 67** | +1 |

v6.1: W0 grows from 1 to 2 sessions (more children, hand-labelling). The "It was right" button and the confirmation rule fit inside M3b and M5 and add no size. The profile, agent and report framing adds no size: they are the weakness record, the helper and the report already planned. The phone tier grows by about 2 sessions because AI listening moved from the big-screen tier into M2.

---

## 14. Start here (for whoever picks this up next)

**First five things to do, in order**
1. **Run the W0 quick look** (two children, 45 minutes), then **the W0 gate**: 4 to 6 children on the owner's Chromebook and a cheap Android, on our own 30-line single-thread page, every clip hand-labelled, pass rules written in `docs/spikes/W0.md` before the first child reads; write the numbers there. It decides which version of M2 is built.
2. **Start BS3** on the Chromebook the same day (7 days).
3. **Finish M1a** (a builder is on it from the v5 text, which is unchanged here).
4. **Build M1b**, starting with the wrong-pick change and the "Oops" label at `path.css:25`.
5. **Write M2's build spec** from the W0 result: the self-tap My turn, `playBlob()`, and (if W0 passed) `listen.js` with the keyword lists, the accent guard and the provisional-note rule (3.5); get a critic pass.

**Three owner answers that unblock the most**
1. **4 to 6 children, a person to label the clips, and the two devices for W0 (Q1, Q2):** without them AI listening cannot be decided.
2. **The River voice budget and the ElevenLabs terms (Q3):** M1b and M2 need 18 new spoken lines.
3. **The accent-list rule (Q5) and a native speaker:** it decides what the machine may count as a mix-up.
