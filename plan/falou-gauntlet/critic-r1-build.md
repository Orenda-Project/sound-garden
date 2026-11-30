# Critic round 1: can a builder build PLAN-v1?

Reviewer: harsh critic, read-only. I did not change code. I checked PLAN-v1.md against `~/Documents/free_work/sound-garden` and `~/Documents/free_work/sound-out`.

Short verdict: the plan is well organised, but the learner model (M-B) and the helper engine (M-D) stand on a data file that does not cover this site's words. M-G's "real URLs" idea would break the app as built. The CI failure has a clear cause that the plan missed. Fix the ten items at the bottom before anyone builds.

---

## 1. Files, counts and data shapes: what matches and what does not

Matches (checked): `engine/app/src/scheduler.js` is 15 lines with box, wrongRun, due. `gate.js:138` is the `mark('gate-answer')` line. `audio.js:11` is `mark()` pushing to `so.trace`. IndexedDB is `sound-garden` v1 with settings, profiles, progress, cards. `options.json` has 252 targets with foil `cell`. 101 skills (31 + 20 + 24 + 26). 9,105 clip keys; 4,803 are `src: local`. 46 L5-L7 sessions (47 files with index). 108 lesson files. `practice.js:13` and `privacy.js:49` are right. `engine/VERSION` exists. `plan/decodable-known.txt` has 17 lines.

Mismatches and gaps:

| # | Plan says | Reality | Path |
|---|---|---|---|
| 1 | Slim `lexicon_full` gives skills for the words the app uses | `lexicon_full.json` has 3,362 words but Sound Garden's own content uses about 3,740 distinct words (lessons + options). **1,333 are missing.** Almost all of those are foils (1,327). Only 6 are lesson words. Foils can be handled from `options.json` `p` arrays, but the plan never says so. | `sound-out/content/lexicon_full.json`, `engine/content/options*.json` |
| 2 | "each real word has `align`" and made-up words are scored apart per skill | True for real words only. **563 entries have no `align` at all: all 463 made-up (`composed`) and 100 `course-ipa` real words.** Of the 1,252 option targets, 334 have no align. So the made-up half of "real vs made-up per skill" cannot be computed from the file the plan names. | same |
| 3 | Slim copy is "about 27 KB gzipped" | I measured it: 27.3 KB for all words (25.6 KB real only). So the number holds, but only for a file that is missing the app's words (row 1). Add the missing words and the made-up ones and it grows. Full file is 131 KB gz, do not ship it. | |
| 4 | Map Arpabet to course sound ids "via `gpc.json`" | There are four sound vocabularies: Arpabet in `align` (`AH`, `IH`), IPA in the file's `gpc` field, course ids in `gpc.json` (`s`, `a`), and lower-case Arpabet in `options.json` `p` (`ae`, `ih`). Also `a` aligns to `AH` (schwa) in lexicon_full. `gpc.json` only has 31 entries; L2-L4 sounds sit in `levels/L*.json` `g2p`. The plan's skill ids (`"o>o"`, `"d>d"`) match none of these. The mapping is the hardest part of M-B and is one line in the plan. | `engine/content/gpc.json`, `levels/L2-4.json` |
| 7 | "Delete 42 orphan audio files in `public/audio/`" | The 42 are **untracked in git** (`??`), not part of the repo. Deleting them changes nothing on GitHub or in CI. 85 files are not in the index `id` set; about 43 are probably the `soundsV2` clips, which is why a naive delete is dangerous. | `public/audio/` |
| 8 | "pass the existing 111 stories except the 17 baselined" | I cannot find 111 stories. `engine/content/lessons` and `levels/*.json` have no `stories` key. `check_decodable.py` checks blend/spell word lists per sitting, not stories. The 17 entries in `decodable-known.txt` are lesson-sitting misses (`L2.04:D word 'sentence'`), not 17 words (it is about 5 distinct words). The S3 proof target does not exist as described. | `tools/check_decodable.py`, `plan/decodable-known.txt` |
| 9 | Level 5-7 files: `screens/session/warm.js` in 1.1 but `screens/warm.js` in M-B | Both exist. They are different files. The builder will not know which to change. | `engine/app/src/screens/warm.js`, `screens/session/warm.js` |
| 10 | `tools/iso_sounds.py` (in audio.js comment), `gen_options.py` | Not in this repo (`tools/` has neither). The plan says "from Sound Out" for gen_options only. | |
| 11 | "first load ~97 KB" | The CI gate (`tools/size_budget.mjs`) allows **300 KB gzip**, not ~90 KB. The plan has no number of its own to hold the line. | `tools/size_budget.mjs` |
| 12 | `engine/app/src/screens/session/index.js`, `levels.js`, `src/ui/landing.js` | Exist. OK. | |

