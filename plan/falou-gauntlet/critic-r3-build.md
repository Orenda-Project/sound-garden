# Critic round 3: build check of PLAN-v3

Read-only review. I read PLAN-v3 only (not v1, v2 or the older critics). I checked it against the repo at `~/Documents/free_work/sound-garden` (master `e3cc05e`). I ran the checks that exist, built the site into a scratch folder (not into `dist/`), and counted things from the real data. Things I ran: `check_decodable.py`, `check_finch.py`, `check_ph_keys.py`, `check_practice_links.py`, `vitest`, `vite build`, and scripts over `options*.json`, `lexicon.json`, `audio_index.json`, the lesson files.

Verdicts first:

- **M1a alone: NOT YET.** Not "zero questions". I count 14 questions a builder would still have to ask (section 1). Most are small. Four are real (Playwright browsers, how the service worker learns its build id, what happens to the audio already cached under `sg-v1`, and the shared-origin cache deletion).
- **Whole plan: NOT YET.** Blocking items are in section 9: the guess formula for tiles, the pick hook that misses a third pick mechanism, the day-limit rule that does not limit Track B or Levels 2 to 4, the Listen-with-me word mix that cannot be built from the data, and two oversized milestones (M3, M6) plus M12.

---

## 1. M1a on paper, task by task

### Confirmed: the CI cause

- `.github/workflows/ci.yml` runs 9 steps in order. In the last master run (`38883111085`, 2026-10-16) the first nine steps pass and step 10, `check_ph_keys.py`, fails. `check_practice_links.py` and `vitest` are then **skipped**, so they have never run in CI.
- Cause confirmed: `tools/engine-compat/tools/check_ph_keys.py` line 1 does `import engine_compat`; `engine_compat.py` does `from playwright.sync_api import Page`; `ci.yml` never installs Playwright (it only sets up Python 3.12). `check_practice_links.py` imports the same module.
- Master has had no CI run since 2026-10-16, so master is red now.
- After the import is fixed, the checks that were skipped look fine: locally I got `112 v2 keys checked; OK`, `108 lessons + 7 level PDFs checked`, `vitest 33 passed`, `FINCH GATE GREEN`, `0 new` undecodable. Local Playwright is 1.62.0, so pin that.

### Task by task

