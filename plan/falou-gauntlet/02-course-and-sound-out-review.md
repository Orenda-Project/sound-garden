# Review of the reading course and Sound Out (what "everything" really is)

Date: 2026-11-30. Read-only review. Nothing in the two source repos was changed.

Repos read:
- A) `~/Documents/free_work/english-reading-course` (the course, 8 levels)
- B) `~/Documents/free_work/sound-out` (the app built from the course)
- C) `~/Documents/free_work/sound-garden` (only enough to compare)

What I read in full: DESIGN.md, process/RESUME.md, process/PROGRESS.md, the Sound Out README, plan/RESUME.md, plan/decisions.tsv, plan-v6 sections 2 and 3, qa/pedagogy-round1.md, research-03 and research-04 (Sound Out), and the lesson JSON and session JSON files. I read the key sections (design rules, "keep/drop", placement) of course research 01, 03, 04, 05, 07. For course research 02 and 06 I read headings and the way DESIGN.md quotes them, not every line. Numbers below were counted by script from the JSON files unless I say "from the docs".

Two things to know first:

1. **Sound Garden is not a separate product built from scratch. It already contains a copy of the Sound Out engine and content.** `sound-garden/engine/VERSION` says source commit `3283e35` (Sound Out, about 2026-10-10). It has all 108 lessons, the 43 teacher-style sounds (synced 2026-10-16), about 7,990 audio files, 513 word and scene pictures, the tap gate, Leitner review, "failed check is not a pass", helper mode, Sound it out, practice sheets (117 PDFs), the guide, and a garden skin. So most things that are "in Sound Out" are already "in Sound Garden". What Sound Garden has not used is mostly what neither app has built, plus a few files from the course and Sound Out that were not copied (section 5).
2. **I could not find "Falou" anywhere** in these three repos. `sound-garden/plan/falou-gauntlet/` was empty before this file. I did not look at the Falou app itself, so nothing here compares to it.

---

## 1. The teaching sequence we already have

### 1.1 The path in one table (course: `english-reading-course/course/level-N/`)

| Level | Name | Lessons | Sounds and spellings taught | Ends at |
|---|---|---|---|---|
| 0 | Start Here | none | Placement test, screener, tutor guide, guide for Urdu speakers | Placed |
| 1 | First Sounds | 14 | Hear sounds in words (1.01, oral only). Then s a t, p i n, m d, g o, c k ck, e u, r h, b f l, ff ll ss zz plus plural -s, j v w, x y z qu. All 26 letters + ck ff ll ss zz qu. Letter names vs sounds, b/d/p/q review | Reads and spells CVC words, 90%+ |
| 2 | Sounds Together | 14 | sh, ch/tch, th (two sounds), wh, ng/nk, 20 starting blends, 8 ending blends, 7 three-letter blends, -s/-es, -ed (3 sounds), -ing/-er, compound words and 2-syllable closed words | CCVC, CVCC and 2-syllable words, 90%+ |
| 3 | Long Vowels | 18 | a_e, i_e, o_e/u_e/e_e, drop-e rule, open syllables, y as vowel (2 sounds), soft c/g (ce ge dge), ar, or/ore, ai/ay, ee/ea, oa/ow/oe, igh/ie, ue/ew/ui, oo (2 sounds), -ild -ind -old -ost | Vowel team and silent-e words, 90% |
| 4 | The Full Code | 16 | er/ir/ur, air/are/ear/eer, oi/oy, ou/ow, aw/au/al, ea (short), silent letters kn wr gn mb, ph/ch/gh, consonant-le, -tion -sion -ture -ous -cial -tial, syllable division, schwa, doubling and y-to-i rules, a word-attack routine, first real (not decodable) texts | Long made-up words 90%, reads simple real text |
| 5 | Word Power and Fluency | 16 | 19 prefixes, 13 suffixes, 9 number roots, 20 Greek/Latin roots, fluency practice, Tier-2 vocabulary, finishes the Fry first-300 tricky words | About 100+ words per minute with expression; 2,000-3,000 word families |
| 6 | Reading to Learn | 16 | Comprehension, 5 text structures, reciprocal teaching, long sentences, 4 knowledge units (body, climate and water, money and government, Indus to Partition), checking sources | B2 text |
| 7 | Advanced and Critical | 14 | History sources, science claims, data in text, arguments, contracts, lateral reading, synthesis, literature | C1 |

