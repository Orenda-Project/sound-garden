# Picture gaps (written before anything was generated)

Method: `public/img/words/pictures.json` (512 concepts, 112 of them story scenes) against `engine/content/lexicon.json` (1694 real words) and the audio index. Where a picture is used: meet-a-sound anchors, oral and tap-gate rounds (Track A shows pictures, never the printed word), Sound it out (real words of 3 to 6 letters that have a picture and a clip), Practice hub choices, listen stories.

Rule kept: a picture never appears beside a printed word the learner has not read yet. A new picture only widens what Track A may show as a picture-only choice. `pictures.meta.json` keeps the "ambiguous" flag, so none of the new words are marked ambiguous (a child would name each one the same way).

## 1. Words with a clip but no picture
1044 real words of 3 to 6 letters have audio and no picture. Most are not drawable on purpose: names (Sam, Amina), verbs without a clear scene (get, let), function words, plurals and past forms (cats, jumped), abstract words (class, quiet). Picturable concrete nouns that a learner meets, in the lesson where the word first appears:

| word | lesson | why it matters |
|---|---|---|
| mop | L1.05 | Level 1 word that Sound it out cannot offer as a picture |
| mug | L1.07 | same; the cup picture exists, "mug" is its own word |
| fog | L1.09 | weather word taught with no picture |
| van | L1.11 | Level 1 vehicle word |
| wax | L1.12 | Level 1, x sound |
| mud | L1.14 | Level 1 check word |
| flag | L2.06 | blend word |
| rock | L2.06 | blend word |
| twig | L2.13 | blend word |
| cape | L3.01 | long-a word, first of its lesson |
| tape | L3.04 | long-a word |
| smoke | L3.03 | long-o word |

These 12 are the ones proposed (review page `index.html`). Everything else on the list stays without a picture on purpose.

## 2. Places in the product where a picture is missing or weak
- Landing hero (360x640 and 412x915): text and clouds only, no picture of a lesson or a word. A phone visitor never sees what the app looks like. The three app screenshots in `public/img/site/` are used lower down. Weak.
- Share image `public/og.png` (1200x630): the seed mascot with a plain face and a flat green hill. No word pictures, so it does not say "reading". Weak. (Mascot art stays exactly as it is; only the surroundings could change.)
- Practice hub empty state ("Play your first sounds with Sprig"): text only. Weak but fine; no new mascot art allowed, so a few existing word pictures would be the quiet option.
- Grown-up area, Teach page, print pages: no pictures. Print pages are black and white on purpose (cheap printers). Teach header has the sun scene. Fine, no gap.
- Level 5 to 7 practice: text lessons for older readers; no picture needed.
- Offline and error screens: text only; fine.