---

## 2. Milestone exit tests: can a script or person run them?

| Milestone | Problem | Rewrite |
|---|---|---|
| **M-A** | "CI green on 3 pushes in a row": scriptable (`gh run list`). "`facts.py` and docs agree": scriptable. "no '108 lessons, 7 levels' claim without the label": vague, a grep for a phrase cannot prove it. "test phone named": a fact, not a test. | (1) `gh run list --branch master --limit 3 --json conclusion` all `success`. (2) `python3 tools/facts.py --check` exits 0 and fails on a planted wrong number in README. (3) `grep -rn "108 lessons"` over README, TODO, `src/ui/landing.js`, `index.html` returns zero lines that lack the word "practice" within the same sentence. (4) `docs/test-phone.md` exists with make, model, RAM, Android version (person check; do not block the other exits). |
| **M-B** | Item 1 "100% of judged answers write exactly one event" is good if the driver counts gate answers independently (compare to `trace`, which is the thing being replaced). Item 2: "under 5 MB" and "10 ms" are both labelled unverified; fine for a target, but they must be a measured pass/fail on the named phone. Item 3 (200 simulated children) is runnable but "true weak skills" depends on the generator's assumptions. Item 5 "child is not upset" is an opinion. No migration test at all. | Add: **Migration test**: seed IndexedDB v1 with a fixture profile (progress with 30 passed sittings, 40 cards, 5 stickers, village pieces); open the v2 build; assert profile, progress, cards, stickers byte-equal and the grown-up page renders non-empty. Item 2: Playwright with CPU throttle 6x on the named phone profile; 10,000 events inserted in batches of 100; median `put` under 10 ms and `navigator.storage.estimate()` delta under 5 MB. Item 5: replace with "owner notes yes/no: did the child finish day 2 warm-up". |
| **M-C** | Item 1 "20 scripted profiles land at first under-90% point 20 of 20" is runnable. Item 2 timing "under 3 minutes / under 12 minutes" is runnable by the driver. But the item bank is not built: "about 100 decoding items [to be confirmed]". Item 3 fine. | Make it two steps: first the build script prints item counts and fails if a tier has fewer than 8 real or 8 made-up items; then the 20 profiles. Add a profile for "guesser" (random taps): must not place above L1.05 in 50 random seeds. |
| **M-D** | Item 1 proof uses 111 stories that do not exist. Item 2 "human sample has 0 leaks" is a person check; fine but name the person and the file where the sample list and result are logged. Item 3 "returns a drill with at least 6 items" is runnable. Item 5 is a child opinion. | Item 1: "checker run over every word in every L1-L4 blend/spell list plus `engine/content/sessions/*.json` text; must flag `mother`, `put`, `holding` when injected into a test story at L1; and 0 false rejects against a list of 200 words hand-labelled decodable by the owner." Item 2: `stories/review-log.json` lists the 20% sample and a signed result. |
| **M-E** | "works offline on the test phone" is a person check. "0 bytes of audio in IndexedDB or network" is a good driver check but a headless Chrome with a fake mic is not an old Android phone. "child uses 'my turn' without being told twice" is an opinion. | Split in two: **automated** (Chromium with `--use-fake-device-for-media-stream`, mic denied by `grantPermissions([])`, then no mic device: every screen still reaches its next button; `indexedDB` and network log contain no `audio/` blob) and **manual device list** (one row per phone: Chrome version, mic prompt shown, record works, playback works). |
| **M-F** | Banned-word list test and contrast are runnable. "10 simulated children match the learner model 10 of 10": OK. "Owner finds it true" is fine as a person gate. "readable in black and white" is a person check. | Add a snapshot test of the printable page at A4 (Playwright PDF, page count must be 1). |
| **M-G** | "Lighthouse SEO 90+ on 5 sample pages": runnable. "WhatsApp link shows a picture": not testable by script; use a person check with a named link on a real phone, or fetch the page and assert `og:image` returns 200 and is under 300 KB at 1200x630. "Install prompt appears once": runnable in a driver. | Add the deep-link test (section 5 below). |