Sources: `DESIGN.md` section 3 (master sequence), `course/level-N/README.md`. The order of L1-L4 is locked so that decodable texts stay decodable. Do not reorder it (RESUME.md: "L3 sequence changed: ar/or/ore moved to Level 3 ... Don't revert").

### 1.2 Counts for Levels 1-4 (counted from `sound-out/content/lessons/L*.json`)

| | L1 | L2 | L3 | L4 | Total L1-4 |
|---|---|---|---|---|---|
| Lessons | 14 | 14 | 18 | 16 | 62 |
| Blend-it lists: real words | 167 | 196 | 343 | 434 | 1,140 |
| Blend-it lists: made-up ("alien") words | 48 | 65 | 84 | 77 | 274 |
| Mastery check words: real / made-up | 57 / 47 | 65 / 65 | 92 / 81 | 66 / 67 | 280 / 260 |
| Tricky ("heart") words taught | 24 | 29 | 16 | 0 | 69 |
| Decodable stories (child version + adult version) | 23 (12 + 11) | 26 (13 + 13) | 34 (17 + 17) | 28 (14 + 14) | 111 |
| Words inside those stories | 553 | 1,723 | 2,412 | 3,132 | 7,820 |
| Sentences inside those stories | 139 | 190 | 213 | 255 | 797 |
| Listen and Talk passages (read TO the learner, above reading level) | 14 | 13 | 17 | 15 | 59 |
| Words in those passages | 1,438 | 1,451 | 640 | 472 | 4,001 |

Honest reading of these numbers:
- The decodable stories are **short**: about 24 words (L1), 66 (L2), 71 (L3), 112 (L4) on average. There are 111 of them (two versions of about 55 stories). There is no book-length decodable library. This is the thinnest part of "we have everything".
- Dictation sentences are in the lessons (about 40 across L1-L4 by grep: 11, 13, 4, 13), not in a separate bank.
- Every lesson also has one new Tier-2 word (73 in total, from the plan audit: 28 + 13 + 17 + 15).
- Comprehension questions for the stories are 2 literal and 1 "think" question. In the app they are **not graded**.
- Word lists across all prose: `sound-out/content/lexicon_full.json` has 3,362 entries (2,899 real, 463 made-up), every one lined up letter-by-letter with sounds from the CMU pronouncing dictionary. That is all words in all prose, so it is an upper bound for "words taught", not a count of words the learner can decode.
- Decodability is checked by machine: `english-reading-course/tools/decodable.py` reports 100% for the stories in L1-L4 (it checks letters only, not which sound a letter makes, so a human still checked sounds; two later critic passes still found a few leaks such as "mother" and "put").
- Counting caveat: the app's `check` words and the course's `blend` lists overlap by design.

### 1.3 Levels 5-7 (counted from `sound-out/content/sessions/`)

| | L5 | L6 | L7 |
|---|---|---|---|
| Sessions | 16 | 16 | 14 |
| Words in the reading texts | 8,432 | 9,607 | 9,309 |
| Fluency step | "read it smoothly" with phrase marks, 60-second pace screen in the app | same | same |
| Check | morphology, vocabulary, Fry words, cold-read fluency (WCPM plus expression), reading log | text structure, reciprocal teaching, syntax, lateral reading, knowledge check, writing | one big synthesis task plus a skills checklist |

Level 5 sessions follow one pattern: retrieval warm-up, word work, a phrase-cued fluency passage on a knowledge topic (water cycle, money, heart, Indus Valley, weather, solar system, electricity, simple machines, internet, Silk Road), vocabulary, write-to-read, check. Source: `course/level-5/README.md`, `DESIGN.md` section 4.

### 1.4 What each lesson contains (template, `DESIGN.md` section 4)

Warm-up review, Hear it (oral), Meet it (letter and sound), Blend it (10-15 real plus about 5 made-up words), Spell it (dictation: sounds, words, one sentence), Heart word (map the regular and the irregular part), Read it (decodable story, child and adult versions), Listen and Talk (read-aloud plus Tier-2 word), Check (5 real + 5 made-up + 1 dictated word, 90% to pass). Tutor notes list common errors with fixes (116 "common error" entries in L1-L4 lessons).

Sample lesson file: `course/level-1/lessons/L1.05-g-o.md`. Machine version: `sound-out/content/lessons/L1.05.json`.

### 1.5 Where each part lives (file paths)

