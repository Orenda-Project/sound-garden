# Critic r4 (build): PLAN-v4 against the real repo

Date: 2026-11-30. Read-only check. I read only PLAN-v4.md in the plan folder, then the repo at `~/Documents/free_work/sound-garden`.

The plan claims M1a, M1b, M2 and M3 can be started "with no questions". **That claim is false for all four.** The plan is much better than v3 and most facts check out. But each milestone still has questions a builder must ask, and some exit tests cannot pass as written.

What I confirmed true: 7,909 distinct clips and 9,105 keys; 1,292 option entries and 1,252 distinct targets; 338 made-up targets; `engine-overlay/` has 10 files and all 10 are byte-identical to `engine/app/src`; the three UTC date lines (`session.js:165`, `onboarding.js:236`, `screens/session/run.js:67`); `gate.js` timeout shape; Playwright 1.62.0 is the installed version; `style.css:312` (in `engine/app/src/`) uses `--oops` as a position colour; L4.16 is the last Level 4 lesson; L2.12's nine spellings (bb dd gg mm nn pp rr tt cc) are all doubled letters of sounds already met.

---

## 1. M1a on paper

### Task by task

| Task | File and lines | Exact enough? |
|---|---|---|
| Playwright + Chromium in CI | `.github/workflows/ci.yml`, after `setup-python` (line 11) | Yes for the two install commands. **No** for the rest: the plan never lists the new CI steps (facts `--check`, `check_offline.py`, the two-builds test, the "engine-overlay must not exist" step). Exit test 8 says `check_offline.py` "passes in CI" but no step runs it today (current ci.yml ends with vitest). |
| Node 20 to 22 | `ci.yml` line 9 | Yes. |
| Deploy only after CI | new `deploy` job, delete `pages.yml` | Yes, and correct (`needs: test`, push to master only). One gap: `permissions:` set on the deploy job drops `contents: read`; fine for `deploy-pages`, but say so. |
| Build id into `sw.js` | `vite.config.js` plugin, `public/sw.js` line 6 `const V = 'sg-v1'` | **Not exact.** The plan never says where the `__SG_BUILD__` placeholder goes in `sw.js`, and nothing checks that the placeholder is gone from `dist/sw.js` after build. Hash source is only `asset-manifest.json`: a change to `index.html`, the manifest or icons alone gives the same id. |
| Size gate | extend `tools/size_budget.mjs`; "turn on `build.manifest: true`" | **Broken as written.** `vite.config.js:9` already has `manifest: 'asset-manifest.json'`. Setting it to `true` moves the file to `dist/.vite/manifest.json`, and `sw.js` (line 12) and the new build-id hash both read `./asset-manifest.json`. Say "keep the existing setting; read `dist/asset-manifest.json`". |
| `facts.py` | new `tools/facts.py` | **Not exact, see below.** |
| Remove `engine-overlay/` | five files (six lines) | Right list, see below. |
| Archive `wip/m2` | git | See below. |
| Stale notes | four small edits | Yes. `PROGRESS.md`, `TODO.md` and `kit.js:6` all exist as described. |

### Questions a builder would still ask (target was zero; I count 13)

1. Which Node package runs `tests/sw/two-builds.spec.mjs`? `package.json` has only vite and vitest. No `@playwright/test`, no `playwright`. How is it started (`node`, `npx playwright test`)? There is no `tests/` folder yet either, and vitest's `include` (`vite.config.js:10`) only reads `src/**`.
2. `build.manifest: true` versus the existing `'asset-manifest.json'` (above).
3. Where exactly does `__SG_BUILD__` go in `sw.js`, and what fails the build if it is left in?
4. What is the first value of `tools/size_baseline.json`, and who makes the first "size baseline:" commit? (Plan measured 560 to 600 KB; baseline+10% is about 660, so the 650 KB cap wins from day one. Say so.)
5. How are the `facts.py` numbers computed? "sounds 43, levels 7, lessons 108, checked lessons 62, practice sessions 46" have no source file named. 62 and 46 have no pattern, so they are computed for nothing.
6. `facts.py` false failures (real, I ran the patterns):
   - `src/ui/landing.js:100` says "All 14 lessons, PDF". The pattern `(\d+) (sounds|lessons|levels)` matches `14 lessons`; "every match must equal the fact" so it fails against 108 forever.
   - `README.md:98` says "about 105 MB" (size of `dist/`). The pattern `about (\d+) MB` matches it, but the fact is the audio size (78). It fails forever.
   - `\((\d+) MB\)|about (\d+) MB` has two capture groups; which is "the number group"?
   - "Audio MB rounded": MB or MiB, `public/audio` or `dist/audio`? (du gives 78 either way today, but the rule is undefined.)
