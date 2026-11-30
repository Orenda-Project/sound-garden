# M1a build spec (verified by running the code, 2026-11-30)

Source: PLAN-v5.md section M1a and critic-r4-build.md. Where the plan and the running code disagree, the code wins; every such case is in section 2.
Base: master after PR 1 (`m1a-ci-green`: CI installs playwright; CI green).

## 1. What was verified in the running code

| Check | Result |
|---|---|
| Cause of red CI since 2026-10-16 | `check_ph_keys.py` imports `engine_compat`, which does `from playwright.sync_api import Page`; ci.yml never installed it (`ModuleNotFoundError`). Fixed in PR 1. |
| All nine CI steps, locally, master code | pass (size 98 KB landing, 112 v2 keys, 108 lessons + 7 PDFs, 33 vitest tests) |
| `public/sw.js` on master | one cache `sg-v1` for code and media; `install` calls `skipWaiting()`; `activate` deletes every cache not named `sg-v1` (other sites on the shared origin included) and calls `clients.claim()`; page code is network-first with no timeout. |
| Where the worker is registered / prefetch sent | `src/main.js:11` (production only); `src/play.js` `prefetchCore()` posts `{type:'prefetch'}` to `reg.active`. |
| `vite.config.js` | `build.manifest: 'asset-manifest.json'` already set (the critic is right: do not change it; `sw.js` and the stamp read `dist/asset-manifest.json`). |
| `engine-overlay/` | 10 files, all byte-identical to `engine/app/src/` (`cmp`). No `*.test.js` inside. References: `vite.config.js:10`, `tools/check_audio_complete.py:78`, `README.md:57,78`, `tools/engine-compat/patch_hatch.py:2`, `engine/app/src/onboarding.js:43`, `tools/sync_engine.py` (whole file). No sixth file. |
| `#/play` first-load size on master | 605,531 bytes gzip in 21 files (plan said 560 to 600 KB: right). Landing 100,492 bytes. Nested dynamic chunks (L5-L7 sessions, attack screen, shims): 51 files, 173.7 KB, not gated. |
| Home screen marker | `scene-home` (garden Home) or `b-home` (Track B Home) on the element passed to `app.onScreen` (`engine/app/src/main.js:39`, `home.js:46,73,82`). |
| `tools/check_offline.py` before | counted `/audio/` entries in `sg-v1` (still the right name for media). |
| Facts | sounds 43; lessons 108; levels 7; distinct clip ids 7,909; `public/audio/*.ogg` = 7,952 files, 43 of them not in the index (orphans of the replaced sounds, shipped to `dist/`; audio is not touched here). |

## 2. Where the plan was wrong or unsafe against the code

1. **Audio MB.** The plan's rule (sum of bytes / 1,048,576, rounded) gives **62**, not 78. README's "78 MB" is `du` disk blocks (78) not bytes (62.1 MiB). The plan said "du gives 78 either way": false. Rule kept as the plan states it; README corrected to 62 (and 7,925 to 7,909).
2. **Cache-name collision on update.** The old worker's `activate` deletes every cache that is not `sg-v1`. That only runs when an old worker activates, so a new `sg-code-*` cache is safe while the old worker is active. Kept, but it is why the new code cache must never be created by a page of the old worker: only the new worker creates it.
3. **`pip install pytest==8.3.4`**: the version here is 9.0.3 and passes; pinned to 9.0.3 (plan said pick the current one).
4. **Node 22** in ci.yml: not changed. Vite 8 runs on Node 20 and CI is green on 20; no reason to change it in this PR.
5. **Plan exit test 4/7 wording** ("close every page; open a new page; poll"): in Chromium a page opened right after the old windows close can still belong to the old worker, so one attempt is flaky (seen once in 8 runs). The tests close, wait 3 s, open, poll 10 s, and repeat up to 4 times: the same thing a person does.
6. **`registration.active.scriptURL` cannot tell builds apart** (same URL for every build). The tests use the cache names (`sg-code-a`/`sg-code-b`) and the activate step's removal of old entries from `sg-v1`.
7. **Test server detail:** `http.server` answers `If-Modified-Since` with 304, which hides a changed `sw.js` when file times are out of order; the test server always sends 200 (real GitHub Pages uses ETag).
8. **Vite plugin and `--outDir`:** the stamp plugin must resolve `build.outDir` with `path.resolve` (an absolute `--outDir` broke `join`). A missing `dist/sw.js` now throws instead of silently skipping.