---

## 3. Weakness record and learner model

**Is the data shape enough for what M-F and M-D promise?** Not yet. Gaps:

1. **"9 of 12 tries right this week"**: needs a week window. The plan rolls events older than the newest 20,000 into counters, and the skill record only has lifetime counters. A week window works only from raw events, which survive about 20,000 answers. Fine for 6 months of daily use (see below), but the plan must say counters are lifetime and "this week" is computed from events, never from `skills`.
2. **"confusion pair picked 2+ times in the last 7 days"** (M-D rule): `confused` in the skill record is a lifetime counter without dates. Must come from events. Say so, and index events by `[pid, day]`.
3. **Plain reason "mixes up a and i in the middle of a word"**: needs the position of the changed sound. The event has `pick.cell` (`vowel`, `final`...) and `pick.w`, but not the two skills involved. Store `confusedWith: "a>ae|i>ih"` and `pos: "mid"` on the event. Otherwise the reason must be re-derived from words, which fails for the 1,327 foil words that are not in the lexicon.
4. **Made-up vs real per skill**: `pseudoN/pseudoK` exist, but made-up words have no align (section 1 row 2), so which skills a made-up word touches is unknown. Use the `skills` from the item's own spelling and a rule, or add align for the 463.
5. **"knows it" = learned + next-day pass**: needs `learnedDay` AND the date the retrieval was passed. The skill has `learnedDay` only. The model also has no field saying "first met on day D" for the "not met yet" group. That is derivable from `progress.sittings`, but the plan never says the report reads `progress`.
6. **BKT with `mode` guess rates** (tap 0.25, helper lower): after the cap rolls old events into counters, you cannot replay BKT; `pL` is stored, so fine. But if priors change after the playtest ("re-set from pooled playtest data"), you cannot recompute old children. Store `pL` and the prior version.
7. **Event key**: `id` has no rule (uuid? `pid:t:n`?). Two taps in the same millisecond collide. Specify it and add indexes: `events` by `pid`, by `[pid, day]`; `skills` by `pid`. The current `db.js` only has one index (`cards.profileId`).
8. **One event per judged first try or retry** versus exit test "writes exactly one event": retries are events too (`first: false`). Be exact: one event per judged answer including retries; first-try flag set on the first.

**Storage over 6 months of daily use.** An event as drawn is about 250 bytes of JSON, call it 300-400 bytes in IndexedDB. A busy child might answer 150 items a day, so 6 months is 27,000 events. The 20,000 cap would be hit at about 4 months. 20,000 x 400 B = 8 MB, **above the plan's own 5 MB for 10,000 events** only if events are heavier than the plan assumes. Two real risks: (a) mobile browsers with low disk may evict IndexedDB for sites not installed (add `navigator.storage.persist()`, and say what happens when it is refused); (b) the rolling job is "keep last 20,000, roll older into counters" with no spec for when it runs (on every write is slow; on startup blocks the first paint on a weak phone). Run it in idle time, 500 events at a time.

**Migration from today's profiles without losing a garden.** The plan says `VERSION = 2` and "new stores events and skills", and nothing else. In the real code:

- `onupgradeneeded` in `db.js` **creates all four stores unconditionally**. Opening an existing v1 database as v2 with that handler throws `ConstraintError` on `createObjectStore('settings')` and the app will not open. The handler must branch on `event.oldVersion` (create the v1 stores only if `oldVersion < 1`, the new ones if `< 2`).
- `open()` has no `onblocked` or `onversionchange`. A child with the site open in two tabs (home-screen app plus the Chrome tab is common) blocks the upgrade forever. Add both handlers and close the old connection.
- Existing children have `progress.sittings` and `cards` but no events. After migration their grown-up page would say every sound is "not met yet" and the "2 new sounds a day" cap would apply to sounds they already know. Needed: a **backfill** that creates skills from `progress.sittings` (passed sittings carry `new`) with `n:0` and `learnedDay` set to the sitting date, flagged `migrated:true`, and the cap counts only sounds with no `learnedDay`.
- `cards` are scheduled by **sitting count**, the new retrieval by **calendar day**. The plan does not say how they coexist or whether the `warm` step reads both.
- Test it with a fixture (section 2, M-B).