- Course lessons: `english-reading-course/course/level-{1..7}/lessons/*.md`
- Mastery checks: `course/level-N/mastery-check.md` (L1-L7)
- Tricky word schedule: `DESIGN.md` section 3 and `tools/decodable.py` (HEART table)
- Story and check text as data: `sound-out/content/lessons/*.json` (L1-L4), `sound-out/content/sessions/*.json` (L5-L7)
- Words with sounds: `sound-out/content/lexicon_full.json`, `gpc.json`, `cmudict/`
- Tap-gate option sets: `sound-out/content/options*.json`
- Pictures: `sound-out/app/public/img/words/` (513 files plus `pictures.json`)
- Audio map: `sound-out/content/audio_index.json` (9,178 clips)
- Printable sheets: `sound-out/app/public/practice/` (108 lesson PDFs, 7 level PDFs, a teaching guide)

---

## 2. Research findings that must shape the plan

Only findings with real evidence behind them. "Source" is the file where it is written down; the study names are quoted from those files, not re-checked by me.

1. **Systematic phonics works, and works for older learners too, but with smaller effects.** Overall d = 0.41 (kindergarten d = 0.55, after grade 1 d = 0.27). Conservative review: word reading d = 0.27-0.38. Older struggling learners gain less (g about 0.10-0.16), so set honest expectations. Source: `english-reading-course/research/01` section 1, `research/03` section 6.
2. **Teach in this order: hear sounds, single letters (s a t p i n first), short-vowel CVC, digraphs and blends, long vowels and vowel teams, r-controlled and diphthongs, syllable types and division, then prefixes, suffixes and roots.** All 8 programs reviewed agree. Source: `research/07` section 2.
3. **Blend first, then spell.** Pair every sound task with its letter very early. Do not build a long "in the dark" sound-manipulation unit. Source: `research/01` section 5, rules 3, 4, 10.
4. **3-5 new sounds a week, gated by a check, not by the calendar.** For adults compress the CVC stage but keep the order. Source: `research/01` section 5, rules 2 and 9.
5. **Decodable text during and right after each new sound, then an off-ramp** to real text once the learner can decode about 90% of a passage. Do not stay on decodables forever. Source: `research/01` section 5, rule 5.
6. **Do comprehension and vocabulary from lesson 1** and keep two separate scores (decoding, comprehension). Never report one as the other. Source: `research/01` section 5, rules 6-7; `DESIGN.md` rule 8.
7. **Never teach guessing.** No "look at the picture" or "what makes sense" to work out a word. Cueing was rejected (reading-recovery results reversed in 2022 per `research/02`). A picture may show meaning only after the word is decoded. Source: `DESIGN.md` rule 1; `research/02`.
8. **Tricky words are mapped, not drilled.** Mark the regular part and the one irregular "heart" part. Many become fully regular later. Source: `research/02` section 1.7, `research/05` section 5h.
9. **Use made-up words in every check and placement.** A real-word score alone can hide memorised words. This is "the single most load-bearing design choice" for placement. Source: `research/07` section 5, `placement-test.md`, `level-1/mastery-check.md`.
10. **Place by skill, not by age; re-check at each level so fast learners jump ahead.** Adults need skip-ahead at sub-skill level, no streak-shaming, free pause and resume. Source: `research/04` section 5, rules 1, 6-8.
11. **Same skills, two registers.** Adults get adult-life topics (money, work, family, health, bus, market), never child-coded text. Source: `research/04` section 5 rule 5, `DESIGN.md` rule 6.
12. **Start at the first point where accuracy falls under 90%, never at total failure, and never skip a gap just because a later skill passed.** Source: `research/07` section 5 (placement rule).
13. **Spelling rules go in with their pattern:** FLOSS with closed syllables, drop-e with silent e, 1-1-1 doubling and y-to-i with suffixes. Syllable division is a flexible first guess, always checked with "is it a word I know?" Source: `research/03` section 5.
14. **Fluency: model, then assisted reading, then alone. Rotate texts. Use phrase-marked text, then fade the marks. Readers Theatre for older learners. Always score expression with speed.** Benchmarks come from Hasbrouck-Tindal 2017 (US native-speaker norms; the table in `research/05` section 5a was incomplete when written, so check the numbers before shipping any score). Source: `research/05` sections 5a-5b.
15. **Before pushing long words, check the learner can manipulate sounds in their head. If not, that, not more phonics, is the bottleneck.** (Kilpatrick.) Note this sits in tension with finding 3; the course keeps it brief and print-paired. Source: `research/05` section 5c vs `research/01` rule 10.
16. **Long-word routine: mark vowels, peel prefix and suffix, chunk into syllable types, blend, adjust stress.** Works for adults and English learners. Source: `research/05` section 5d.
17. **Vocabulary: Tier-2 words, friendly definition, example, active use, three or more exposures across days.** Wide reading alone is too slow. Source: `research/05` section 5e.
18. **Morphology from Level 4-5: 20 prefixes cover about 97% of prefixed words; "un-" alone is about 26%.** Use it for decoding and spelling, not as a comprehension shortcut. Source: `research/05`, `DESIGN.md` section 1.
19. **Reading to learn: knowledge-rich texts that build on each other, brief strategy teaching (about 6 strategies, 10% of time), text structure (g = 0.56; 0.96 for struggling readers), reciprocal teaching, lateral reading.** Source: `research/06`, `DESIGN.md` section 1.
20. **Speed matters for older learners: short, frequent sessions (near-daily), smallest group size (one-to-one equals the app).** Source: `research/03` section 5 (Wanzek et al.).
21. **Urdu-first learners are not "already literate for English".** Vowels are always written in English but usually left out in everyday Urdu; the trouble spots are th (/θ/ /ð/), v vs w, short vowel contrasts, and consonant clusters. Teach direction and the alphabetic idea explicitly. ASER 2023: about half of children in Pakistan cannot read a simple Urdu story, so do not require Urdu literacy. Source: `research/04` section 6, `urdu-speakers.md`.
22. **Listening to a child with speech recognition is not reliable.** Open speech recognition (Whisper and similar) repairs what it hears, so a child's "sut" for "sat" or a made-up word is turned into a real word. Child speech has about 13-16% word error even after tuning on 8-12 year olds; zero-shot about 28%. Our users are younger and say isolated sounds. The safe design is a **witness, not a judge**: confident "yes" counts, anything else says "ask a grown-up"; never punish on a machine "no". Source: Sound Out `plan/research/research-03-listening.md` sections 0-2; confirmed by the app's own result: "Speech recognition cannot tell n from m, ng, the two oo sounds, or th from f" (Sound Out README, Open).
23. **Retention needs a next-day retrieval, not same-sitting recognition.** A same-sitting tap check with 25-33% guess rate can pass a child who decoded nothing. Source: Sound Out `plan/qa/pedagogy-round1.md` gaps 1-2; `plan-v6.md` section 3.3 (decision 14).
24. **Competitor fact that matters for the plan:** none of Khan Kids, Reading Eggs, Teach Your Monster or Duolingo ABC has an in-app teaching guide for the adult; none serves adults. Source: Sound Out `RESUME.md` (2026-10-11), `research-01-competitors.md`.