## 3. Left out of this PR (and why)

| Item | Why |
|---|---|
| Deploy only after CI (new `deploy` job, delete `pages.yml`) | Not testable before it merges (it needs a push to master and the github-pages environment); the task asked for it only if small and safe. `pages.yml` today deploys on every push to master, independent of CI. Left as a one-PR change for after PR 1 and PR 2 are merged. |
| Archive and delete branches / worktrees, tags | Destructive and touches other agents' worktrees; not asked. |
| Stale notes (`audio_needed_l5_7.json`, `kit.js:6`, `TODO.md`, `PROGRESS.md`) | Not in this PR's scope; no behaviour change. |
| Node 22 | see 2.4. |
| `check_db_version.py` | belongs to M3b-1. |

## 4. Changes (file and place)

| File | Change |
|---|---|
| `public/sw.js` (rewritten) | `const BUILD = '__SG_BUILD__'` (line 9; the token appears once). `MEDIA = 'sg-v1'` kept by name and never deleted, never copied. `CODE = 'sg-code-' + BUILD`. Install: precache shell (`cache: 'reload'`) and every file in `asset-manifest.json` into `CODE`, count failures, store the count at `/__sg/precache-failures`. No `skipWaiting()`, no `clients.claim()`. Activate: delete only caches starting `sg-code-` that are not current; then delete from `sg-v1`, in batches of 50, entries that are not media and look like old code (`/assets/`, `/`, `.html .json .webmanifest .js .css .png .woff2`). Fetch: media regex (`/(audio\|img\|practice)/` or `.ogg .webp .pdf`) cache-first in `sg-v1`; `/assets/` and `.woff2` cache-first in `CODE`; everything else network-first with `cache: 'no-cache'`, a 3.5 s race against the cache. Messages: `prefetch` writes to `sg-v1`; `activate` calls `skipWaiting()` only if at most one window is open at the origin. |
| `vite.config.js` | plugin `sg-stamp-sw` (`closeBundle`): replaces `__SG_BUILD__` in `dist/sw.js` with `SG_BUILD_ID` or the first 10 hex of SHA-1 over `asset-manifest.json`, `index.html`, `manifest.webmanifest`, both icons and the unstamped `sw.js`. Drops the `engine-overlay` test glob. |
| `src/swupdate.js` (new), `src/play.js` | At Home (`scene-home`/`b-home`) with a waiting worker: post `{type:'activate'}`; on `controllerchange` reload Home (only for a page that was controlled and is at Home). Also `reg.update()` at Home at most every 10 minutes, so a long-open tab finds new builds. |
| `tools/check_sw_stamp.py` (new) | fails if the placeholder is left in `dist/sw.js` or the stamp is not a safe cache-name part. |
| `tools/check_offline.py` | also checks one `sg-code-*` cache with more than 10 `/assets/` files (media count stays on `sg-v1`). |
| `tools/size_budget.mjs`, `tools/size_baseline.json` | the `#/play` first load from `asset-manifest.json` (index.html entry and its static imports; `src/play.js`, its static imports and its direct dynamic imports with theirs; their CSS and `.woff2`); gzip level 9 per file; baseline `{landing: 100492, play: 605531}` measured on master; fail above baseline + 10%; nested dynamic chunks printed. Optional `dist` argument. |
| `tools/facts.py` (new) | facts and patterns as in the plan, with `--root` for tests; README fixed to 7,909 clips and 62 MB. |
| overlay | `git rm engine-overlay/ tools/sync_engine.py`; edits to `vite.config.js`, `tools/check_audio_complete.py:78`, `README.md:57,78`, `tools/engine-compat/patch_hatch.py:2`, `engine/app/src/onboarding.js:43` (comments only). |
| `.github/workflows/ci.yml`, `package.json` | install pytest and chromium; new steps after vitest: `facts.py --check`, `test ! -d engine-overlay`, `check_sw_stamp.py`, `check_offline.py`, `pytest tests`. `npm run gates` also runs `facts.py --check`. |
| `tests/` (new) | see section 5. `tests/fixtures/sw-old-v1.js` is master's pre-M1a worker, verbatim. |