| Task | File and lines | Exact enough? | What is missing |
|---|---|---|---|
| Q1 delete dead branches | `git branch` shows `wip/m2` (local and `origin/wip/m2`), `port-sound-out` (local, remote, and a linked worktree at `../sound-garden-port`), a leftover worktree `.claude/worktrees/agent-aa15eb91bec9aac5c` | Mostly | Order: remove the two worktrees first (`git worktree remove`), then branches. `wip/m2` is NOT merged (top commit `85988da`, "partial ... untested"). Deleting it loses those commits. One line is needed: "tag it `archive/wip-m2` first, or confirm loss". Also needs a yes that `gh` can delete remote branches. |
| Q2 CI install | `ci.yml` after `setup-python`: add `pip install playwright==1.62.0` | Yes for the two checkers | **Contradiction:** the plan says "Python package only, no browsers", but the M1a size gate (Q12), exit tests 4 and 5, and `tools/check_offline.py` all launch Chromium. They need `playwright install --with-deps chromium`. Question: which? Also "Node 22 in every workflow" is untested and `ci.yml` and `pages.yml` both say 20 now. |
| Q3 deploy after CI | `ci.yml` gets a `deploy` job, delete `pages.yml` | Half | Unsaid: the `test` job builds `dist` but never uploads it, so `deploy` must rebuild or `test` must upload the Pages artifact. Unsaid: job-level `permissions: pages: write, id-token: write`, `environment: github-pages`, the `concurrency` group, and the condition `github.event_name == 'push' && github.ref == 'refs/heads/master'` (the workflow also runs on `pull_request`). |
| Q4 `facts.py` | new `tools/facts.py`; files `README.md`, `TODO.md`, `index.html:8`, `src/ui/landing.js` | **No** | "A number pattern per fact" is not defined. The real lines: `README.md:7` (43), `README.md:62` (108 lessons, "7,925 voiced clips", "78 MB"), `index.html:8` ("43 sounds, 7 levels, 108 lessons"), `landing.js:1, 87, 91, 92` (43, 108). The plan's "clip keys 9,105" appears nowhere. README says 7,925. The index has 9,105 keys, git tracks 7,952 .ogg files, the disk has 7,994. Which number is "clips"? Stories 111 and story words 7,820 appear in none of the four files, so `--check` has nothing to grep for them. Also what must `--check` do when a number is absent? |
| Q5 stale notes | `engine/content/audio_needed_l5_7.json`; comment at `engine/app/src/screens/session/kit.js:6`; `TODO.md` line 6; `plan/PROGRESS.md` first line | Yes (verified: the comment is at kit.js line 6, no code reads the file) | `tools/sync_engine.py pull()` also copies `audio_needed*.json`, but that script is being deleted, fine. |
| Q6 untracked `.ogg` | none | Yes | Say also: the working tree is already dirty with ~modified tracked screenshots under `tools/engine-compat/app/shots/*.png`. Builder must not commit them; say "stage by path". |
| Q12 size gate | file unnamed; `tools/size_baseline.json` | **No** | (a) Which script? `tools/size_budget.mjs` already exists, is static, already in CI, limit 300 KB, landing only. `tools/landing_budget.py` exists too. New file or extension? (b) "Sum transfer sizes (gzip)" cannot work with `python -m http.server`, which does not gzip. Compute gzip per file like `size_budget.mjs` does. (c) "Until the first lesson button is visible": on a fresh profile `#/play` goes through who-is-reading, avatar and the seed hatch first. Which taps? Which selector? (d) The first measurement I made (build to scratch, gzip level 9): `content-*.js` 356 KB, `main-*.js` 87 KB, CSS about 36 KB, fonts about 107 KB across four families. That is 560 to 600 KB for `#/play`, so the plan's 500 to 600 KB is right, and the 650 KB cap is only about 10% above it. M3a and M6 add data to the content chunk. Say who raises the baseline and how (a reviewed edit of `size_baseline.json`). Otherwise the gate fails on legitimate growth in M3a. |
| Q13 service worker | `public/sw.js` | **No** | Four gaps below. |
| Q15 overlay | `engine-overlay/` (10 files) and `tools/sync_engine.py` | Mostly | Byte-identical claim is TRUE: all 10 files `cmp` equal. But deleting them breaks references the plan does not list: `vite.config.js:10` (vitest includes `engine-overlay/**/*.test.js`), `tools/check_audio_complete.py:78` (scans `engine-overlay`), `README.md:57` and `:78`, `tools/engine-compat/patch_hatch.py` (docstring), `engine/app/src/onboarding.js:43` (comment). Also `tools/sync_sounds_v5.py` (README:74, TODO:18) is the other sync tool: kept or retired? Section 10 of the plan says "Re-syncing from Sound Out" is not done. The open "pick the v sound" item will use it. |

### Four service worker gaps (Q13)

1. **Build id.** `public/sw.js` is copied verbatim by Vite. Nothing stamps `sg-code-<build id>` into it. A Vite plugin, or a hash of `asset-manifest.json`, is needed. Which?
2. **Existing audio.** Today code and audio are both in `sg-v1`. A returning child may hold 200+ cached clips there. The new `activate` deletes caches that are not the two new names, so a returning phone re-downloads all its audio on weak data. The plan needs a one-time move of `/audio/`, `/img/`, `/practice/` entries from `sg-v1` into `sg-media-1` before deleting.
3. **Shared origin.** The site lives on `orenda-project.github.io`, shared with every other Orenda-Project Pages site. Today's `activate` deletes **every cache whose name is not `sg-v1`**, including other sites' caches. The new rule must only touch names that start with `sg-`. Not in the plan.
4. **Existing `STATIC` rule.** `STATIC = /\/(audio|img|practice|assets)\/|\.(woff2|webp|ogg|pdf)$/` sends `/assets/` (the hashed JS and CSS) down the cache-first branch, so today's code is treated as media. The plan splits code from media but does not say to take `/assets/` out of that regex. Also unsaid: "no `skipWaiting` while a client is in a lesson" needs the page to tell the worker (message name?). The worker cannot know. Also: GitHub Pages sends `Cache-Control: max-age=600`, so a network-first `fetch(r)` can be answered from the browser HTTP cache for 10 minutes after a deploy. Use `cache: 'no-cache'` for `index.html` and JSON. Also: the `prefetch` message handler writes into `V`; it must write to the media cache. And `tools/check_offline.py` hard-codes `caches.open('sg-v1')`, so it must change. Where is "precache failure count" stored?