**The cap versus the lessons.** `engine/content/lessons/L1.09` and `L1.11` introduce 3 new sounds and `L1.12` introduces 4 (x, y, z, qu), one per sitting. A cap of 2 per day means a child cannot finish L1.09 in one day, and the path's gate (`path.js`: next sitting opens when the mini check passes) has no "refused for today" state. Say what the screen shows mid-lesson and that L1.06 (c, k, ck all say /k/) counts as one sound or three.

---

## 4. Performance budget and offline cache

| Milestone | First load | Offline cache | Problem |
|---|---|---|---|
| M-A | about 0 | small | Fine. The CI gate is 300 KB; the plan quotes ~90-97 KB. State both and say which one fails the build. |
| M-B | `learner.js` under 5 KB [target] plus `lexicon_gpc.json` (27 KB gz+, probably 35 KB with missing words) | same | The plan loads the lexicon at start? It must lazy-load it on first answer or the 27 KB lands in the app path. The size budget script only measures the landing page, so **nothing in CI measures the app (`#/play`) first load**. Add a second gate for `#/play`. |
| M-C | `placement.json` about 140 items | small | Fine if lazy. New clips for made-up placement words. |
| M-D | story index at start; stories lazy; **124 + 80 = 204 stories x (30-55 words) of audio plus 204 pictures** | Cache grows: 25-30k + 30k characters of new speech is roughly 60-90 minutes of audio at the plan's own 14 chars/s, about 5-10 MB at the index's 2-15 KB per word clip, plus 204 WebP at 10-15 KB (2-3 MB). | The service worker `STATIC` regex caches `audio/img/practice/assets` cache-first by name, but **story JSON is not in that regex**, so it falls to network-first. A story you opened yesterday works offline only if it passed through the fetch handler once. "Weak sound -> story" offline for a story the child never opened will fail. Either list stories in the precache or add `/stories/` to `STATIC` and a prefetch message. Also `V = 'sg-v1'` is hard-coded: every new story or data shape that must replace an old cached file needs a version bump; current rule "cache first, never changes under the same name" is wrong for `hints.json`, `placement.json`, `lexicon_gpc.json` unless they are hashed by Vite. State that they are. |
| M-E | `myturn.js` small. **Witness model 16.9 MB (Whistle) or 40-50 MB (Vosk)** on a weak data plan | The cache gains 17-50 MB; there is no "ask before downloading" step in the plan. | Opt-in is good. Show the size and a Wi-Fi hint before fetch. |
| M-G | 101 pattern pages + share cards | Each page must not be precached (101 pages x HTML); must not enter the offline set. | See next section: how the pages load assets. |

**Base path danger.** `vite.config.js` has `base: './'` and the SW registers `./sw.js` with scope `./`. Pages are served at `/sound-garden/` (project site). Today every URL is `/sound-garden/` plus hash, so relative paths work. The plan adds `/sounds/<pattern>/` pages. A relative `./assets/x.js` on `/sound-garden/sounds/ee/` resolves to `/sound-garden/sounds/ee/assets/x.js`: **404**. Every prerendered page needs its own base prefix (`../../`) or a `<base href>`, and the build must test each depth. This is the same class of bug that has 404'd before.

`practiceUrl`, `audio.js` BASE use `import.meta.env.BASE_URL` which is `./` at build time; with `base: './'` Vite emits relative URLs, fine today, wrong on nested pages.

---

## 5. Hash routes to real URLs on GitHub Pages

The plan has two options in one sentence ("use a `404.html` redirect or keep the app on hash and make only content pages real"). A builder will pick wrong. Facts:

- `src/router.js` routes only on `location.hash` (`#/play`, `#/play/lesson/L2.04`, `#/teach`). The router file also notes the artifact build forbids history changes; that build shares this router.
- GitHub Pages serves `404.html` with status **404** for unknown paths. A 404.html redirect trick works for people, but **search engines treat the page as a 404** and will not index it; M-G's whole reason (more students from search) fails for any page served that way. Only true static files at those paths count: `sounds/ee/index.html` prerendered. So the plan must choose: prerender 101 real files, keep the app on hash.
- **Recommended:** keep `#/play...` exactly as is; make content pages real prerendered files; each has a button into `./#/play/lesson/Lx.xx`. Do not move the app.
- What breaks if the app moved to real URLs: installed PWAs have `start_url: "./#/play"` and `scope: "./"` in the manifest. Saved WhatsApp links like `.../sound-garden/#/play/lesson/L2.04` would still load `/` and the router would have to read the old hash, so the hash must stay supported forever. The SW's navigate fallback is `./index.html`; a `/sounds/ee/` navigation offline would return the app shell, not the page. Cached copies under `sg-v1` of old routes persist until the SW activates.
- Prerendered pages also need Vite multi-page input (the config already has `sprig-demo.html` as a second input, so the pattern exists), a sitemap that lists them, and the size gate must exclude them.