## 5. Exit tests and how each is run

Run all: `python3 -m pytest tests -v` (needs `pip install playwright==1.62.0 pytest==9.0.3` and `python3 -m playwright install chromium`; builds `a`, `b` with `SG_BUILD_ID`, audio linked not copied).

| # | Test | Proves |
|---|---|---|
| 1 | `tests/test_sw_caches.py` | Old worker (fixture) active, `sg-v1` holds code, 440 real clips, 3 seeded media entries, a seeded `/assets/` entry; `other-site-cache` seeded. Deploy b; nothing deleted while the new worker waits. Close every window; after takeover: the 3 seeded media entries and every clip are still in `sg-v1`, the old code is gone from `sg-v1`, `other-site-cache` is untouched, `sg-code-b` exists with 0 precache failures. Then offline: landing, `#/play`, `#/teach` open and kept audio is served from the cache. (a), (b), (c) of the brief. |
| 2 | `tests/test_sw_two_builds.py::test_open_lesson_keeps_old_code_then_close_all_updates` | With a lesson open, b waits 6 s, no takeover, no reload, `sg-code-a` still there; close all windows; b active, `sg-code-a` removed; offline, 5 cached clips still return 200. |
| 3 | `tests/test_sw_two_builds.py::test_home_takes_the_new_worker_live` | At Home, b takes over by the page's own message and the page reloads to Home on new code; only `sg-code-b` remains. |
| 4 | `tests/test_sw_timeout.py` | A server that never answers `index.html`/`*.json`: `#/play` renders in under 5 s from the copy; then offline. |
| 5 | `tests/test_size_gate.py` | Scratch copy passes and prints both numbers; 120 KB of random bytes in the content chunk fails with `FAIL play`. |
| 6 | `tests/test_facts.py` | Clean on the repo; "109 lessons" planted: exit 1 naming the file and line; `index.html` sentence removed: exit 1 naming the missing pattern. |
| 7 | CI steps | `check_sw_stamp.py`, `check_offline.py`, `test ! -d engine-overlay`, `facts.py --check`, `size_budget.mjs` run on every push. |

Not verifiable here: a real low-end Android phone (storage pressure, Chrome killing the worker, Play Store webview), and the first real deploy of the new worker to devices that hold the old one (the tests use the pre-M1a worker file, not a real device).

## 6. Revision after independent review (changes since the first push)

The review found four ways the first service worker could leave a device worse off. Each fix has a test that was written first.