### Questions a builder would still have to ask (14)

1. Playwright browsers in CI: install Chromium or not (contradiction in the plan)?
2. Delete `wip/m2` with its unmerged commits, or tag it?
3. Deploy job: rebuild or upload artifact from `test`?
4. What does "clips" mean in `facts.py` (9,105 keys, 7,952 tracked files, 7,925 in README)?
5. `facts.py --check`: the exact pattern per number, and what if the number is absent?
6. Which script holds the new `#/play` size gate, and which taps reach "first lesson button"?
7. Who raises the size baseline when M3a legitimately adds data?
8. How is the build id stamped into `sw.js`?
9. Move the `sg-v1` audio into `sg-media-1` on first activation?
10. Restrict cache deletion to `sg-` names (shared origin)?
11. How does the page tell the worker "a lesson is open"?
12. `/assets/` out of `STATIC` so code is not media?
13. Keep or retire `sync_sounds_v5.py`, and fix the five overlay references?
14. How is the exit test "deploy a new build id" run (two builds served from one test server)?

---

## 2. Claims v3 leans on

| Claim | Result |
|---|---|
| Overlay files byte-identical to `engine/app/src` | **True** (10 of 10 `cmp` equal). The deletion needs five more edits (section 1). |
| `gate()` returns `{judged, correct, attempts}`, drops the picked card | **True** (`gate.js:135, 145, 160`). The picked option object `res` (with `w`, `cell`) is in scope when `mark('gate-answer')` runs, so capturing pick, position (`order.indexOf(res)`) and time is easy. **Not in the plan:** the timeout branch returns `{judged: attempt > 1, correct: first ?? false, timeout: true}`. A first-try timeout is "not judged"; a second-try timeout is judged with no pick. The event needs a rule for that. |
| `spellWord()` hook | Feasible. `check()` runs on each full try and has the tiles in `slots`. n is `k + up to 2 extras`. It does not record removals. |
| `ctx.record` and "the three screens that call it their own way" | **Wrong count.** `ctx.record` has 17 call sites in 11 files: `session.js:130`, `spell.js` (2), `warm.js`, `blend.js` (2), `levelcheck.js`, `attack.js`, `check.js`, `l1mastery.js`, `l1oral.js` (3), `l1review.js` (2). The oral, namesound and bdpq screens use a **third pick mechanism**, `choice()` in `screens/l1steps.js:26`, which emits `mark('l1-pick', {id, ok, test})` and returns no pick or position. The plan names `gate-answer`, `spell-word`, `warm-pick` but not `l1-pick` or `spell-letter`. M3 exit test 1 ("rows equal the trace") therefore misses a whole class of picks. |
| Audio and code share one cache | **True**, `sg-v1`. The proposed split works only with the four fixes in section 1. |
| "Day" is UTC | **True** at `session.js:165`, but also at `onboarding.js:236` and `screens/session/run.js:67`. The plan names one of three. Switching old `prog.days` entries (stored as UTC dates) to local dates: a child who plays 00:00 to 05:00 Pakistan time has an old entry for "yesterday" and a new one for "today". Say what happens to `days` already stored. |
| 327 targets with at least 2 voiced one-sound foils | **Reproduces only by double counting.** The four options files hold 1,292 entries but only **1,252 distinct words** (39 words are in two or three level files). The app keeps the first one (`content.js:31`: `if (!options[k]) options[k] = o`). De-duplicated: **313 targets**, 3,441 foils, 1,438 with a word clip. The plan's 1,292 / 3,552 / 1,502 / 327 are the raw sums. Use 313. |
| ...and the pool is usable by M7 | **No, for the cases the plan needs.** All 313 are real words (0 made-up). M7 asks for 2 made-up words in every 10. Pool words by sound: `qu` 0, `ff` 0, `x` 0, `z` 2, `v` 3, `zz` 1, `y` 6. M7 asks for "4 from unsure sounds", which for thin sounds is empty. So "no new audio is needed to start" is false for exactly the sounds children are most likely to be unsure about. |
| "Six lessons with 3+ new sounds" | Not in v3's text (I searched). In the data: Track A has 3 or more new **letters** in L1.02, L1.03, L1.06, L1.09, L1.11 (3 each) and L1.12 (4). With the recommended answer to question 4 (k and ck do not count) L1.06 has one new sound, leaving five. See section 7 for the bigger problem. |
| Manifest is portrait-locked | **True** (`orientation: portrait`; both icons say `purpose: "any maskable"`). Note the app is untested at wide widths (TODO lists the 1280 crawl as not done). |
| L1.02 story is 3 words; 111 stories, 7,820 words, max 145 | **True** (my own count matches). |
| Red wrong style selectors | **True**, with two traps: `style.css:312` paints the third card's play button coral **on purpose**, as a position cue (teal, violet, coral, plus dots). Changing it to the normal colour makes card 1 and card 3 look the same (the dots remain). And `.printed.tricky .g.heart` (`style.css:122`) and `.gu-msg` (`:209`) also use the oops tint, so "no oops colour anywhere on screen" fails on the tricky-word screen and the grown-up gate. |