---

## 6. Read-aloud on old Android Chrome and the WhatsApp browser

The plan says "mic denied leaves every screen usable" only in the M-E exit test. The design does not describe the flow. What is missing:

1. **Permission flow**: a pre-prompt screen ("Sprig would like to hear you") before the browser prompt, because on Chrome a "Block" on the first prompt is remembered and cannot be asked again by the page. Need the second state: "mic blocked: here is how to turn it on" plus a permanent "I'll say it without recording" path.
2. **No mic device** (`NotFoundError` from `getUserMedia`), **no `MediaRecorder`** (old WebViews), **insecure context**: feature-detect `navigator.mediaDevices?.getUserMedia` and `window.MediaRecorder`; hide the button, do not show an error.
3. **Format**: Chrome records `audio/webm;codecs=opus`; Safari and some older WebViews record `audio/mp4` or nothing. Use `MediaRecorder.isTypeSupported` and play back through an `Audio` element with a blob URL. The plan says "in memory only": revoke blob URLs on screen leave or memory grows on 2 GB phones.
4. **WhatsApp in-app browser**: on Android it is a WebView/Custom Tab and **often does not grant microphone** (the host app must answer the permission request) and has no service worker or install prompt in some versions. M-G drives traffic from WhatsApp links, so a large share of first visitors will open the site there. The plan treats this as a footnote. Needed: detect the in-app browser (user agent `WhatsApp`, `FBAN`, etc.), skip "my turn" with no scary error, and show "open in Chrome" with a copy-link button. The repo has an `in-app-browser-whatsapp` skill; the plan does not reference it.
5. **Audio ducking**: recording while the lesson plays teacher audio gives echo; stop all audio before `start()`, and wait for it to finish.
6. **Autoplay/gesture**: the compare step (teacher, then child's take) must chain inside one user gesture or Android Chrome will block the second `play()`.
7. **Test devices**: the plan names none. Android 7-9 and Chrome 80-90 are the realistic low end.
8. **Witness (S7-S10)** is gated on WASM: old Chrome without WASM SIMD or with 2 GB RAM will crash tabs; spike S7's "under 400 MB" needs a way to measure on the phone (Chrome remote debugging over USB), which is not stated.

---

## 7. The build-time story pipeline

**Is the sound-level checker specified well enough to build?** No. What is missing:

- **Which sound is "taught"?** The checker needs, per lesson sitting, the set of (grapheme, sound) pairs taught so far. `check_decodable.py` has the grapheme set (`seen`) but nothing for sounds. Where do (letter, sound) pairs come from? Not from `lexicon_full` (it covers words, not teaching order). The plan needs a table `taught_pairs[lesson]`, built from `gpc.json` + `levels/L*.json` `g2p` + each sitting's `new`. That table does not exist.
- **Lookup coverage**: any word not in `lexicon_full` is "rejected" (the plan says unknown words rejected). With 1,333 of this site's words already outside it, **most of the useful content words a story writer will want ("bap", "bawrg", "basil") are rejected**. The plan needs a CMUdict fallback for aligning new words (the plan says "own checker + CMUdict" in the table but the pipeline step says `lexicon_full`). Pick one; add an aligner (CMUdict phonemes to grapheme spans) which is a real piece of software, not a one-line step.
- **Stress and schwa**: "a" aligns to AH here (schwa) in unstressed syllables. Is `a>AH` a taught pair at L1? The L1 course teaches /æ/. The checker will reject "a cat" (article "a" is schwa) unless "a", "the", "to" are declared heart words. The cap "max 2 heart words per text" is already tight for sentences with "the" and "a".
- **Heart words**: the checker as written exempts them from `kind` in lexicon. Define the heart list per lesson (taught whole) and forbid a heart word before its lesson. The existing script treats `heart` and `syllable` as exempt everywhere; M-D must not copy that.
- **Variants** (`variants: ['EY']` in the lexicon): a word can have several valid pronunciations. Decide: accept if any alignment is decodable, or the first. For children's reading, accept only the course's.
- **Multi-syllable words, silent letters, doubled consonants, `ce`/`wr`/`ough`**: the current grapheme check has hand-written rules (`ok_cluster`). A sound-level check must handle `c->s`, `ck->k`, `ff->f` the same way. The 17 baseline entries are exactly these cases.
- **Known-leak proof** (S3): "mother, put, holding" must be caught: `put` (u->UH, not the taught /ʌ/) needs the pair `u>UH`, which the course does not teach at L1; `holding` needs `o>OW`, `ld`; `mother` needs `o>AH`, `th>DH`. That works if taught pairs are exact. But the false-reject side ("0 new false rejects on 111 stories") has no data to test (row 8). Use the 3,000 real words: build the list of words the owner labels decodable at L1/L2 (he reads it; about 40 minutes).
- **Where a human is still needed**: (1) the owner or a teacher reads 20% of stories for sense and hidden leaks (in plan); (2) **someone must confirm the taught-pair table** (a teacher check); (3) **spelling of made-up words and their audio** (a person listens; machine QA is only a pre-filter); (4) **cast names and cultural fit** (names allowed outside the fixed cast, faith content and honorifics file); (5) **pictures** (human pick from 4); (6) **ElevenLabs terms** check (a person reads the terms); (7) Urdu review by a native speaker. The plan covers 1, 3 (partly), 5, 6, 7; it misses 2 and 4 as human steps.

---

## 8. Hidden dependencies and ordering mistakes

1. **M-D needs M-B's lexicon-to-skills mapping**, but also its own sound-level checker, which needs the taught-pair table and a full aligner. The plan lists the checker under M-D and the `lexicon_gpc` under M-B, built twice. Build the shared "skills of a word" module once, first, and make it the exit of a new milestone **M-A2 (sound data)**. M-B and M-D both depend on it.
2. **S3 (checker proof) is scheduled "none needed" but is a hard dependency of M-B's `skills` field**, not only M-D's. If the aligner is wrong, M-B writes wrong skills into the user's phone, and old events cannot be corrected without the raw words. Store the raw word in each event (already there as `item`) and keep a `schema` version; recompute `skills` on read, do not freeze.
3. **S0 (phone baseline) needs the owner's phone and is first, but M-A's exit does not need it.** The plan lists the test phone as needed before "M-A done". If the owner cannot name the phone, M-A stalls on a non-code item. Move the phone to "before M-B done" and let M-A close without it.
4. **M-C (placement) before M-D is a mistake.** Placement marks lessons "placed" and drives the next-day queue. It depends on M-B's retrieval and on the cap rule. It is also the least-justified feature (opt-in, tap-based, over-places guessers). Move it after M-D or M-F.
5. **M-F (grown-up view) can be built with M-B alone** and gives the owner the first thing he can actually read about his own child, which makes the playtests useful. Move a thin M-F (counts only) right after M-B. The full M-F can stay later.
6. **M-E "my turn"** has no dependency on M-B/M-C/M-D except the self-mark event. It could be built early and in parallel. The witness part stays last.
7. **M-G "pattern pages"** (101 pages, each with a decodable story) hard-depends on the M-D pipeline, but M-G also lists "real URLs" and "install prompt" which do not. Split M-G: **M-G1** (share card, og tags, install prompt, WhatsApp-browser handling) can ship in M-A/M-B time; **M-G2** (101 pattern pages) waits for M-D.
8. **WhatsApp in-app browser handling** should be in M-A or M-B (it affects first visits today), not M-G.
9. The playtest gate says "3 sessions on 3 different days" for M-B, but the next-day check ships in M-B itself. First playtest day 1 cannot test it; plan three days so the check runs on days 2 and 3.
10. **Voice budget** is owed before the M-D content run but story text can only be voiced once the checker passes and the human spot-read is done. Say that voice spend happens after step 5, not before.
11. **Decision "Kokoro for new content needs a blind listen"**: S5 is a spike that needs 20 minutes of the owner's time, but nothing in M-D blocks on S5 if River is the answer. Fine; just mark S5 as optional.

---

## 9. The CI failure the plan could not explain

What I looked at: `.github/workflows/ci.yml` and the failed run `38883111085` (2026-10-16, master). Run steps: setup, `npm ci`, `npm run build`, `size_budget.mjs`, `check_decodable.py`, `check_finch.py` all pass. **The first red step is `python3 tools/engine-compat/tools/check_ph_keys.py`, after 16 seconds.** `check_practice_links.py` and `vitest` are skipped after it.

The failing log lines are not available (`gh run view --log-failed` returns nothing), but the step name is enough to find the likely cause:

- The very first import line of `check_ph_keys.py` is `import engine_compat`. `tools/engine-compat/tools/engine_compat.py` starts with `from playwright.sync_api import Page`.
- `ci.yml` installs Node and Python 3.12 and runs `npm ci`, but **never runs `pip install playwright`** (and there is no requirements file in the repo). On a fresh `ubuntu-latest` runner, `import engine_compat` raises `ModuleNotFoundError: No module named 'playwright'`, exit code 1 in about a second.
- On the owner's machine Playwright is installed at `~/.local/lib/python3.12/site-packages/playwright`, which is why the same command passes locally (I ran it: `112 v2 keys checked; OK`).
- `check_practice_links.py` has the same first import, so it would fail next.
- The date fits: the red began 2026-10-16 with the commit that added the checker to CI. The earlier red run on 2026-10-14 should be checked for the same step.

So: the cause is an undeclared test dependency, not "CI environment differs" in some vague way. The cheapest ways out (not for me to do): install `playwright` in the workflow for these two scripts (and note it does not need browsers for the check), or stop the two checkers importing `engine_compat` (neither drives a browser). The plan also treats the 2026-11-28 `port-sound-out` red run as stale; it fails in 18 s, which matches the same early-exit pattern, so it is probably the same fault. The exit test "3 pushes in a row" should name the step that has to pass.

Other CI notes: Node 20 is deprecated on the runner (annotation); the workflow has no `fail-fast` issue; the `pages` workflow deploys on every push to master even when `ci` is red, so a broken audio/key gate can ship.

---

## 10. The ten corrections, ranked

1. **Fix the data foundation before M-B:** add a first milestone that builds a "skills of a word" module with a documented map between Arpabet, `gpc.json` ids, `options.json` `p` codes and the skill ids used in events, and covers the 1,333 words that are not in `lexicon_full` and the 563 words that have no `align` (made-up and course-ipa).
2. **State the real cause of the CI failure** (`engine_compat` imports Playwright, CI never installs it, so `check_ph_keys.py` and `check_practice_links.py` die at import) and make the M-A exit test name those steps.
3. **Write the IndexedDB v2 migration properly:** branch `onupgradeneeded` on `oldVersion`, add `onblocked` and `onversionchange`, backfill skills from `progress.sittings` and `cards` for existing children, and add a fixture-based migration test as an M-B exit.
4. **Drop the "404.html redirect" option** for real URLs (it serves HTTP 404 and will not be indexed); keep the app on `#/play` and prerender real files for the content pages only, with a test that every page at every depth loads its own assets under `/sound-garden/`.
5. **Specify the sound-level checker:** the taught-pair table per sitting, which alias variants count, heart-word lists per lesson, schwa handling for "a/the", and a CMUdict fallback for words outside `lexicon_full`.
6. **Replace the S3 proof data:** the "111 stories" do not exist; use an owner-labelled word list plus injected leaks (`mother`, `put`, `holding`) and say where the 17 baselined entries come from.
7. **Add the missing event and skill fields** the grown-up view and helper rules need: `confusedWith`, position, dated confusions, `learnedDay` plus retrieval-passed day, prior version, an `id` rule and indexes; say which numbers come from `events` (this week, last 7 days) and which from `skills` (lifetime).
8. **Add a "#/play" first-load gate** next to `size_budget.mjs` (which only measures the landing page, limit 300 KB) and fix the service worker for stories, hints, placement and lexicon files (cache rules, versioned names, prefetch) before M-D ships any of them.
9. **Spell out read-aloud failure paths:** pre-prompt and blocked state, no mic and no `MediaRecorder`, supported format check, blob revoke, one-gesture playback chain, and detect the WhatsApp in-app browser with an "open in Chrome" fallback, moving that detection into M-A/M-B.
10. **Reorder and split milestones:** thin grown-up view right after M-B, placement (M-C) after the helper engine, "my turn" can run in parallel, split M-G into share/install/WhatsApp (early) and the 101 pattern pages (after M-D); fix the cap conflict with L1.09, L1.11 and L1.12 which each teach 3 or 4 new sounds, and correct the "42 orphan files" item (they are untracked, not in the repo).
