# Round 2 build critic: PLAN-v2 against the real repo

Date: 2026-11-30. I read PLAN-v2 and checked it against `sound-garden` (master, e3cc05e) and `sound-out`. I changed nothing. I did not read PLAN-v1 or any critic-r1 file. "Checked" means I ran a script or read the file. "Memory" means I did not verify it.

Verdict: **NOT YET.** M1 can start after one split and a few fixes. M2 onward has wrong facts and missing hook points that will send a builder the wrong way. The blocking list is in section 9.

---

## 1. Claims checked, one by one

| Plan says | What I found | Verdict |
|---|---|---|
| 111 story texts sit under `read.A` / `read.B` | True. L1: 23 texts in `engine/content/lessons/L1.*.json` (12 lessons; L1.02 has an A text of 3 words and an empty B). L2 to L4: 26, 34, 28 in `levels/L2-4.json`. Total 111. The same L2 to L4 data is also copied into `lessons/L2.*.json` to `L4.*.json` (identical), so a script that reads both folders counts 199. | True, with a trap. Say which folder is the source. |
| 7,416 words; average 65; max 134 | Real: **7,820 words**, average 70 per text, max **145**. 55 texts have a different adult text (true). | Wrong numbers. Harmless, but `facts.py --check` would fail on day one. |
| "L1.02" is a story | The L1.02 A text is 3 words long. | Not a story. Exclude from the helper's story step. |
| 36 open questions, "3 per story" | 36 strings, but they sit **per lesson** (12 lessons x 3), not per story. They are `read.questions`. L2 to L4 have no `questions` key at all. | Count right, wording wrong. |
| L2 to L4 questions "exist only in the course markdown" | The markdown is not in sound-garden or sound-out. It is in a third repo: `~/Documents/free_work/english-reading-course/course/level-2/lessons/`. | Plan never names the repo. A builder will search and fail. |
| Of 1,252 option targets, 6 missing from `lexicon_full`; 2,256 foils, 1,327 missing; 579 without alignment | All three numbers are right, against `sound-out/content/lexicon_full.json`. | True, but the wrong lexicon (see section 3). |
| `lexicon_full.json` is a data source for the build script | It lives only in sound-out (1.17 MB). Sound Garden has `engine/content/lexicon.json` (279 words) plus L2 to L4 lexicons (2,106 words together). CI has no sound-out checkout. | Plan must say "copy it in" or "env var path". |
| `screens/spell.js` has a tile tray reusable for "build the word" | `spellWord(ctx, w, known)` exists and works from a tray. But it needs a `ctx` object (stage, instruct, record), needs `entry(w)` (a word in the app lexicon with its graphemes `g`), and checks **exact grapheme order**, not "any legal word". Made-up words and 1,634 of the 2,256 foils have no `entry`. | Reusable for lexicon words only. The guess-rate formula in 4.1 is wrong (section 3). |
| About 440 KB gzip first load of `#/play` | I summed every file `#/play` loads from `dist/` (entry, engine, play, app main, content chunk, sprig, art, hero-art, motion, native, all four CSS files): **499 KB gzip**. With the two Andika fonts and the landing fonts it is about 560 to 600 KB. 440 is only the two big JS files. The `dist/` is from 14 Oct, so rebuild first. | Understated by 13 to 35%. The "today + 10%" gate must be measured on a fresh master build with a stated file list. |
| A wrong pick turns red and shakes today | True. `.opt.wrong` has `--oops-tint` background, `--oops` (#C2432F) ring, a dark `#8E2F1F` edge and a 0.3 s shake. `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops` also use the oops colours (no shake). In calm mode the shake is already removed. | True. M1 names only one selector. |
| Lessons that teach 3 or more new sounds | By letter: L1.02 (s, a, t) 3, L1.03 3, L1.06 3 (c, k, ck), L1.09 3, L1.11 3, L1.12 4. Matches the plan. **But `appSittings` already splits every one of these into one sitting per new letter** ("one new sound per sitting" is written in each lesson's `newToday`). | The table is right; the framing is wrong (section 3, new-sound rule). |
| `db.js` creates all stores with no version branch | True. Version 1, no `oldVersion`, no `onblocked`, no `onversionchange`. | True. |
| Cards hold `box`, `wrongRun`, `due`; foil type only in memory trace | True (`scheduler.js`, `audio.js` `mark`). | True. |
| Blend has an "I'll listen" helper recording `mode: 'helper'` | True (`screens/blend.js` lines 47 to 56, setting `helperMode` in `privacy.js`). | True. |
| CI fails first at `check_ph_keys.py` because Playwright is not installed | Confirmed from `gh run view`: the step that fails is `check_ph_keys.py`; later steps are skipped. I simulated a missing `playwright` module and `engine_compat.py` raises on import. The check itself passes locally (112 keys OK). Every master CI run since 14 Oct has failed (6 of 6 I listed). | Cause is now confirmed, not "likely". Say so. |
| SW cache name hard-coded `sg-v1`; "no rule for story JSON" | True for the name. But stories are **already inside the 1.79 MB content chunk** (355 KB gzip), which the install step precaches through `asset-manifest.json`. A story works offline today. | The `public/stories/` file and offline exit test 6 are not needed (section 5). |
| 111 texts can use "Read to me ... each word lit as it plays" | Audio is sentence clips (`read:Lx.xx:A:n`, 476 clips). **L3 has one clip per whole text** (34 clips for 34 texts). No word timings exist anywhere. 39 story words (contractions, possessives, names, "Mr", "Dr") have no `w:` clip. | Cannot be built as written (section 7). |
| "Alien words" need one new River line | The line already exists: `ui:alienWord` "This is an alien word. Sound it out." and the tag "alien word" are in `gate.js` and `teacher_lines.json`. | Drop the new line from M2. |
| Letter pick from 4 gives guess 0.25 | `foilsFor(letter, known, 2)` gives **2 foils, so 3 cards**; in the first lessons `known` is empty, so only s and a are available as foils: 2 cards. Guess is 0.33, and 0.5 early on. | Wrong. |

Other things the plan names that I checked: `engine/app/src/screens/warm.js` exists but it only holds `warmLetter` (a letter flash). The warm-up *step* lives in `session.js` lines 125 to 129 and gates at most one word. `data-say` on Home buttons: true. `engine/app/src/onboarding.js` has the "Who is reading?" cards: true. `src/art/art.js`: true. `docs/` folder (for `docs/test-phone.md`, `docs/devices.md`): does not exist yet, trivial. Pages is live at `https://orenda-project.github.io/sound-garden/` (queried with `gh api`); the plan never writes that URL, but M1 needs it for `og:url` and canonical.

---

## 2. Milestone exit tests: can a script or a person get pass/fail?

| M | Exit test as written | Problem | Rewrite |
|---|---|---|---|
| M1.1 | `gh run list ... 3 successes` | Needs 3 pushes. Fine, but also needs the "pages after ci" wiring defined. | Keep. Add: `pages.yml` uses `workflow_run` on ci success (or one workflow with `needs`). Test: push a commit that breaks a check and confirm no Pages deploy runs. |
| M1.2 | `facts.py --check` exits 0, exit 1 when a wrong number is planted | OK, but `facts.py` has no list of which numbers and which files. | Specify: facts = sounds 43, levels 7, lessons 108 (62 with feedback, 46 practice), stories 111, words 7,820, clips 9,105. Files = README, TODO, `index.html` meta, `landing.js`. Test: plant "109 lessons" in README, expect exit 1 naming the line. |
| M1.3 | `grep "108 lessons" ... zero lines without "practice" in the same sentence` | grep cannot test "same sentence". | Replace with `facts.py --check` covering it. Delete this line. |
| M1.4 | og:image 200, under 300 KB, 1200x630, then owner sends it in WhatsApp | The image part is scriptable (curl + `file`). WhatsApp caches previews, so a repeat check can lie. | Script: fetch the live HTML, read og tags, assert `og:image` and `og:url` are absolute `https://orenda-project.github.io/sound-garden/...`, assert image 1200x630 and under 300 KB. Person check once on a number WhatsApp has not seen the link on. |
| M1.5 | Driver with WhatsApp user agent shows bar | Tests the fake. Real in-app Android browsers use a WebView user agent (contains `; wv)`), not the word "WhatsApp" [memory, unverified]. | Driver tests three agents: Chrome (no bar), a `; wv)` WebView agent (bar), a `FBAN` agent (bar). Person check on one real phone from a real WhatsApp message. |
| M1.6 | Older child creates Track B, no mascot | OK. | Keep. Add: no avatar step is shown. |
| M1.7 | `check_words.py` passes | The words are inline in 100+ JS files; there is no UI string list. The grown-up guide itself says `Do not say "wrong"` and the JS comments use "grapheme", "pseudo", "foil". It would fail on day one or scan nothing. | Define the scan: strings in `*_lines.json`, `guide.json`, and visible text found by a Playwright walk of 12 named screens. Allow-list the guide's quoted advice. |
| M1 (missing) | Nothing tests the grey fade with no shake, the L5 to L7 label, the SW change, the size gate, the stale notes | Four of the M1 items have no test at all. | Add: driver clicks a wrong card; assert `animation-name: none`, background grey, no oops colour. Driver opens L5.01; assert the text "Not checked by the app". Assert `sw.js` caches (section 5). `size_budget.mjs` prints both targets and fails when planted over. |
| M2a | 100% of 1,252 targets aligned; 98% of 2,256 foils; 100 hand-checked words with 0 wrong; `c`, `k`, `ck` map to `k` | Foil target is not needed (section 3). Hand check of 100 words has no named checker. | Replace with: every target and every story word has a skill list; every skill id in the list exists in `skills.json`; 30 words listed in the plan with the expected ids, test compares exactly. |
| M2b.1 | Driver counts events equal to judged answers "counted by the driver itself" | The driver cannot see what is judged unless the app exposes a counter. | Expose `window.__engine.trace` entries `gate-answer`, `spell-word`, `warm-pick` (they already exist) and compare to rows in `events`. Define "judged" as one event per tap, retries included. |
| M2b.2 | Migration test with "byte-equal" | IndexedDB objects are not bytes. | "Deep-equal as JSON after structured-clone read". Seed with a fixture file `tests/fixtures/db-v1.json` loaded through a script that opens version 1 first. |
| M2b.3 | Two tabs show the close-other-tab screen | OK, scriptable with two Playwright pages. | Keep. Add: old-build tab (v1 code) open while v2 opens; the old tab must not corrupt data. |
| M2b.4 | Clock-mocked day tests | Day is UTC today (`session.js` line 165, `toISOString`). The plan never says which clock. | Add: a test at 23:30 and 00:30 in Pakistan time (UTC+5) proving "day" follows the phone's local date. |
| M2b.5 | 10,000 events, median write under 10 ms on the named phone | Phone not named. | Keep, but mark "blocked on `docs/test-phone.md`" and give a laptop fallback number (2 ms) so CI can run it. |
| M2b.6 | Owner notes yes/no on days 2 and 3 | Person check. Fine. | Give him a one-line form in `docs/`. |
| M3 | 10 fixtures match database; every label has spoken version; contrast 4.5:1 | Scriptable if the fixtures and the label list are files. | Keep. Name `tests/fixtures/children/*.json`. |
| M4.2 | 222 questions each with an answer in its story | Scriptable. | Keep. |
| M4.4 | 10 of 10 fixtures get the a/i pair | Scriptable. | Keep. |
| M4.6 | Story opens offline, never opened before | Already true today (the content chunk is precached). Passes with no work. | Replace with: offline, cold, open a story from each of L1 to L4; plus the new `word_skills` chunk loads offline. |
| M4.7 | Child finishes one helper round with no help (yes/no) | Person check. Fine. | Keep. |
| M5.1 | Chromium fake media; no blob in IDB / Cache / network | Good. Fake media does not test old Chrome behaviours (section 6). | Keep, add the real-phone row. |
| M5.3, M5.4 | Listener completes 10 words; 7 of 10 agreement "reported, not a gate" | A test that cannot fail. | Fine as a report; remove it from "exit". |
| M5.5 | Screenshot after each turn type | A screenshot is not a pass/fail. | Assert in the DOM: a `.leaf` node added, letters lit class present, no `.wrong` animation. |
| M6 | 45 children, switch under 2 s, PDF page count 1, 3-word check under 20 s | "Under 20 s" for a person-paced check is a driver time, not real. | Keep as a driver floor, add a real timed run by a teacher. PDF page count 1 is scriptable (print CSS). |
| M7 | Bank has 8 real + 8 alien per tier; 20 profiles place right; random guesser no higher than L1.05 in 50 seeds | Good. | Keep. Define "place correctly" by a table, not a feeling. |
| M8 | 10 fixtures; PDF 1 page; banned words; owner marks lines | Fine. | Keep. |
| M9 | Every thin sound has 2 stories passing checker + human read | Fine. | Keep. |
| M10 | 0 failed requests at every depth | Good, scriptable. | Keep. Add: SW does not serve the landing page for an uncached pattern page when offline. |

---

## 3. The weakness record

**Data shape: is it enough to compute what the grown-up view, helper and Listen-with-me promise?**

Mostly yes, with these gaps:

1. **No hook exists that has the data.** The one place every answer passes is `ctx.record(item, kind, r)` in `session.js` line 103. `r` is `{judged, correct, mode}`. `gate()` returns `{judged, correct, attempts}`: it throws away which card was picked (`res.cell`, `res.w`). The pick is in `mark('gate-answer')` only. There are 16 call sites of `ctx.record` plus 3 screens (`warm.js`, `spell.js`, `blend.js`) that call it with their own shapes. The plan's event needs `pick`, `tested`, `first`, `rt`, retries. Retries are never passed to `record` (it is called once per item with the first-try result). So "one event per judged answer, retries included" needs a second hook inside `gate.js` and `spell.js`, not only a change to `record`. The plan names neither.
2. **Foil positions are inconsistent.** Foil `cell` values are `onset`, `vowel`, `onset+vowel`, `final`, `coda`, `onset+final`, `final+vowel`, `onset+coda`, `vowel+coda`, and `chain` (582 foils, no position at all). `final` and `coda` both exist. The plan's `pos: "mid"` has no source. Compute position by comparing the target's `p` list with the foil's `p` list (both are in `options.json`), not from `cell`.
3. **The guess-rate rule is computable, but not as written.** Real option shapes: 831 items are a true 2x2 (onset, vowel, onset+vowel), 291 are two "chain" foils (3 options), 122 are (final, onset, onset+final), and about 40 are odd (two foils changing the same place, and so on). The rule that works for all of them: for the sound at position P, guess = 1 / (1 + number of foils that match the target everywhere except P). That gives 0.5 for a 2x2, 0.5 for most chains, 0.33 when two foils change the same place, and "no evidence" when no foil changes P. The plan's text ("a 3-option chain: 0.5") is only right for some chains. Write the formula, not examples.
4. **Tiles guess rate is wrong.** The plan says 1 / (tile orders that make a legal word). The code accepts only the exact grapheme order (`slots.every((x,i) => x.dataset.g === e.g[i])`), and nothing checks for legal words. Guess = 1 / (n! / (n-k)!) for k slots and n tiles (3 slots, 5 tiles: 1/60 = 0.017). That is computable, needs no dictionary. Also the tray gives 2 extra tiles drawn from `known`, so n can be 3 in lesson 1 (guess 1/6 for a 3-letter word with no extras): the "about 0.02" is only true later.
5. **Letter pick guess is 0.33 or 0.5, not 0.25** (above).
6. **`taught` items for "yesterday's new items"** have no source. Sittings list new letters only (`appSittings.A[].new`). A word taught yesterday has no flag. Define "new items" as the cards first created yesterday (the cards table has no created date either: add `born`).
7. **"Heard" events for whole texts.** Each wrong word needs `word_skills` for that word. 1,274 of 1,313 story words are in the app lexicon with `g` and `p`; the other 39 have neither skills nor a clip. Spec what happens (not counted, not playable).
8. **Skills recomputed on read from `item` + current `word_skills.json`** is good. But the cost is a read of up to 20,000 events on the grown-up page on a weak phone; say it uses the `[pid, day]` index and a cap.

**M2a is the wrong size and uses the wrong base.** The app already carries each word's graphemes `g` and sound ids `p` in its own lexicon: **100% of the 1,252 option targets, 1,274 of 1,313 story words** (2,106 words in all). Tap evidence needs the skill of the **target** at the changed position, never the foil's spelling. A foil only needs its sound list (it has one, in `options.json`) to say `confusedWith: "ae|ih"`. So "98% of 2,256 foils aligned" and a greedy aligner against CMUdict are not needed for M2b. The only aligner work worth keeping is for made-up words that appear as **targets or in Listen-with-me**, and those are already in the app lexicon. This removes about a session of work and the riskiest gate in M2a. Keep the vocabulary table (`gpc.json` ids, `options` lower-case Arpabet, IPA) because it is still needed to turn a foil's sound into a name.

**Is the database upgrade safe for existing children?** The steps are mostly right. Gaps:

- **No rollback.** Once any child opens version 2, the old code (`indexedDB.open(NAME, 1)`) throws `VersionError` for every later open. If M2b has a bug and is reverted, every upgraded child's app is dead (blank). The plan needs: ship M2b with a kill switch that stops *writing events* but never lowers the version, and a rule "M2b is never rolled back by revert".
- **Old tab, new tab.** The deployed v1 code has no `onversionchange`. An installed PWA with an old tab open blocks the upgrade. The plan handles the new side (`onblocked`); say what the old side shows (nothing: it cannot be changed). Test it.
- **Reload on `onversionchange`** can happen in the middle of a sitting and lose it. Say: if a sitting is running, show a message and wait.
- **Writes must never block a lesson.** If IndexedDB is unavailable (private mode, some old WebViews), events go to memory and are dropped. Say so.
- **Compound index `[pid, day]`** needs Chrome 58 or later. Fine for most phones, but list it.
- Backfill reads `progress.sittings` keys like `L1.05:A:B` and the `new` list from content: workable, but `sittings` records exist only for sittings the child passed, so `taughtDay` comes from `rec.at` (a timestamp, UTC). Say that.

**Day boundary.** `session.js` computes `today` as the UTC date. Pakistan is UTC+5, so a child playing at 4 a.m. local gets yesterday's date, and the "next day" rule can fire the same evening at 5 a.m. next morning. Define `day` as the phone's local date, and fix `prog.days` the same way (or the "days practised" counter moves).

**New-sound rule, "replaces 2 per day".** There is no 2-per-day rule in the code today (I searched `path.js`, `session.js`, `home.js`). And every lesson is already one sitting per new letter. So the real fix is trivial: "after 2 sittings that have a new sound today, the next such sitting opens tomorrow", counted in `path.js` `states()`. The plan's long lesson-level table, "a started lesson may finish", and owner question 4 describe a problem the data does not have. The only real question is whether `k` and `ck` after `c` count as new (they are new letters to read). Ask that, not question 4. Also: this is pacing, not weakness record, so it should not sit in M2b (see section 7).

---

## 4. The milestone a builder would start tomorrow: M1

M1 has 15 items. It is too big to be one unit and it is under-specified. Questions a builder must ask before starting:

1. **Which base?** Master has 5 other local branches (`port-sound-out` is already merged, `wip/m2` is 29 behind, `brag-video`, `scrub-names`, a worktree). Which are dead?
2. **CI:** install Playwright for Python, or remove the `engine_compat` import? (The cause is confirmed; the choice is not made.) Which Node? Vite 8 needs 20.19 or 22.12+; "off 20" must say 22. Both `ci.yml` and `pages.yml` pin 20.
3. **"Pages deploys only after ci passes"**: `pages.yml` is its own workflow triggered by push. Do you want `workflow_run`, or merge both into one file? Either works; the plan must choose.
4. **Which numbers does `facts.py` own**, in which files, in what format? (Section 2.)
5. **Which stale notes?** `audio_needed_l5_7.json` sits in `engine/content` and other tools may read it. Is deleting it safe? Which TODO lines are stale?
6. **What does "leave git alone" mean for the 44 untracked `.ogg` files** (git status shows 45 untracked paths including `.claude/` and `plan/`)? Commit them, ignore them, or leave them?
7. **Wrong-pick style:** which selectors (`.opt.wrong`, `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops`, Track B text)? What grey and contrast? `style.css` line 312 also paints the third answer card's play button in the oops colour permanently; does that change? Is the existing `teacher.wrong` voice line kept?
8. **L5 to L7 label:** exact wording per track, where it shows (lesson list, sitting start, landing), and does it need a spoken clip (Track A children do not read)? A new River line needs budget approval.
9. **WhatsApp bar:** user-agent tokens (section 6), text, spoken or not, where it shows (landing and `#/play`?), can it be dismissed and does it come back?
10. **Older child card:** what does it do that the existing "grown-up" card does not? Track B already skips the avatar step. Does the third card need art? Name shown ("Child 1" or "Grown-up 1")? The B onboarding text talks to an adult.
11. **`og:image` art:** who makes the 1200x630 picture (no new art is allowed elsewhere), and where does it live (`public/og.png` plus an absolute URL)? **`robots.txt` and `sitemap.xml`:** on a project site both sit under `/sound-garden/`, and crawlers only read `robots.txt` at the domain root (`orenda-project.github.io/robots.txt`, which Sound Garden does not control). So `robots.txt` does nothing here [memory]. Sitemap helps only if Search Console is verified, and that is an Orenda-Project org site: who verifies?
12. **Size gate:** "second target for `#/play`": which files count (my 499 KB list), with or without fonts, baseline stored where? Today's number must be re-measured on current master.
13. **Service worker:** the cache change as written breaks things (section 5). The builder must choose a design, not follow the text.
14. **`check_words.py` scope** (section 2).
15. **Overlay trap:** nothing in M1 says it, but `engine-overlay/*.js` (main, home, garden-scene, garden-art, buddy, hatch, fx, sprig-face, garden.css) is copied over `engine/app/src/` by `tools/sync_engine.py`. A builder who edits `engine/app/src/home.js` loses the change at the next sync. The plan says "forked, no sync promise" but does not retire the script. Decide: delete `sync_engine.py` and its `--source` content pull (which also overwrites `engine/content/*.json` that M4 will edit), or edit overlay files only.

M1 needs a split (section 7).

---

## 5. Size and offline, per milestone

First-load baseline for `#/play` today: 499 KB gzip code and CSS, about 560 to 600 KB with fonts, before one audio byte. The content chunk is 1.79 MB raw (355 KB gzip) and holds every lesson, level, lexicon and options file for L1 to L4; it parses on the main thread of a weak phone. The page has 77 MB of audio (7,909 files in `dist/audio`) cached as played, plus a small prefetch.

| M | Adds to first load | Adds to offline cache | Risk |
|---|---|---|---|
| M1 | about 1 KB (`inapp.js`) | `og.png` is not cached (not in the SW pattern), fine | The SW change below |
| M2 | **0 if** `word_skills.json` and `skills.json` are a **separate** dynamic chunk (if imported statically like the other JSON they land in the 355 KB chunk). 25 to 60 KB gzip | The manifest lists dynamic chunks, so they are precached. First fetch happens mid-lesson, so prefetch on idle | Must not use a static `import` |
| M3 | 10 KB lazy | about 15 clips, under 200 KB | Prefetch list |
| M4 | questions, cue lines and index add about 40 to 60 KB to the content chunk, plus about 330 clips (222 questions, 51 cues, about 40 made-up words), 1 to 4 MB | Adding them to the "core clips" prefetch costs a weak-data child a few extra MB at once | Make question clips per level, on demand |
| M5 | 3 to 5 KB | none; take is memory only | New art: "Sprig with a hand to its ear" does not exist |
| M6 | 5 to 10 KB | none | Print CSS only; no PDF library |
| M7 | 20 to 40 KB item bank | small | Bank source is the course markdown |
| M8 | 5 to 10 KB plus a local QR encoder | small | |
| M9 | stories JSON small | about 12 to 30 stories, 20 to 50 clips, 20 to 40 pictures at 10 to 15 KB | |
| M10 | 0 | pages are not precached | Offline: the SW falls back to `./index.html` for any navigation it cannot find (the landing page), so an uncached pattern page offline shows the wrong page |

**Things that break the service worker or the Pages base path:**

1. **Audio lives in the same cache as the code.** `sw.js` puts played and prefetched audio into cache `V`. The plan's "cache name from a build id, old caches deleted on activate" wipes **all cached audio at every deploy** (up to 77 MB). A child on weak data re-downloads everything after every release. Split into two caches: `sg-code-<build>` (versioned, deleted) and `sg-media-1` (never deleted by a deploy).
2. **Deleting the old code cache while a page is open** (the SW does `skipWaiting` and `clients.claim`): a lesson chunk the page has not yet loaded (for example `L6.04-xxxx.js`) was fetched under the old hash. The new server no longer has it and the old cache is gone, so a lazy import fails mid-session. Today the cache is never emptied so this does not happen. Keep the previous build's cache until the next launch.
3. **Network-first with no timeout.** Pages and app code are fetched network-first. On 2G a stalled request holds the page for a long time even though a cached copy exists. Race the network against a 3 to 4 second timeout, then use the cache. This is the weak-data case the site is for.
4. **Precache errors are swallowed.** Each asset is added with `.catch(() => {})`, so one failure silently leaves the app half-cached. There is a `tools/check_offline.py`; run it in CI against the built `dist/`.
5. **Pages base path.** `base: './'` and `start_url: ./#/play` are fine for hash routing. Absolute `og:image`/`og:url` are needed (relative values are not accepted by WhatsApp), and they are `https://orenda-project.github.io/sound-garden/...`. M10 pages at depth need relative asset paths per page (Vite handles this with `base './'`, the plan tests it: fine).
6. **The `public/stories/` plan (M4a) duplicates data** already in the cached content chunk. Delete it; add only `stories/index.json` and read it from the content chunk or a lazy chunk.

---

## 6. "My turn" recording on old Android Chrome

The plan covers the right cases at the top level. These are the real gaps:

1. **Error cases.** Only `NotAllowedError` and `NotFoundError` are handled. Real ones: `NotReadableError` (mic busy: a call, another app), `SecurityError` (blocked by the page context), `AbortError`, `OverconstrainedError`. All must fall to "Say it out loud".
2. **A dismissed prompt is not a denial.** Chrome throws `NotAllowedError` when the prompt is dismissed. Treating it as denied turns the mic off for good after one swipe. Check `navigator.permissions.query({name:'microphone'})` first (`prompt` / `granted` / `denied`) and only switch to "Say it out loud" on `denied`.
3. **Stop the tracks.** After recording, call `stream.getTracks().forEach(t => t.stop())`. Otherwise the mic indicator stays on, and on many Android phones playback is routed to call volume or the earpiece (quiet teacher voice). The plan does not say it. It also leaves the recording in a state that conflicts with `audio.js` playback.
4. **Start-up lag clips the first sound.** `MediaRecorder.start()` on a low-end phone can take 200 to 500 ms. Open the stream when the "My turn" screen opens (after the pre-screen), start recording on tap, ignore the first 150 ms of silence, and keep the 4 seconds as a ceiling. Test on the named phone.
5. **Formats.** `audio/webm;codecs=opus` is what Android Chrome produces and plays back through a `blob:` URL. `audio/mp4` is for Safari, not Android; keep the check but it will never fire on the target. Do not look for `ogg`.
6. **Playback must go through `audio.js`.** The app has one `current` audio element and a `halt()` that stops everything (`audio.js` lines 19 to 30). The child's take must use the same slot, or "all lesson audio stops" and the autoplay-blocked handler both break. The plan says "the teacher's word plays, then the child's own take plays in one tap chain": use the same promise chain `play()` returns.
7. **Cleanup.** Revoke the object URL, empty the chunk array, stop tracks, on screen leave (`router.js` has `onLeave`), on `visibilitychange` (phone locks mid-record: `onstop` fires with 0 bytes), and on a call interrupt. The plan only says "revoked when the screen closes".
8. **Storage.** Memory only is right. Say "never `IndexedDB.put` the blob, never `Cache.put`", and the exit test already looks for it. Good.
9. **WhatsApp / in-app browser.** The plan detects the user-agent word "WhatsApp". WhatsApp's link-preview crawler has that word; the in-app Android WebView uses a plain WebView agent with `; wv)` [memory, unverified]. Also Rumi's own skill says in-app browsers buy "a WebView without file share or speech" and that the phone's browser is the main path. Detect `; wv)`, `FBAN`, `FBAV`, `Instagram`, `Line/`, `MicroMessenger`, and also **try the mic and fall back**, since detection is a guess.
10. **Are all the no-mic paths real?** Yes in the sense that "Say it out loud" needs nothing but the teacher clip and two buttons. But "I said it right" is a self-mark with no evidence and the plan correctly refuses to count it. Fine. One gap: the **artifact build** (`vite.artifact.config.js`, sandboxed frame) cannot ask for a mic at all; feature detect there too.

---

## 7. Ordering, dependency mistakes, and splits

**Order mistakes**

1. **The "every turn closes" pass is in M5 but its pieces are cross-cutting.** It touches `gate.js`, `spell.js`, `warm.js`, `blend.js`, `teacher.js`, `celebrate.js`, and needs a new "leaf per turn" art state that does not exist (plants have 5 growth stages per lesson in `garden-scene.js`, not a leaf per turn). It is 6 turn types (the plan lists them). Treat it as its own milestone, and decide first whether art is allowed (the plan says "no new art beyond a head angle").
2. **The new-sound pacing rule is bundled into M2b.** It is a path change (`path.js states()`), independent of the record. Pull it out as M2c, one small unit.
3. **M4 needs data from M2 that only a child can generate** (a sound is "still growing" only after 5 tries on 2 days). Real flowers cannot appear in M4 playtests for at least 2 to 3 days of play. The "gate on every milestone" rule blocks the whole queue on the calendar. Allow building the next milestone against fixtures while the child plays.
4. **The grown-up gate** (`grownup.js`): a two-digit multiplication (13 to 19 times 4 to 9) shown in digits and never spoken. M3 and M5 promise a report and a listener role for "an adult who reads little English", and Listen-with-me is "offered on Home". Is the report or Listen-with-me behind the sum? If yes, the target adult may be locked out; if no, the child can enter the report. The plan never says. Decide before M3.
5. **M7 "placed" state.** `path.js states()` knows only passed sittings. "Placed" sittings need a record shape (for example `{passed:true, placed:true}`), a decision on whether placed letters become `known` for spell foils, and how `taughtDay` is set. Not in the plan.
6. **M4b helper needs a ctx.** The helper, Listen-with-me, placement and classroom flows run outside a sitting. A light `ctx` pattern exists (`practice-hub.js` line 173 builds a small one). The plan should name it so five milestones do not each invent one.
7. **M4a is not a new checker.** `tools/check_decodable.py` already exists, already runs in CI, and checks each blend and spell word against the graphemes taught so far (2,282 words, 62 lessons, 17 known leaks listed in `plan/decodable-known.txt`, 0 new). It does not read stories. The cheap path is to extend it to `read.A/B` text. The plan builds `check_decodable_gpc.py`, a taught-pairs table that needs 30 owner minutes, and a 200-word labelled list that needs 40 owner minutes. Do the extension first; the owner lists are only needed if grapheme-level checking proves too weak. One real leak is confirmed: the L2.01 story says "put" (a heart word taught in L2.06).
8. **Helper step (e) and "Read to me".** Step (e) needs stories where a sound appears 4 or more times; the plan admits 6 thin sounds have none. The screen for "no story for this sound" is not specified. "Read to me with each word lit" needs word timings that do not exist (sentence clips; L3 has one clip per whole text). Build-time options: (a) light one sentence at a time, (b) forced alignment with Whisper at build time (a new job, plus checking), (c) play the existing `w:` word clips one by one (flat, wrong stress). The plan must choose.

**Too big for one unit; how to split**

| M | Split into |
|---|---|
| M1 (15 items) | **M1a**: CI fix, Node, pages-after-ci, `facts.py`, stale notes, engine VERSION/FORK, overlay decision, size gate, SW redesign. **M1b**: L5 to L7 label, grey wrong pick, share tags and `og.png`, WhatsApp bar, older-child card, `check_words.py`. |
| M2 | **M2a**: `skills.json` and `word_skills.json` from the app lexicon (small). **M2b**: record hook in `gate.js`, `spell.js`, `warm.js`, `blend.js` plus `db.js` upgrade, backfill, event roll-up. **M2c**: day-based new-sound pacing plus next-day warm-up plus the sun-and-gate screen. |
| M4 | **M4a-1**: stories index plus extend `check_decodable.py`. **M4a-2**: leak fixes plus 222 questions plus clips. **M4b-1**: `helper.js` frame, flowers strip, steps (a) to (c). **M4b-2**: steps (d) to (f), `depends.json`, step-back. |
| M5 | **M5a**: end-of-turn close for all turn types (and the leaf art decision). **M5b**: My turn. **M5c**: Listen with me. |
| M6 | One unit if profile switching is the only change; split off the printable page. |
| M7 | Item bank build (from `english-reading-course`) then the ladder screens. |

---

## 8. Builder-session estimates

The plan says about 27 to 36. My count, one session = one focused build-and-verify run:

| M | Plan | Mine | Why different |
|---|---|---|---|
| M1 | 2 | 3 | Split in two; SW redesign (two caches, timeout) is real work; `facts.py` and `check_words.py` need design first |
| M2a | 2 to 3 | 1 | The app lexicon already has `g` and `p`; no foil aligner |
| M2b | 3 | 4 | Hook in four screens, DB upgrade with tests, backfill, roll-up |
| M2c | (in M2) | 1 | Pacing rule |
| M3 | 1 to 2 | 2 | Plus the grown-up gate decision and about 15 clips |
| M4a | 2 to 3 | 3 | Extend the checker, leak fixes, 222 questions and clips |
| M4b | 3 | 4 | Six steps, `ctx` for non-sitting flow, `depends.json` of 101 rows |
| M5 | 3 to 4 | 6 | Close-of-turn across six turn types (2), My turn with real-phone testing (2), Listen with me (2) |
| M6 | 2 to 3 | 3 | |
| M7 | 2 to 3 | 3 | Bank from markdown plus a "placed" record shape |
| M8 | 2 | 2 | |
| M9 | 2 | 2 | |
| M10 | 3 to 4 | 3 | |
| Spikes | 3 to 4 | 4 | |
| **Total** | **27 to 36** | **about 40** | The plan's top end is my low end. M4 and M5 are the underestimates. |

Owner time is on top, and the calendar (3-day playtests before M3 is "done") can stretch the elapsed time to weeks even when build time is 40 sessions.

---

## 9. The ten most important corrections, ranked

1. **M2b: name the real hook.** Say that `gate()` and `spellWord()` must return `pick`, `cell`, retries and response time, and that `ctx.record` plus the three screens that call it differently (`warm.js`, `spell.js`, `blend.js`) must write the event. Without it the record cannot be built.
2. **Service worker: split the cache.** Keep audio in a never-deleted `sg-media-1`; version only the code cache; keep the previous build's code cache until next launch; add a 3 to 4 second network timeout. As written, M1 wipes 77 MB of audio per deploy and can break an open lesson.
3. **Overlay trap: decide it in M1.** `engine-overlay/*` is copied over `engine/app/src` by `sync_engine.py`, and `--source` overwrites `engine/content`. Either retire the script or list which files to edit. Every file the plan edits (`home.js`, `garden-scene.js`, `main.js`) is an overlay file.
4. **Rewrite M2a against the app's own lexicon.** All targets and 97% of story words already have `g` and `p`. Drop the 2,256-foil alignment and the 98% gate; compute foil sounds from `options.json`'s `p`. Name the source lexicon.
5. **Fix the three guess-rate rules.** Tap: 1 / (1 + foils that differ only at that sound). Tiles: 1 / (n! / (n-k)!) for exact order (no dictionary). Letter pick: 1/3 (1/2 in the first lessons), not 1/4.
6. **Replace the new-sound rule.** Lessons are already one sitting per new letter. State a day-limit of 2 new-sound sittings in `path.js`, delete the lesson-level table and owner question 4, ask whether `k`/`ck` count as new, and define `day` as the phone's local date (today it is UTC).
7. **Split M1 and give it tests.** M1a (CI/SW/size/facts) and M1b (child-facing changes); add exit tests for the grey fade, the L5 to L7 label, the SW and the size gate; drop the "same sentence" grep; use `; wv)` in the in-app test; define the `check_words.py` scan.
8. **Add a rollback note to the DB upgrade.** A version-2 database cannot be opened by v1 code. M2b must ship with a write kill switch and a "never revert" rule, and the plan must say what an old open tab does.
9. **Remove or fix what cannot be built.** "Read to me" word lighting has no timing data (choose sentence lighting or a forced-alignment job); `public/stories/` duplicates the cached content chunk; the new alien-word line already exists; the 39 story words with no clip and no skills need a rule; 7,416 and 134 should be 7,820 and 145.
10. **Name the missing locations and decisions.** The course markdown is in `english-reading-course/course/`; `lexicon_full.json` is in `sound-out`; the live URL is `https://orenda-project.github.io/sound-garden/`; `robots.txt` has no effect on a project site; whether the report and Listen-with-me sit behind the multiplication gate; where the grown-up report mounts; whether new art (leaf per turn, hand-to-ear Sprig) is allowed.

**Is the plan buildable now? NOT YET.**

Blocking items:
- Items 1, 2, 3 and 5 above (they produce wrong code or data loss if followed).
- Item 4 and 6 (they send two sessions of work the wrong way).
- Item 7 (M1 cannot be started with no questions; I listed 15).
- Item 8 (no rollback on the one irreversible change).

Not blocking: item 9 and 10 can be fixed in the next draft. M1a can be started tomorrow if the builder takes the SW design from item 2 and decides item 3 first.