7. Which tokens file gets `--miss` (M1b item but it shares the same trap): there are three places that define the wrong colour (`engine/app/src/tokens.css:25` red `#C2432F`, `engine/app/src/garden.css:11,20` coral `#A84A07`, `src/tokens.css:4` `--wrong`). `style.css:312` uses the same `--oops`, so changing `--oops` itself would break the position cue. The plan says "new `--miss` in tokens.css" without saying which file or which skin wins.
8. Archiving: `port-sound-out` is deleted locally and on origin but only `wip/m2` is tagged. Is `port-sound-out` merged? Tag it too, or state it is. `git worktree remove` fails on a dirty worktree; say `--force` or "commit first" (the worktree `.claude/worktrees/agent-aa15…` is another agent's).
9. The rollback test "new `VERSION` is not lower than the last released one, read from the previous tag": **the repo has no tags** (`git tag` is empty). That test cannot run. (This is M3b-1, but the tag has to be created in M1a or earlier.)
10. What text replaces the two README lines (57, 78) that name `engine-overlay/fx.js` and `engine-overlay/hatch.js`? (Small, but it is a "ask".)
11. Does `tools/check_offline.py` use `sg-media-1` or the code cache for the "audio clips cached" count (line 16 queries `sg-v1`)? The plan says "changed from sg-v1 to the two new names" but the count must be one name; which?
12. Which sittings must the two-builds test play (5 clips: which keys)?
13. How is `SG_BUILD_ID` set in CI for the deployed build? (Unset means the hash is used; fine, but then the two-builds test and the deployed id use different rules. Say so.)

### Checks you asked for specifically

**CI change.** `pip install playwright==1.62.0` matches the version on this machine, so it is plausible. `--with-deps` needs sudo and works on `ubuntu-latest`. Good. Missing: the step list (above).

**Deploy only after CI.** Correct as specified. `pages.yml` deleted. Observation test is fine.

**Build id stamping.** Mechanism is plausible (`closeBundle` runs after Vite copies `public/`; I could not run it, so the plan must add a "no placeholder left" check). Weak hash input (above).

**Audio moved, not wiped.** The idea is right and idempotent. Two real problems:
- It **copies everything, then deletes `sg-v1`**. Cache entries are not hard links: a 78 MB cache becomes about 156 MB on disk until the end. On a cheap phone with low free space this can fail half way and, on retry, fail again. Move entry by entry (put in new, delete from old) so peak extra space is one batch.
- The copy filter is `/audio/`, `/img/`, `/practice/`. The old cache also holds `.ogg`/`.webp`/`.pdf` outside those folders (e.g. `coming.ogg` at the root). Say they are re-fetched on demand, or include the same regex as the media rule.

**Only `sg-` caches deleted.** The rule as written (`sg-code-` not current, plus `sg-v1`) is correct and safe for the shared origin. It also correctly spares a later `sg-model-*`. Good.

**Removing `skipWaiting` and not leaving old users stuck.** Not fully answered.
- It is safe for open lessons. It is **not** guaranteed to move users on. A new worker only activates when every Sound Garden window is closed. A Chrome tab or installed app left in the recent list for weeks keeps the old worker (and the old `sg-v1` cache rules) for weeks. Nothing in the plan bounds this (no "activate on next Home screen with no lesson open").
- The plan's own sentence "a hot-fix deploy reaches a phone only on its next launch after all windows close" is **too pessimistic and also misleading**. Page code arrives on the next load, because the old worker serves `index.html` network-first. Only worker changes wait. The rollback story should say which kind of fix needs which wait.
- Side effect not mentioned: without `clients.claim()` a **first-time visitor's first page is not controlled**, so clips played in that first session are not cached by the worker (the comment on line 3 of `sw.js` promises that today). `prefetchCore` still works because it posts to `reg.active`, so core clips arrive; word clips do not until the second load.
- While the new worker waits, `prefetch` messages from the new page go to the OLD worker and land in `sg-v1`, not `sg-media-1`. That is harmless because migration runs later, but say it.

**Five references that break.** The list is right and complete: `vite.config.js:10`, `tools/check_audio_complete.py:78`, `README.md:57` and `:78`, `tools/engine-compat/patch_hatch.py:2` (docstring), `engine/app/src/onboarding.js:43` (comment). That is five files, six lines. `tools/sync_engine.py` is deleted whole. No sixth file found. The plan keeps `sync_sounds_v5.py` correctly.

**Facts script's patterns.** See questions 5 and 6. Not buildable as written.

**Size gate.** The existing `size_budget.mjs` is a 37-line landing-only gate with regex walking; the plan's `#/play` set (static imports + `play.js` lines 33, 35, 65, 75 and their imports) is exact enough and the line numbers are right. Gaps: question 4, and chunks reached only through a dynamic import inside a dynamic import (the M3a `learner.js` chunk) are outside the set, so "play number unchanged" in M3a exit can never fail.

### M1a exit tests

| # | Runnable? | Verdict and rewrite |
|---|---|---|
| 1 | Mostly | "3 successes" needs three pushes. Rewrite: "the latest master run is green and its log contains the pass lines of `check_ph_keys.py`, `check_practice_links.py` and `vitest`". |
| 2 | Yes | Keep. |
| 3 | Yes, but cannot pass today | Planted "109 lessons" works, but the clean run fails on landing.js:100 and README:98 (question 6). Fix the patterns first. |
| 4 | **No** | A reload does not activate a waiting worker (the old page stays alive until the new load commits), so the test never reaches build B's worker and the offline plays are served by A. Rewrite: build A, visit, wait for active A; switch server to B; open page, wait until `registration.waiting` exists; **close every page**; open a new page; poll until `registration.active.scriptURL` is B's and `caches.keys()` contains `sg-code-b` and not `sg-code-a`; then go offline and play the same 5 clips. |
| 5 | **No** | `page.route('**')` does not see requests handled by a service worker, and it does not see the worker's own network calls. The test passes or fails for the wrong reason. Rewrite: a server that accepts the connection for `index.html` and `*.json` and never answers (or answers after 10 s); after one online visit, `#/play` must render within 5 s (3.5 s timeout + margin). Keep `context.set_offline(True)` as a second case. |
| 6 | Almost | "writes a 100 KB file" is wrong for a gzip gate: a 100 KB file of zeros gzips to about 100 bytes. Rewrite: append 120 KB of random bytes (incompressible) to the content chunk in a scratch copy of `dist/`, run the gate, expect exit 1; untouched expect exit 0 and two numbers printed. |
| 7 | Not as written | "opens a page with a fake `other-site-cache`, activates the new worker" needs a seeded `sg-v1` (state the seeding: create it from the old `sw.js` or by `caches.open('sg-v1').put(...)` with 3 audio entries), and needs every page closed so the worker activates (as in 4). Rewrite with those two steps; then check `other-site-cache` exists, the 3 entries are in `sg-media-1`, `sg-v1` is gone. |
| 8 | Yes | Keep, after question 11. |

**Verdict M1a: NOT YET.** Blocking: 1, 2, 3, 6, 9 above; exit tests 3, 4, 5, 6, 7 as written; the missing CI step list.

---

## 2. `.record(` count

**The plan is right: 15 call sites in 11 files.** I grepped the whole repo (excluding node_modules, dist, worktrees, plan, research): 15 matches of `.record(`, none outside `engine/app/src`, none in `engine-overlay/` (its files have no `.record(`). The only other `record(` is the definition `session.js:103` (`async record(item, kind, r)`). So 16 if the definition is counted; the earlier "17" is not reproducible by any count I can make.

| # | File:line |
|---|---|
| 1 | `session.js:130` |
| 2 | `screens/attack.js:96` |
| 3 | `screens/spell.js:36` |
| 4 | `screens/spell.js:79` |
| 5 | `screens/l1mastery.js:69` |
| 6 | `screens/check.js:42` |
| 7 | `screens/levelcheck.js:39` |
| 8 | `screens/warm.js:35` |
| 9 | `screens/l1review.js:40` |
| 10 | `screens/l1review.js:63` |
| 11 | `screens/blend.js:56` |
| 12 | `screens/blend.js:61` |
| 13 | `screens/l1oral.js:41` |
| 14 | `screens/l1oral.js:53` |
| 15 | `screens/l1oral.js:68` |

(All under `engine/app/src/`.) The M3b-2 + M3b-3 split covers all 15: b-2 takes 1, 3, 4, 8 (4 sites); b-3 takes the other 11. One thing the plan does not say: `blend.js:56` passes a made-up result `{judged: true, correct: ok, mode: 'helper'}` (no picks), so the "helper judgement" event shape for it is undefined.

---

## 3. M1b, M2, M3 (shorter)

### M1b

- Wrong-pick selectors: only `motion.css:58-59` has file and lines. `.tilebtn.wrong`, `.slot.wrong`, `.fb.oops` have no file or line. Builder must hunt.
- Token location unclear (question 7).
- **River lines before the River budget.** M1b needs two new spoken lines ("Older child", "A grown-up who wants to read"). The plan says the River budget is owed "before M5" and ElevenLabs terms are unchecked until M6a. Either M1b ships silent labels (then say how `data-say` falls back) or the budget moves before M1b.
- "Two screenshots" for the manifest: no sizes, no source. "child-neutral face from the existing set": which asset? "12 named screens walked by Playwright" for `check_words.py`: no routes or click paths given (L5.01 especially).
- "manifest passes a schema check": which schema?
- Exit (3) fetches the live site, so it can only pass after the first deploy; say so.
- Exit tests (1), (2), (4), (5), (7) are runnable. (6) and (8) need the schema and the path list.

**Verdict M1b: NOT YET.** Blocking: River lines vs budget; token file; screenshots/face/screen paths; schema.

### M2

- No file or line says where the My turn step plugs into a sitting. `session.js` runs a `SCREEN[st]` table; the plan never names the table, the step name, or which sittings get it ("every lesson": all of L1.01 to L4.16 for both tracks? L5 to L7?). L1.01 oral games have no blend step to follow.
- **New spoken lines.** "Sprig would like to hear you…", "You listened to yourself. Well done.", "Say it out loud", "I said it right", "Again", "Not now", plus the "Next:" line. The app promises every line is voiced and `check_ph_keys`/`check_audio_complete` gate it. Six or more new clips with no budget before M5 (same trap as M1b). Decide: voice them, or allow text-only for these.
- "through `audio.js` (same `current` slot and `halt()`)": `audio.js` plays keys from the index; there is no function that plays a blob URL. A new function is needed; the plan does not say so.
- Progress line: for lessons with no new letters (L2.12 "compounds", L3 and L4 lessons with spellings) the "(m, d)" part is empty or odd. No rule is given. Track A and Track B have different sitting lists (`appSittings` per track): "next three lessons" per lesson id or per sitting?
- Turn-close table is concrete and matches the real return shapes. Good.
- Exit: Chromium fake media states are runnable. The five positions are fine (L4.16 is indeed last). "no audio blob in the network log" is runnable. DOM checks per row need a driver that reaches each turn type: no driver named.

**Verdict M2: NOT YET.** Blocking: hook point, voiced lines, blob playback API, empty-letter rule.

### M3

- **Record data shape.** The event shape is good but: `schema: 3` while the DB `VERSION = 2` and `skills.schema` is separate (three version numbers, one name); `events` keyPath (the `id`) and `autoIncrement` not stated; **the `skills` store record shape is never defined** (only "zero counts, `taughtDay`, `migrated: true`", no key, no counter names). M3b-1, M3c and rebuild all need it. `learner.js` (the BKT update the whole section 4 describes) is imported in M3a and referenced in 4.1, but no milestone builds it.
- Gate shape says timeouts give "an event with no pick", but `session.js:104` starts with `if (!r.judged) return;`. A first-try timeout is `judged: false` and would vanish. The plan must say to change that line.
- A second tile try is informed (the wrong slots are shown after try 1, `spell.js` line ~71), so the random-guess formula does not apply to try 2. Same for a second letter pick (cards stay). Plan should say "only the first try carries evidence" or give a weight.
- `x` and `qu` are two sounds in one grapheme; how does `skills.json` (`<grapheme>:<sound>`) store them? `box` and `queen` are in the golden list, so the builder must decide. Unstated.
- "101 skills": I did not recount; plan should state the script that gives 101.

**Guess formulas, one worked example each from real data**

| Formula | Plan example | Check |
|---|---|---|
| Read-and-pick | `cat` {sat, kit, sit} | **Correct against `options.json`**: sat cell `onset`, kit `vowel`, sit `onset+vowel`. Onset 1/2, vowel 1/2, final no evidence. The data already carries a `cell` field per foil, so "m = foils whose cell is exactly this position" is simpler than the plan's wording. |
| Picture/sound set (`choice()`) | only "oral first-sound 3 cards is 1/3" | No real-data example from `optionset.js`. Add one. |
| Letter pick | 3 cards 1/3 | Matches `spell.js` (`foilsFor` n=2) and `warm.js` (3 cards). But `foilsFor` returns fewer when few letters are known, so early sittings can have 2 cards; plan says that. OK. |
| Tiles `1 / C(n−k+r, r)` | `ship`: k 3, n 5 gives 1/3 | **Correct against `spellWord`**: tray is the word's graphemes plus up to 2 extras that are not in the word, so n−k ≤ 2. `ship` is not in `options.json` (tiles are not option-based), so it is a real-code example, not "option data". `tat` (r 2, n 3) gives C(2,2) = 1, no evidence: correct. Note: n−k is at most 2, so g is at best 1/3 (r=1); the "g ≥ 0.5" rule only ever triggers for n−k = 0 or 1. Worth stating. |

**Local-date change in three places.** Confirmed: `session.js:165`, `onboarding.js:236`, `screens/session/run.js:67`. No fourth `toISOString().slice(0, 10)` found. The helper and the "leave stored days alone" rule are exact enough.

**DB upgrade with a live fixture.** `db.js` is `VERSION = 1` with four stores (`settings`, `profiles`, `progress`, `cards`): matches "the four v1 stores". Fixture capture is a good step. Gaps: how `db.js` knows "a sitting is running" for `onversionchange` (no flag exists); the missing tag (above).

**"L2.12's nine new spellings bring zero new sounds."** **Confirmed.** `levels/L2.json` L2.12 `appSittings` new list = bb dd gg mm nn pp rr tt cc, all doubled letters of sounds met earlier. (The lesson's own title is "Compound words…"; the spellings come from `gpc.json`. Say so, or the builder will look for a "doubled consonants" lesson and not find one.) The other multi-spelling sittings I could see in `appSittings` (L2.05 ng/nk, L2.11 ing/er, L3.03 o_e/u_e/e_e, L4.04, L4.07, L4.11) are consistent with the plan; I did not recompute the sound counts.

**Claim "313 distinct targets with at least 2 one-sound misreadings with a word clip".** I could not reproduce it. Using the `cell` field (no `+`) and a `w:<word>` key in `audio_index.json` I get **334, all real words** (338 made-up targets matches). The 21 difference may be a different definition of "one-sound". The plan must name the script, or the 313 is only trusted.

**Day limit.** M3c text and Open Question 4 say "Track A meets at most 2 new sounds a day", but section 1.1 lists six L2 to L4 sittings that bring 2 to 4 new sounds for Track A. The rule (a 3 or 4 sitting is allowed first of the day, then closes it) is fine; the sentence "at most 2" is not true. Next-day warm-up uses `born` = yesterday: a child who skips a day gets no warm-up. Use "the most recent earlier day with new items".

### M3 exit tests

| Part | Runnable? | Fix |
|---|---|---|
| M3a | Yes. Golden file of 30 words is concrete | Add the 30 words to the plan or say they are written by the builder from `lexicon.json`. "play number unchanged" is a test that cannot fail (see size gate). Replace with "the new chunk is a separate file and its gzip size is printed". |
| M3b-1 | Yes. | Remove "last released tag" (no tags). Replace with "CI compares `VERSION` in `db.js` with `VERSION` on `origin/master~` and fails if lower". |
| M3b-2 | Mostly | "median write under 2 ms on the CI laptop": there is no CI laptop and a runner is noisy. Rewrite: "median printed; fails only above 10 ms on the runner; the real number is the phone check". Also fix the timeout/`judged` contradiction. |
| M3b-3 | Needs a file that does not exist | `tests/graded_marks.json` is not given; list the marks (`l1-pick`, levelcheck, attack, check, blend, mastery, review mark names) or say "builder greps `mark(` and the owner signs the list". Name the driver (`tools/drive_m0.py`? engine-compat `drive_*.py`?). |
| M3c | Yes (Playwright `timezoneId` and `page.clock` exist) | Define "third new-sound sitting" per track with named lesson ids. |

**Verdict M3: NOT YET.** Blocking: `skills` record shape; `learner.js` owner; the `!r.judged` line; x/qu mapping; the tag-based test; the 313 vs 334 gap. M3a, M3b-1 (after those) and M3c are the closest to ready.

---

## 4. M4 to M12 (only things wrong or impossible)

- **M8** says the teacher "can type a short nickname". `tools/check_finch.py` blocks any text input a child can reach outside Sound it out. It must be amended for M8 (grown-up area only), same as the plan already says for M12b's fetch.
- **M11** says "an offline miss gets a small You are offline page". Today `sw.js` answers every failed navigation with `./index.html` (line `c.match('./index.html')`), so the offline page needs a worker change that the plan does not list.
- **M12a** puts the 16.9 MB Whistle file in the repo and says it is "excluded from the size gate". Fine for the gate, but it also lands in every `git clone` and in the 105 MB `dist/` that is uploaded each deploy; say it.
- **M5 / M1b / M2 River budget order** (see section 3): the budget is "before M5" but M1b and M2 already need new voiced lines. This is not a direction-depth detail; it is an ordering error.
- **Section 7 / M6a:** `robots.txt` is correctly omitted, but `sitemap.xml` under a project path can only be submitted inside a verified Search Console property; the plan says verification is "not blocking" but the sitemap is then invisible. Not wrong, but do not count on it.
- Section 13 sums add up (about 54.5 phone, about 66.5 with big screen). No impossible items found in M4, M6, M7, M9, M10.

---

## 5. Remaining corrections, ranked

1. `build.manifest: true` breaks the worker and the build id: keep `'asset-manifest.json'`.
2. `facts.py` fails on its own repo (`landing.js:100` "14 lessons", `README.md:98` "about 105 MB"): fix patterns and say how each fact is computed.
3. M1a exit 4 never activates build B: close all pages and wait for `registration.active`.
4. M1a exit 5 uses `page.route`, which cannot see worker traffic: use a hanging server.
5. No tags exist, so the "VERSION not lower than last tag" test cannot run: compare to `origin/master`.
6. Move cache entries one by one; copying 78 MB and then deleting doubles storage on cheap phones.
7. Name the Playwright package and runner for `.spec.mjs`, create `tests/`, widen vitest `include`.
8. Write the full list of new CI steps (facts, offline, two-builds, no-overlay).
9. River lines for M1b and M2 have no budget before M5: decide silent or pay.
10. `skills` store record shape and `learner.js` owner are undefined.
11. `session.js:104` `if (!r.judged) return;` contradicts "timeouts give an event".
12. M2 hook point, sittings that get My turn, blob playback function in `audio.js`: name them.
13. Progress-line rule for lessons with no new letters.
14. Wrong-colour token: three files define it; name the one and keep `style.css:312` on `--oops`.
15. Say a first-time visitor's first page is not cached by the worker (no `clients.claim`), and bound the "stuck on old worker" case.
16. Fix the "hot-fix reaches phones only after windows close" sentence: page code updates on next load.
17. Archive `port-sound-out` as well as `wip/m2`; say `--force` or commit for the worktrees.
18. 313 versus my 334: name the script.
19. "Track A meets at most 2 new sounds a day" is false for six L2 to L4 sittings; reword.
20. Second tile or letter try is informed: give it zero evidence weight.
21. Placeholder `__SG_BUILD__` position and a "none left in dist" check; add `index.html` to the hash.
22. Size-gate test must use incompressible bytes; add baseline's first value.
23. `x` and `qu` skill mapping.
24. Amend `check_finch.py` for M8 typing.
25. M11 offline page needs a worker change.
26. Next-day warm-up: use "most recent earlier day", not literal yesterday.

---

## 6. Verdicts

| Milestone | Verdict | Blocking items |
|---|---|---|
| **M1a** | **NOT YET** | manifest setting (1); facts patterns (2); exit tests 3, 4, 5, 6, 7 as written; no tags (5); CI step list and Playwright runner (7, 8); storage-doubling migration (6) |
| **M1b** | **NOT YET** | River lines with no budget (9); wrong-colour token file (14); manifest screenshots, face asset, `check_words.py` screen paths, schema |
| **M2** | **NOT YET** | hook point and sitting list; new voiced lines (9); blob playback in `audio.js`; empty-letter progress line; no named driver for DOM checks |
| **M3** | **NOT YET** | `skills` record shape and `learner.js` (10); `!r.judged` (11); x/qu (23); tag test (5); 313 vs 334 (18). M3a, M3b-1 and M3c are close once these are answered |
