# M1b build spec: what people see first (the parts that need no new audio)

Source: PLAN-v6 section M1b (checked on paper). Where the code disagrees, the code wins; those places are marked **Code differs**.
Out of scope here: new recorded lines, the lesson step loop, `session.js`, `audio.js`, the database, `public/sw.js`, the in-app-browser bar, the older-child card, the L5 to L7 label, `check_words.py`.

## 1. Install as an app
- `public/manifest.webmanifest`: `orientation: "any"` (was `portrait`), `id: "./"`, `scope: "./"`, `start_url: "./#/play"` (all relative, so they resolve under `/sound-garden/`), icons split into `any` and `maskable` (192 and 512 each).
- **Code differs:** the plan says to make separate maskable icons. The shipped icon already keeps its picture inside the central 80% circle with plain background to the corners, so the maskable files are the same pixels under their own names. The test checks the corners.
- `src/install.js`: one listener for `beforeinstallprompt` (started in `main.js`, before the first route, because the event can fire early), `appinstalled`, and standalone detection. The Install button shows only while the browser offers install. Placement: the grown-ups page (`#/teach`, card "Put it on this device"), always with a plain fallback line ("open the browser menu and choose Install app or Add to Home screen"); and the landing hero, button only, nothing shown when not offered.
- Service worker untouched. Its install list names `manifest.webmanifest` and `icon-192.png`, both still exist. The build id is a hash that includes the manifest, so a new build id follows by itself.
- Landscape: the engine keeps its phone-width column centred; layouts are checked at the sizes below.
- Not done: the two 1080x1920 store screenshots and the iPhone picture sheet from the plan.

## 2. No red on a wrong pick
- One token set `--miss`, `--miss-tint`, `--miss-text`, `--miss-edge` defined once, in `engine/app/src/garden.css`. `--bad` now points at `--miss`.
- **Code differs:** the plan's line numbers are stale. `garden.css` already overrode the coral with a brown-orange, `tokens.css` still defines red in two blocks, and `--bad` (used by `.slot.wrong`, mastery rows, the level check) still resolved to the red. Also found: `session.css` had its own wrong colour and a second shake (`ss-shake`), `levels.css` a third shake (`nope`) on a wrong tap in "attack", `meetsound.css` a wrong colour, `path.css` the "Oops" label.
- All of those now read `--miss*`; shakes and the "Oops" label are removed. Kept on purpose: `--oops` itself (used for the third option button, `style.css:312`, the grown-up gate message and the guide's "don't" list, none of them a wrong pick), and the red heart on tricky words.
- Test: `tests/test_wrong_pick.py` makes a real wrong pick in the first-run mini-lesson on both tracks in a production build and checks computed style: no animation, no "Oops" text or pseudo-content, no red/orange colour, border, shadow or outline on the wrong card or its children. A source test checks one definition and no shake keyframes. Verified to fail on the old CSS.

## 3. Link previews and search basics
- `public/og.png` 1200x630 (about 50 KB) from `tools/make_og.py`: the existing seed icon, sky, hill, the site's own fonts. No new mascot.
- `index.html`: canonical, `og:url`, `og:image` (+size, alt), `og:site_name`, `twitter:card` summary_large_image and image, all absolute `https://orenda-project.github.io/sound-garden/...` (a preview crawler needs absolute URLs; they include the base path).
- `public/sitemap.xml`: the site, and the two print pages. No `robots.txt` (the site lives under a path; a robots file there would not be read).
- Test: tags present, image size, every sitemap URL maps to a file in the build, served under a `/sound-garden/` prefix.

## 4. QR card and start sheet
- `tools/make_print.py` writes `public/print/qr-card.html` and `public/print/start.html`: real pages, black on white, `@page A4`, buttons hidden when printing. The QR is made locally with the `qrcode` package and inlined as SVG with a 4-module quiet zone. It points to `https://orenda-project.github.io/sound-garden/#/play`. No call to any other site.
- **Code differs:** the plan says PDFs (A5 card, A4 sheet). The brief asks for pages in the site that print on one A4 page, so HTML is used; no PDF library goes into the repo. Both are linked from the grown-ups page.
- Test: Chromium prints each to PDF and it has exactly one page; the rendered QR is decoded with OpenCV and equals the play link; the HTML has no external URL. CI regenerates and fails on any diff.

## 5. Screens
`plan/falou-gauntlet/m1b-screenshots/`: landing, grown-ups page (fallback and button), wrong pick, both print pages, from a production build at 360x640, 412x915, 600x960, 800x1280, 1440x900 and landscape 640x360, 915x412, 960x600, 1280x800.

## Review fixes (PR 4 review)
1. **Sideways phones.** `engine/app/src/short.css` (loaded last, `@media (max-height: 450px)`): thin lesson header, no big companion; question left and answers right; worked examples (listen, then pick) in two columns; scenes (who is reading, meet Sprig, welcome, home top) picture left and controls right; short banner on the track B home; smaller celebration. Screens that still do not fit (the "We did it" step and the end-of-sitting screen) keep their Next / Keep going button pinned to the bottom of the window (`position: sticky`). `tools/check_short_viewport.py` walks the first run and L1.01 on both tracks and checks every primary control is in view at scroll 0 or pinned; `tests/test_short_viewport.py` runs it at 640x360 and 800x360. Not covered: Levels 2 to 7 screens, the Practice hub and Sound it out (the same rules apply; they were not walked).
2. **Wrong tiles.** `garden.css`: tiles, chips and slots get a 3 px ring of `--miss` and a round cross mark; option cards get the mark too. The tile stays at full strength when disabled.
3. **Text on cream.** `--bad` (text only) is now `--miss-text` (9:1).
4. **Sitemap.** The two noindex print pages are removed.
5. **Offline.** The service worker is not changed, so the print pages are not cached; the grown-ups page says printing them needs a connection.
6. **Focus.** The install button on the grown-ups page had no ring; it has one now (4 px dark, white halo). The new links and the landing button already had a 3 px ring; tests cover all four.
7. **Landing at 360 px.** Heading balanced and "a time." joined, hero taller on phones so the Install button clears the flowers. Print address kept in one piece, scaled to the screen.