---

## 3. Decisions already made (do not re-open) and lessons from failures

### 3.1 Course rules (the contract, `DESIGN.md` section 2)
1. No cueing. 2. Decodable means decodable (95% or more, story words flagged, max 2 per text). 3. Blend before segment, letters with sounds. 4. Mastery gate, not calendar: 90% on real plus made-up words. 5. Tricky words mapped, never flash-carded. 6. Two registers, one skill. 7. Comprehension from day one. 8. Two metrics, never blended. 9. Urdu and South Asian notes. 10. No streak shaming, pause-safe. 11. Multisensory is optional. 12. Honest citations.
Other course decisions: placement test is "PAST-informed, not a PAST clone" (copyright); L1 pace is one new sound per sitting, adults may combine sittings if the mini check is 90% or more; the course has **not** been piloted with real learners (`README.md`, Limits).

### 3.2 Voice and audio rulings (owner decisions, `sound-out/plan/decisions.tsv`)
- **One English teacher voice for everything: ElevenLabs "River" (`eleven_v4`), pre-rendered, shipped as files** (decisions 16-18). Kokoro and other local voices were rejected by the owner after listening. Human recording was dropped.
- **Hybrid for Levels 2-7 (decision 30):** local voice (Kokoro "af_river") for easy clips (words, sentences, instructions); River for hard clips (isolated sounds, made-up words, blends). 60 weak local clips were re-rendered in River afterwards.
- **The 43 isolated sounds (2026-10-16, "v5") are in teacher style:** long ("mmmm", "ssss"), repeated ("tuh, tuh, tuh"), or vowels as a short phrase with the example word cut off ("ah, ah, ah ... apple"). **Picked by the owner's ear.** Played **once** in meet-a-sound. Source: Sound Out README "The 43 sounds".
- **Rejected by the owner and must not come back:** sounds cut out of word renders (inaudible, too short), 247 v3 candidates (TTS v3/v4, speech-to-speech, Kokoro IPA), sounds cut from real words plus stretching (v4, "worse"), held nasals and hums that sounded wrong (decision 20), Kokoro audio.
- **Do not drive the voice from a pronunciation dictionary.** It was tested (decision 21) and it broke the short u sound (mug became mog), made sentences worse and slower. Keep CMU dictionary data as the source of truth for which sounds a word has, not as a voice control.
- **Still open on audio:** sound "v" is provisional (owner has not picked from 4 new takes); weak on phone speakers: ng n m v w l z h p b g; the short clips used inside blended words (`ph:<x>`) are still the older set; 26 real-word clips sound off to the checker (vat, dat, thur, whiff, tin, pap and others); some scripts read symbols aloud ("slash", "equals"), "BILAL" is read "Belal"; ElevenLabs commercial terms for shipping clips are **not checked**.