---

## 3. Guess-rate formulas with real data

### Picture/word pick: 1 / (1 + m_P)

Computable from `options.json` (each foil has `p`, the target has `p`; compare lists). Over the 1,252 distinct targets there are 2,195 sound positions with m of at least 1: 2,106 with m = 1 and 89 with m = 2.

- Worked: `cat` has foils `sat` (differs at position 0), `kit` (position 1), `sit` (positions 0 and 1). m_0 = 1, m_1 = 1, m_2 = 0. So onset g = 1/2, vowel g = 1/2, final: no evidence. `sit` differs in two places and counts for neither.
- Worked: `sat` has foils `tat` (position 0) and `sass` (position 2). Onset g = 1/2, final g = 1/2, vowel no evidence.
- **Right?** It is the chance of a right pick for a child who knows every other sound and not this one. That is a sensible "conditional" guess. It is not what a child who knows nothing gets (1/4 on four cards, 1/3 on three).
- **Gap in the plan:** a wrong pick of a **two-sound** foil (like `sit`) cannot be pinned to one sound. The plan updates only "the changed position", which does not exist here. Say: no update.
- **Wrong target for the picture screens.** The oral picture picks (`l1oral.js`, `optionset.js`) are not from `options.json`. `optionset.js` chooses distractors "preferably with a different first sound", so almost every position gets m = 0 and the rule gives "no evidence". The formula is computable from `phones(w)` in the lexicon but nearly always returns nothing. So early L1 oral screens give no tap evidence by the plan's own rule. Fine if intended; say so. Oral first-sound uses a fixed list of 3 cards, so 1/3.

### Letter pick: 1/3 or 1/2

Right. `foilsFor(letter, known, 2)` takes up to 2 from known plus the previewed `s`, `a`. In L1.02 the first sitting (letter `s`) has only `a` to draw from, so 2 cards, 1/2. For `t`, the foils are `s` and `a`, so 3 cards, 1/3. Same shape in `warm.js`. Note both use `[...a].sort(() => Math.random() - 0.5)`, which is a biased shuffle. For the position-bias guard in 4.3.5, use a Fisher-Yates shuffle.

### Tiles: (n - k)! / n!

- Right for k slots and n distinct tiles. Worked: `ship` is 3 graphemes (`sh`, `i`, `p`) plus 2 extras, so n = 5, k = 3: 2!/5! = 1/60. `sat` in L1.02: k = 3, extras none (all known are in the word), n = 3: 1/6. Matches the plan.
- **Wrong for a repeated grapheme.** `tat` is `t`, `a`, `t`, n = 3: two tile orders are both right, so g = 2/6 = 1/3, not 1/6. Same for `mom`, `dad`, `pop`, `nun`, `kick`. Fix: g = (number of correct orderings) / (n! / (n-k)!).
- **Wrong use, bigger problem.** 1/60 is the chance of getting the **whole word** right by luck when no sound is known. The plan then updates **every sound in the word** with g = 1/60. A child who knows two of the three sounds and guesses the third gets the word right 1 in 3 times (3 tiles are left for the last box). So the per-sound guess for a one-unknown model is **1 / (n - k + 1)** (here 1/3). That is how the tap formula is built (conditional on the rest being known). Using 1/60 for tiles makes one right build look like near-proof of every sound. That is also why "tiles" is called the strong evidence. Make both formulas conditional: g_tiles = 1 / (n - k + 1), adjusted for repeats.