| # | Problem found | Fix (file) | Test |
|---|---|---|---|
| 1 | Install swallowed precache failures; a half-filled code cache could go live and `activate` then deleted the complete old code from `sg-v1`. | `public/sw.js` install is all or nothing: any failed file (or manifest) throws, the half-filled cache is deleted, the old worker stays in charge. `/__sg/precache-failures` is written last (`0` = complete). | `tests/test_sw_precache_fail.py`: one new file out of ~75 answers 503; the worker ends `redundant`, no `sound-garden-code-*` cache, old code and audio untouched, offline still works. |
| 2 | Leaving Home between the takeover message and the takeover left old code under a new worker that had deleted the old chunks. | `activate` deletes nothing. Cleanup is a message (`{type:'cleanup'}`) sent by a page that runs the new code (never by a page that lived through a takeover), ignored while another build is installing or waiting. Old hashed chunks are served from older code caches and `sg-v1` until then. A takeover away from a safe moment sets `pending`; the page reloads at the next Home (`src/swupdate.js`). | `tests/test_sw_leave_home.py`: takeover inside a lesson; no reload, the lesson stays, an old lazy chunk that the new server no longer has still returns 200; back at Home the page reloads, old caches are cleared. |
| 3 | `no-cache` fetch on every launch: a round trip each time, 3.5 s of white on a dead link. | Pages and JSON: stale-while-revalidate (copy at once, background refresh with `no-cache`); no copy means the network. The 3.5 s race is gone. A new page reaches the device on the next load; a new worker by the browser's own update check. | `tests/test_sw_timeout.py`: dead link, slow (2.5 s) link and offline all render `#/play` in under 1 s; one online visit refreshes the copy and the next load runs the new page. |
| 4 | Recovery lever lost: a build that never reaches Home could be replaced only by closing every window. | `src/main.js` starts `boot()` in `src/swupdate.js` on every page: the takeover is offered at any page that is not the lesson app (landing, teacher), and a 15 s boot watchdog offers it if the lesson app never shows a screen. | `tests/test_sw_recovery.py`: a build whose app throws on start is replaced by a fixed build, in one window that is never closed. |
| 5 | `sg-code-` is a thin prefix on a shared origin. | Prefix `sound-garden-code-`. `sg-v1` keeps its name. | all cache assertions use the new prefix. |
| 6 | Weak tests. | `close_all_then_reopen` retries replaced by an explicit wait on the worker itself through the DevTools protocol (`SwWatch`: waits for status `installed`, `activated`, `redundant` from a blank page that is not a client). A second-window test and a slow-link test added. | `tests/test_sw_recovery.py::test_second_window_blocks_the_takeover_and_nothing_reloads`; `test_sw_timeout.py::test_slow_but_alive_link`. |

Choices and limits: the takeover message still needs at most one open window (two windows: it waits and nothing reloads, the update comes when all close); a build never reaching a safe moment with two windows open still needs close-all. Install now fetches ~75 files and any one failure delays that build until the browser retries on a later visit. Files that are already in the browser's HTTP cache (same hashed name) are not fetched again, so a test of a failing install must use a file the device has never fetched (`bextra`). Section 2.5 above is superseded by item 6. Section 4's description of `activate` and of the fetch rules is superseded by this section.

## 7. Second review round

| # | Problem | Fix | Test (fails without the fix, passes with it) |
|---|---|---|---|
| 1 | Stale-while-revalidate wrote the new `index.html` into the running build's cache before its worker had installed; if the install kept failing, the new page's entry chunks were never cached and the play page was blank offline once the browser's HTTP cache expired. | `public/sw.js`: the page shell (navigations, `*.html`, the root) is served from the running build's own copy and never overwritten; a new shell arrives only with its worker's all-or-nothing precache. JSON and manifest keep stale-while-revalidate. Only the app's own root falls back to the cached `index.html`. | `tests/test_sw_blank_offline.py` (build `bnew`: new chunk names, install fails; one online visit; HTTP cache cleared; offline `#/play` must render). `test_sw_timeout.py` changed test: a changed page now arrives with its worker, after the takeover. |
| 2 | Cleanup could remove old chunks from under a second window still on old code. | `cleanup` runs only when the asking window is the only window open. (Cost: with two windows open cleanup is skipped; it runs the next time one window starts alone.) | `tests/test_sw_cleanup.py::test_second_window_on_new_code_does_not_clean_up_under_a_window_on_old_code` |
| 3 | Three tests passed with their guard removed. | `test_sw_leave_home` clears the HTTP cache before fetching the old chunk; `test_cleanup_never_deletes_the_cache_of_a_waiting_build` covers `registration.waiting \|\| installing`; `test_page_that_lived_through_a_takeover_does_not_ask_for_cleanup` covers `!stale`. | Mutation runs (guard removed, only the targeted test fails): old-chunk serving removed fails leave_home; waiting guard removed fails the waiting-build test; `!stale` removed fails the lived-through test. |
| 4 | `window.__sgWatchdogMs` shipped as a test knob. | Removed; the watchdog is a constant 15 s. `test_sw_recovery` waits for the real 15 s (up to 45 s). | `tests/test_sw_recovery.py` (passes without the hook). |

Test helpers added: `rehash()` and `set_build_id()` (a real "next deploy" with new hashed names), build variant `bnew`, `clear_http_cache()`. A page that is itself the only window and stale is the only case where `!stale` matters (a second window is blocked by item 2), so that test starts a single window.