### 3.3 Teaching and product rulings
- **No speech gate in v1.** Progress is decided by tapping, not by speaking. A "grown-up listening" helper mode exists (grown-up taps "said it right" or "not yet"). Labelled provisional when only taps were used. Machine listening is a later option (witness only).
- **No picture next to an unread word. The picture appears after the word is decoded.** If one answer in a set has no clean picture, the whole set is spoken-only (later replaced by swapping in a pictured foil at run time).
- **Tap gate = 2x2 grid** {target, first-sound change, vowel change, both} built from sound data, with only taught sounds in the foils, made-up words that are legal spellings and sound like no real word (blocklist).
- **A failed check is never a pass.** Teach again first, then re-check; second failed try parks the check as provisional and sets a quiet grown-up flag; never lock the child out. (Fixed after pedagogy critic gaps 2-3.)
- Whole word is played after the sounds in blend and repair (gap 3 fixed). Mini check needs at least a few judged items. No timer on the child track.
- **Never loss-framed:** no hearts, no streak numbers, plants and stickers never removed, a garden that grows one flower per day practised and never resets. No account, no age question, no typing for children, no ads, no network permission.
- Two tracks: child (mascot) and grown-up (calm, no mascot). Same course.
- Global first: the core works with no home language; home-language help is an optional pack (decision 9).
- Process rules from the owner: the owner is not asked to judge (critics plus machine gates judge; the owner's ear is final only for the sounds); one agent edits the app source at a time; pathspec commits; haiku for critics; blind critics compare against a real reference; delete caches without asking.

### 3.4 Lessons learned from failures (worth copying into the plan)
1. **Isolated sounds took 5 tries (v1 sliced, v2 short clips, v3 candidates, v4 cut from words, v5 teacher style).** Machine gates (formants, speech-to-text) did not replace the owner's ear. Lesson: in this product the sound is the core, so budget real owner listening time, and keep a phone-recorded fallback (owner or teacher records, then speech-to-speech into the voice).
2. **Self-report ("I said it") passed a mastery check with nobody hearing the child.** A failed check was counted as a pass and celebrated (found by the pedagogy critic on 2026-10-11, fixed). Always test the failure path.
3. **Same-sitting taps are not learning.** Gaps still open: next-day retrieval and the cap of 2 new sounds a day were planned (decision 14) but I found **no code for them**, and `path.js` has `OPEN_ALL = true` (everything unlocked) in the test build.
4. **Tap-gate options leaked the answer** (the answer was the one word that shared a sound with all the foils); fixed with the 2x2 rule. Picture questions leaked answers by elimination; fixed by "pictured set or spoken set, never mixed".
5. **Mechanical decodability checks miss sounds.** The practice-sheet critic found words like "mother", "holding" and "put" that passed a letters-only check. Gate must check the sound a letter makes, not only the letter.
6. **Speech recognition cannot judge isolated sounds or told apart similar ones** (n/m/ng, the two oo, th/f). Do not build a gate on it.
7. **A bug that looked like an app crash was a test-driver limit** (white screen at sitting 305). Check the test tool before the app.
8. **Meet-a-sound still has NEEDS WORK** from the phonics critic: picture only on step 1, step 4 never checks the child made the sound, and the s/z pick uses a z not yet taught. Not fixed in either app.
9. **Placement was never built.** Decision: night one is a lesson, not a test; placement is an opt-in "I can read some" skip.
10. **Plan gauntlet stopped after 5 rounds** (decision 17): the open questions were empirical, so prototype and playtest instead. No real child has used the app yet ("A phone playtest with a real child is still needed").
11. Hosting: public web version of Sound Out went down when its repo went private. Sound Garden is meant to be the public web version; its Pages setup is still on its TODO.

---

## 4. Assessment and mastery design we already have

### 4.1 In the course (on paper, complete)
- **Placement test** `course/level-0/placement-test.md` (about 6,800 words):
  - Stage 0: 4 intake questions (can read any English? taught in another script? first language? always found languages hard?).
  - Stage 1: oral sound awareness ladder (compound-word deletion, onset and rime, phoneme deletion and substitution, vowel substitution), scored two ways: **correct** and **automatic** (answer inside 2 seconds).
  - Stage 2: letter-sound grid (26 single letters; digraphs; vowel teams and r-controlled).
  - Stage 3: decoding ladder, 5 tiers matching Levels 1-5, each with real and made-up words; each made-up word has an IPA gloss.
  - Stage 4: one-minute oral reading with DIBELS-style hesitation rules, scored against Hasbrouck-Tindal norms.
  - Stage 5: short comprehension check.
  - Rule: place at the first checkpoint under 90%. Takes 15-20 minutes, 5 minutes for strong readers.
- **Screener** `screener.md`: non-diagnostic questions that flag "consider a formal evaluation"; never labels anyone dyslexic.
- **Level mastery checks** `course/level-N/mastery-check.md`: for L1, six parts scored separately (letter sounds 28/31, real words 18/20, **made-up words 9/10**, tricky words, dictation, b/d/p/q). Never averaged. Each failure type has a **reteach map** (for example "made-up words low but real words fine means memorised words; re-run L1.02-L1.06 blending"; "3 or more parts fail: repeat L1.10-L1.13 as a block"). L4 has six sections (real words, made-up one-syllable, made-up long words, real long words, dictation, an authentic passage with an unknown-word protocol). L5 adds a cold-read WCPM plus expression rubric. L6 and L7 are task-based.
- **Lesson gates:** 5 real + 5 made-up + 1 dictated word, 90% (about 10 of 11) on first attempts only. Tutor notes carry the likely error for each lesson.
- **Design states in research** (`research/04` section 3.2): in lesson, gate, then next lesson, or reteach (max 2), or parked after 3rd miss; "skip" means take the check first; level check; next-level mini placement so fast learners jump; automatic repair insertion when an old sound's review box drops twice in a week.

### 4.2 In the app (what is actually built, `sound-out/app/src`, same in Sound Garden's copy)
- **Per sitting:** a mini check, 5 items, bar 80% (4/5) of judged first tries, at least a few items judged. Results are stored as `{item, kind, correct, mode}`; `mode` is `tap` (recognition only) or `helper` (a grown-up listened).
- **States stored:** `checked`, `still_learning`, `parked`, `unfinished`; a `provisional` flag (true when parked, or passed on taps alone); `helperFlag` set when a check parks. Code: `session.js` lines 105-191, `path.js`.
- **Review:** Leitner boxes 1-5 per learner and per item (sound, tricky word, word), scheduled in sittings (1, 2, 4, 8, 16), two wrong in a row drop to box 1 (`scheduler.js`). Stored in the browser (IndexedDB).
- **Grown-up area** behind a sum gate: guide (1,775 words), helper mode, calm-motion switch, privacy. A per-child "what was learned" view was planned (plan-v6 3.9) but the README says the guide's grown-up view is "only the sum gate + home stats".
- **Not built (README, TODO):** placement test, word chains, sentence dictation, next-day retrieval, new-sounds-per-day cap, "mastered" (needs a helper), WCPM, stroke-scored tracing, any speech check.
- **Phoneme-level diagnosis:** **does not exist.** The course reteach map is by letter or lesson ("specific letters missed", "misses cluster on one lesson's sound"), written in prose. The app does not record which sound a wrong answer was about. The data to do it is there (`lexicon_full.json` maps every word to its sounds; `options.json` records which cell differs by first sound, vowel or last sound), but no code reads it.

---

## 5. Asset or idea by place

Effort key: S = under a day, M = a few days, L = a week or more. "In Sound Garden" is judged from its `engine/`, `public/` and `src/` folders; "partly" means present but weaker or not wired for the goal.

| Asset or idea | In course | In Sound Out | Used in Sound Garden today | Reuse effort |
|---|---|---|---|---|
| Level 1-4 lessons as data (62 lessons) | Yes (markdown) | Yes (JSON) | Yes (copy at `engine/content/lessons`) | S (already there) |
| Level 5-7 sessions (46) | Yes | Yes (practice only, no gate) | Yes, as practice only | M to add gates and scoring |
| 1,140 blend words + 274 made-up words | Yes | Yes | Yes | S |
| Mastery check words (280 real, 260 made-up) | Yes | Yes | Yes, but as a tap check | S |
| 111 decodable stories (child + adult) | Yes | Yes | Yes, tap-a-word | S (they are short; see section 6) |
| 59 Listen and Talk passages | Yes | Yes (ungraded, no picture answers) | Yes | M to grade |
| 69 tricky words with the regular/irregular map | Yes | Yes | Yes | S |
| CMU dictionary lexicon: every word aligned to its sounds (3,362 words) | No | Yes (`lexicon_full.json`) | **No** (only a small `lexicon.json`) | S to copy; this is the base for weakness by sound |
| 43 teacher-style isolated sounds | No | Yes | Yes (synced; v provisional) | S |
| Word audio and sentence audio (9,178 clips) | No | Yes | Yes (about 7,990 files) | S |
| 2x2 tap-gate option sets | No | Yes | Yes | S |
| Word pictures (400 words + 112 scenes) | No | Yes | Yes (513 files) | S |
| Leitner review per item | Idea only | Yes | Yes | S |
| Failed check is not a pass, reteach, park, helper flag | Yes (rule) | Yes | Yes | S |
| Grown-up helper mode (tap "said right / not yet") | Idea (judge's card) | Yes (no judge's card) | Yes | M to add judge's card |
| Sound it out (build a word, split it, say it) | No | Yes | Yes | S |
| Practice sheets (117 PDFs) + teaching guide PDF | No | Yes | Yes | S |
| Grown-up guide (1,775 words) | Yes (tutor guide) | Yes | Yes | S |
| Placement test (6 stages, 5 decoding tiers) | **Yes, full** | **No** (listed "not built") | **No** | M-L (taps and made-up words work; the oral stages need a helper) |
| Screener (flag, no label) | Yes | No | No | S |
| Per-level mastery checks with reteach map | Yes | Partly (one "show what you know" per lesson, not the level instruments) | Partly | M |
| Tutor-note common errors (116 entries L1-L4) | Yes (prose) | **Not in the JSON** (6 lesson files mention "tutor") | No | M to tag items with error type |
| Oral sound-awareness ladder with automaticity (2 s) | Yes | Partly (oral checks in L1, no timing) | Partly | M |
| Urdu-speaker notes (v/w, th, short vowels, clusters) | Yes | Only as ideas for helper packs; no packs built | No | M per language |
| Next-day retrieval, 2 new sounds a day | Idea | Planned (decision 14), **not coded** | No | M |
| "Mastered" mark (a helper heard the learner read) | No | Planned, not built | No | M |
| Fluency: phrase-marked texts, 60 s pace, WCPM, expression rubric | Yes | Partly (pace screen, no WCPM) | Partly | M-L (needs listening or helper) |
| Speech listening (witness-style check) | Research only | Research and a spike (Whistle on clips); not built | No | L (and risky; see section 6) |
| Home-language helper packs | Idea | Idea (plan-v6 7.2), none built | No | L per language |
| Level-0 "start here" and Urdu guide pages | Yes | Folded into the guide and onboarding | Partly (teach page) | S |
| Child track with mascot; calm adult track | Yes (two registers) | Yes (Tilo) | Yes (Sprig), same engine | S |
| Garden progress (plants, blooms), landing page | No | No | **Yes (new in Sound Garden)** | already done |
| Level 5+ knowledge texts with Tier-2 vocabulary | Yes | Yes (practice) | Yes (practice) | S |

---

## 6. What is truly missing everywhere for the product goal

Product goal: more students; know where each student is weak; send each one a custom helper so they learn.

1. **A per-learner weakness model.** Missing in all three. Today the app keeps a pass or fail per sitting and a Leitner box per word, but never says "this learner mixes up /e/ and /i/ in the middle of words" or "ends of words are the problem". Needed pieces, all small, none built:
   - Record each wrong answer with the sound or spelling that was tested (from `lexicon_full.json` and the option cell that was wrong).
   - Roll up per learner by sound and by position (first, middle, last) and by confusion pair (b/d, a/e, v/w, th/f).
   - Add an error type to each lesson item from the tutor notes (116 entries are in the markdown, not in data).
   - Use the course's own rule: made-up word score low while real word score fine means memorised words.
2. **Targeted remediation content.** The course has reteach maps in prose only. The app has generic "teach it again". Missing: a bank of short fix-up sittings per sound and per confusion pair (hear, blend a small word list, check with fresh made-up words), built from the existing lists and the 2x2 option engine. The course's own rule is "re-run that lesson's Hear it, Meet it, Blend it, not the whole lesson", so the pieces exist but are not cut out.
3. **Speech practice.** Missing, and the research says be careful. A learner's own voice is never heard. The "I said it" step is self-report. Safe version from the evidence: record and replay, "say it, then hear the model, then tell us if it matched", plus a grown-up tap. A machine "yes" may count; a machine "no" must mean "not sure", and nothing should depend on telling n from m or th from f. Real listening for child speech is a research project, not a feature.
4. **Stories with audio at the right size.** The 111 stories are tiny (about 70 words on average, 7,820 words in all) and the Level 3 and 4 passages are the only ones near a short page. There is no library of real decodable readers per level, which is what "goes toward reading stories" implies. Research asks for a large pool per level so words come back many times, each with 3-5 questions (`research/04` section 5 rule 4). Question types for stories are not graded in the app. I did not confirm whether stories play as a full read-to-me with word highlight (tap-a-word audio does exist).
5. **A placement and "where is she now" start.** The course has a full placement test; no app has it. Without it, a new student either starts at lesson 1 or taps through lessons (all unlocked in the test build). The research is clear that a quick first check is what keeps adults and older children from quitting.
6. **Teacher and parent view.** Only a sum-gated home screen and a text guide exist. Missing: per child, "learned, shaky, not yet" by sound; the helper flag list; a one-page printout; and a way to send a note or a practice sheet for that child's weak sounds. The 117 practice PDFs are per lesson, not per weakness.
7. **Next-day retrieval and daily limits.** Planned, not coded. This is what turns "passed today" into "still knows tomorrow", and it feeds the weakness model.
8. **Fluency and comprehension scoring.** Levels 5-7 are practice with no score. WCPM and expression need listening or a helper. Comprehension answers are open oral questions with no model-answer check, except "check yourself" in L5-L7.
9. **Home-language help packs.** None built. The plan is for glosses and sound-trouble notes per language; the course has Urdu notes in prose only.
10. **Real-child testing.** No child has used either app. Every "win" so far is a blind AI critic or a machine check. The first real data (where children actually fail) should drive the weakness model.
11. **Small known defects to carry in the plan:** v sound provisional; weak sounds on phone speakers; meet-a-sound steps 4 and 5 (no sound check for the child, picture on step 1 only, a z used before it is taught); 17 words in L1-L4 that use a not-yet-taught spelling (baselined in `sound-garden/plan/decodable-known.txt`); L5-L7 practice sheets thin; ElevenLabs commercial terms unchecked.

### What Sound Garden has not yet used (short list)
- `lexicon_full.json` (sound-aligned words), the CMU data and the made-up word blocklist (needed for the weakness model and for fresh made-up words).
- The course's placement test, screener and level mastery checks with their reteach maps.
- The tutor-note error types (116 entries).
- The oral-awareness ladder with the 2-second automaticity score.
- Planned but unbuilt Sound Out ideas: next-day retrieval, per-day cap, judge's card, "mastered", home-language packs, listening as a witness.
- Fluency scoring (WCPM plus expression) for L5+.

### Questions the plan should answer
- Which of Sound Out's later fixes are not in Sound Garden's `3283e35` copy? (The two engines have already drifted: about 50 source files differ or exist only on one side.) Decide whether Sound Garden syncs from Sound Out or forks.
- Who listens to the sounds and judges them, since machine gates did not work?
- Where does the grown-up see weakness: in-app (sum gate) or on a web page for teachers?