---

## 4. Database upgrade: is it safe for a child's saved garden?

Schema today (`engine/app/src/db.js`): one version (1), stores `settings`, `profiles`, `progress`, `cards`. No `onblocked`, no `onversionchange`. Adding two stores in `onupgradeneeded` does not touch existing rows. So the core of the plan is safe. Remaining holes:

- **Backfill must be rebuildable.** `skills` and `events` are derived (events are new). Make the backfill idempotent and add a "wipe `skills`, run backfill again" path. Then a backfill bug is fixable without a downgrade. The plan has "never lower the version" but no way out of a bad backfill.
- **Kill switch only in a hot-fix build.** That is not a switch, it is a deploy. A deploy reaches phones only after the new service worker takes over on next launch (M1a design). Say that the delay is up to one launch. Better: an in-app flag read at start from a file `public/flags.json` fetched with `cache: 'no-store'`.
- **Fixture test is circular.** "Seed `tests/fixtures/db-v1.json` through a script that opens version 1" tests the script's idea of version 1. Capture a real v1 database from the currently deployed site (export the four stores), commit that as the fixture.
- **Quota.** 20,000 events at roughly 300 bytes is about 6 MB, fine. Storage quota is shared with every other Orenda-Project Pages site on this origin.
- **`dbp` cached promise.** `open()` caches the promise. After `onversionchange` closes the connection the cached promise is dead. Say: set `dbp = null` on close.

**The test that proves it:** M3 exit test 2 (profiles, progress, cards, stickers, village deep-equal before and after, Home shows same garden) is the right one, but only with a real captured v1 fixture. Add a second test: a v1 database with a profile that has a passed sitting but a missing `at` field; backfill must not throw and must set `taughtDay` to null.

---

## 5. Each milestone: is the exit test pass/fail? Too big?

| M | Verdict on exit test | Rewrite |
|---|---|---|
| M1a | Mostly runnable | **Test 2** ("a test commit that breaks a check produces no deploy"): needs a bad push to master. Rewrite: a script parses `ci.yml` and asserts `deploy.needs` contains `test` and `deploy.if` requires push to master; plus one real observation on the first green master run. **Test 4**: say how two builds with different ids are served from one test server and swapped. **Test 5**: "never respond" is `page.route('**', () => {})` that never fulfils; write that. **Test 6**: "plant a 100 KB file" must say where (into a chunk `#/play` loads). **Add:** `check_offline.py` passes in CI with the media cache name. |
| M1b | Mostly runnable | **Test 1**: "no oops colour anywhere" fails on tricky and the grown-up gate. Rewrite: on the gate screen after a wrong pick, no element has `animation-name: shake`, and the picked card's background equals the grey token. Tests 3, 4, 6 contain "person check": keep, but mark them as separate from the pass/fail list. |
| M2 | Mostly | Test 4 is a child yes/no, fine as a gate, not a pass/fail. Test 1: "no audio blob in IndexedDB, Cache Storage or the network log" is runnable. |
| M3 | **Test 1 not complete** | Rewrite: every graded pick `mark` maps 1:1 to an event row. List the marks: `gate-answer`, `spell-word`, `spell-letter`, `warm-pick`, `l1-pick`, and the `blend`/`attack`/`levelcheck` equivalents. Test 4 (clock): use Playwright `timezoneId: 'Asia/Karachi'` and a fake clock; runnable. Test 5 is "target, blocked" for the phone, so only the laptop half is a gate. |
| M4 | Runnable (simulation + table) | "20 of 20 on a table the same author wrote" is a tautology. Have the table written by someone else, or from the course's own `placement-test.md` rows. |
| M5 | Runnable except "owner marks true" | Replace with a golden-file test: 10 fixtures produce exact expected counts; owner review is separate. |
| M6 | Runnable, big | See below. |
| M7 | Runnable, but the pool conflicts | "Misreading buttons appear for 100% of pool words" is true by construction. Add: "every word in a 10-word set (4 unsure-sound words and 2 made-up) has at least 2 voiced one-sound misreadings"; today that fails for made-up words (0 in the pool) and for `qu`, `ff`, `x`, `z`, `v`. |
| M8 | Runnable | Fine. The "real timed run by a teacher" is a person check. |
| M9 | Not pass/fail | "Owner marks each line true" is not a test. Golden-file test per fixture, plus the banned-word scan. |
| M10 | Runnable | Fine. |
| M11 | Runnable | "0 failed requests at every depth" via a Playwright crawl. |
| M12 | Runnable for witness; subjective for language model | "0 child-facing generated texts that fail the checker in 200 tries" is runnable. |

**Too big:**
- **M3 (plan 6): too big.** Schema, upgrade, backfill, kill switch, skills table, hooks in 11 files and three pick mechanisms, day pacing. Split into: M3a skills (as planned), M3b-1 database upgrade and backfill with the real v1 fixture and no hooks, M3b-2 hooks for `gate`, `spell`, `warm`, M3b-3 hooks for `choice()` screens, `levelcheck`, `attack`, `blend`, then M3c. Each with its own exit.
- **M6 (plan 7): too big, two playtest gates in one.** Make M6a (stories, checker, questions) and M6b (helper) separate milestones with separate exits and playtests.
- **M12 (plan 5 to 6): too big.** Split witness (M12a) from local language model (M12b). They share nothing but the Chromebook.
- **M1b has 8 items.** It is two sessions on paper; I think three.

---

## 6. Big-screen tier and the Whistle spike

**Are the spikes runnable on a Chromebook with pass/fail numbers?**

| Spike | Verdict |
|---|---|
| W0 | Has one number (16 of 20 adult reads) but "note load time, any crash" are not pass/fail. Add: load under 10 s on the cheap Android; transcribe a 3-second clip in at most 2 s; no tab reload. |
| BS1 | Pass condition is a return value; fine. |
| BS2 | Numbers given. **How does a person measure "peak tab memory at most 1.5 GB" on a Chromebook?** `performance.measureUserAgentSpecificMemory()` needs cross-origin isolation. Say: ChromeOS Task Manager (Shift+Esc), read the tab row, note the peak. Say how to measure tokens per second: time 64 generated tokens in the page. |
| BS3 | "Still there after 7 days and 3 restarts" cannot finish in the "during M1 to M3" window unless started early. Start it first and say so. |
| BS4 | Fine (a read). |
| BS5 / S7 to S10 | Has numbers. "A person as truth" needs the owner's children recorded; that is a consent step, the plan lists it. |
| BS6 | Needs a Python and a JS checker run on the same 20 sentences: runnable. |

**What the plan misses about running a WASM speech model or a small language model inside a GitHub Pages site:**

1. **No response headers on Pages.** Cross-origin isolation (`COOP`/`COEP`) cannot be set, so `crossOriginIsolated` is false and `SharedArrayBuffer` / multi-threaded WASM is unavailable. Everything runs **single-threaded**. A speed spike must be single-thread. The workaround `coi-serviceworker` installs its own service worker, which collides with the app's one worker per scope and needs a reload on first visit. W0 and BS2 should record `crossOriginIsolated` and measure speed with threads off.
2. **100 MB file limit on Pages (git push limit); 1 GB site; soft bandwidth cap.** Whistle at 16.9 MB can sit in the repo (but every re-commit bloats history). A "400 MB" language model **cannot** be in the repo. It must come from another host (Hugging Face), which is a cross-origin fetch. That breaks `tools/check_finch.py`'s rule "no network call to anything but this site", the privacy promise, and the current worker (`if (u.origin !== location.origin) return;`). It also fails under COEP if that is ever used. The plan has "Nothing leaves the device" but no word that the download itself is a third-party request. Decide: allowed only for the opt-in model, and the finch rule gets one named exception, or the model stays out.
3. **Cache API and big files.** Do not `await response.arrayBuffer()` a 400 MB file in the worker (memory spike on a 4 GB machine). Stream into the cache. A `Range` request cannot be cached (the existing worker already hits this for audio). The model files must go to a third cache (not `sg-media-1`, which the plan says is "never deleted"; a 400 MB model should be deletable by the adult).
4. **Quota is per origin and shared** with every other Orenda-Project Pages site. BS3's "estimate at least 2x the model" must be measured, not assumed.
5. **WebGPU on a 4 GB Chromebook** is the unknown the plan already flags; ChromeOS support varies by device. WASM fallback speed (5 tokens per second) will probably fail for 360M parameters on a low-end Celeron, which would drop the language model job. Plan for that outcome now.
6. **Installed-app storage:** `persist()` grant behaviour differs between a tab and an installed window. BS3 should run both.

---

## 7. Dependency and ordering mistakes

1. **Day pacing counts sittings, but only Track A has one sitting per new letter.** Track B has a single sitting `TD` with all new letters (L1.02: s, a, t together; L1.12: x, y, z, qu), so "after 2 sittings that bring a new sound" **never limits Track B**. Levels 2 to 4 are the same: one sitting `T` or `TD` brings all new graphemes, up to **9 in L2.12** and 6 in L4.11. The rule must count **distinct new sounds introduced on a local day** (cap, say, 3), and a Track B sitting that brings more than the cap must be split or deferred. Owner question 4 (k and ck) is the smallest part of this.
2. **M3b writes `day` as local but M3c fixes the rest.** Order: the local-date helper must land first (M3c's first line), then events, or the first events and `prog.days` disagree. Also three UTC call sites, not one.
3. **`optionset.js` is the wrong file for rule 4.3.5.** The gate's read-and-pick already shuffles with `Math.random()` (`gate.js`). `optionset.js` feeds only the oral picture screens (`l1oral.js`). Fix the oral one (seed includes only the item, so the same child sees the same cards and order every time), and replace the biased `sort(() => Math.random() - 0.5)` in `spell.js` and `warm.js`.
4. **M2 closes turns before M3 records them.** Fine, but "turn close" for the `choice()` screens (oral, namesound, bdpq) is not in 3.2. The table lists read-and-pick, letter pick, tiles, My turn, blend, Listen. The oral screens in L1 are the **first thing a child meets** and have no row.
5. **M4 placement depends on M3a skills** for "placed letters become known" and on the pacing rule (does a placement that passes 6 sounds count as 6 new sounds on one day?). Say how.
6. **M7 depends on a pool the data cannot supply** (section 2). Either record the 1,151 foil clips earlier (M6 content run) or cut made-up words and thin sounds from M7's mix.
7. **M5 is "thin grown-up view" but needs the spoken label for 'still growing' in 15 River clips**, and River budget approval is owed "before M6 content run". M5 comes earlier. Move the River question to before M5.
8. **Placement and helper depend on `sync_sounds_v5` or not**: the v sound is "provisional" (TODO) and M6 helper step (a) plays `ph:v:pure`. Pick the v sound before M6, not M1b only "owed".
9. **M12's "Whistle on both tiers" depends on spike results that need the phone**, while the plan keeps "no language model on phone tier" as a rule. Fine, but the Whistle phone-tier download adds 16.9 MB, and the size gate is for `#/play`. Say that the download is opt-in and excluded from the gate.

---

## 8. My builder-session estimate per milestone

| Milestone | Plan | Mine | Why |
|---|---|---|---|
| M1a | 2 | 3 | Needs browsers in CI, worker rewrite with a migration and a build-id stamp, size gate rework, five overlay edits, `facts.py` patterns, and the two-build service worker test. |
| M1b | 2 | 3 | Eight items including `og.png` and two PDFs by script, the in-app bar, the card, install on two platforms, and `check_words.py` walking 12 screens. |
| M2 | 4 | 5 | Mic on old Android; turn close in the four screen files plus `choice()`. |
| M3 | 6 | 9 | 11 files, three pick mechanisms, upgrade tests with real fixture, Track B pacing. |
| M4 | 3 | 4 | Item bank from markdown; the ladder rules. |
| M5 | 2 | 2 to 3 | |
| M6 | 7 | 9 | Leak fixes by hand, 220 questions, 101 dependency rows, step-back rule across days. |
| M7 | 3 | 4 | Plus new foil clips if the pool is extended. |
| M8 | 3 | 3 | |
| M9 | 2 | 2 | |
| M10 | 2 | 3 | 12 stories with pictures and a human read each. |
| M11 | 3 | 3 | |
| Phone spikes | 4 | 4 | |
| **Phone total** | **about 43** | **about 55** | |
| Big-screen spikes | 2 to 3 | 3 | BS3 alone takes 7 calendar days. |
| M12 | 5 to 6 | 8 to 10 | Single-thread WASM, third-party model host decision, device checker port. |
| **With big-screen** | **about 51** | **about 66** | |

---

## 9. Remaining corrections, ranked (each one line)

Blocking for M1a:
1. State whether CI installs Chromium (`playwright install --with-deps chromium`); the plan contradicts itself.
2. Tag `wip/m2` as `archive/wip-m2` before deleting it, and remove the two worktrees before deleting branches.
3. Say how the build id is stamped into `public/sw.js` (Vite plugin or manifest hash).
4. Move existing `/audio/`, `/img/`, `/practice/` entries from `sg-v1` to `sg-media-1` on first activation, before deleting `sg-v1`.
5. Restrict cache deletion in `activate` to names that start with `sg-` (shared origin with other Orenda-Project sites).
6. Remove `assets` from the `STATIC` regex so hashed code is not treated as media, and send the `prefetch` handler to the media cache.
7. Define the page-to-worker message that says "a lesson is open", and use `cache: 'no-cache'` for `index.html` and JSON (Pages sends `max-age=600`).
8. Name the size-gate script and the taps to the first lesson button; compute gzip per file; say who edits `size_baseline.json`.
9. Define each `facts.py` number's file, line pattern, and what `--check` does when the number is absent; decide which "clips" count is the fact.
10. List the five other edits for deleting `engine-overlay/` (`vite.config.js:10`, `check_audio_complete.py:78`, `README.md:57` and `:78`, `patch_hatch.py`, `onboarding.js:43`) and decide the fate of `sync_sounds_v5.py`.
11. Give `ci.yml`'s deploy job its permissions, environment, concurrency, push-to-master condition, and artifact source.

Blocking for the plan:
12. Replace the tile guess with a conditional, repeat-aware formula: g = 1 / (n - k + 1), and (correct orderings) / (n! / (n-k)!) for repeated graphemes.
13. Replace "the three screens" with the real list: 17 `ctx.record` call sites in 11 files, including the `choice()` helper in `l1steps.js` (`l1-pick`), and update M3 exit test 1 to cover every graded `mark`.
14. Make the day limit count distinct new sounds per local day, including Track B's single multi-sound sitting and Levels 2 to 4 (up to 9 new graphemes in L2.12).
15. Fix the Listen-with-me pool: use 313 (not 327) targets; all are real words; give `qu`, `ff`, `x`, `z`, `v` and made-up words their own clip run, or drop them from the 10-word mix.
16. Split M3 (into at least four), M6 (a and b) and M12 (witness, language model) into separate milestones with their own exits.
17. Capture a real v1 database from the live site as the migration fixture; make the backfill rebuildable; replace "hot-fix build" kill switch with a fetched flag.
18. Handle gate timeouts and two-sound wrong picks in the event rules (no pick, no update).
19. Add the three UTC call sites (`session.js:165`, `onboarding.js:236`, `session/run.js:67`) and say what happens to already stored `prog.days`.
20. Make W0 and BS2 measure `crossOriginIsolated`, single-thread speed, and memory by ChromeOS Task Manager; decide whether a model download from a third-party host is allowed, and add one named exception to `check_finch.py` if so.
21. Fix `optionset.js` (oral picture sets) rather than the gate for position randomness; replace the biased `sort(() => Math.random() - 0.5)` shuffles with Fisher-Yates.
22. Keep `style.css:312` position colours (or give the three play buttons another non-colour cue), and exclude tricky and the grown-up gate from the "no oops colour" test.
23. Replace "owner marks true" exit lines (M5, M9) with golden-file tests; keep owner review as a separate step.
24. Add a turn-close row for the L1 oral and `choice()` screens in 3.2.
25. Re-estimate: phone tier about 55, with big-screen about 66.

**Final verdict**
- M1a alone: **NOT YET** (items 1 to 11; about half an hour of editing the plan).
- Whole plan: **NOT YET** (items 12 to 16 are blocking).
