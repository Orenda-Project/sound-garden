# Sound refresh 2026-12-15: Sound Out clips into Sound Garden

Source: Sound Out branch `audio-refresh-2026-12` (head 97e7b16f), `content/audio_index.json` keys `ph:<sound>:pure`. Approved by Kamal's ear only; **a teacher listen on Sound Garden is still owed** (Sound Garden rule).

Old state is kept: branch `archive/master-before-sound-refresh-2026-12-15` (master c70ab0c), the old `.ogg` files are still in `public/audio/`, and old clip to new clip is in `replaced_clips.json` (36 sounds) and `replaced_clips_gpl.json` (4 sounds).

Cache: clip files are cache-first in `sg-v1` by URL. Every replaced sound has a new clip id, so a new URL, so it is fetched fresh. `audio_index.json` is bundled into the app, so the build id (and the service worker) changes with this release.

## GPL-derived clips (own commit, revert it to drop them)
ay, ow, oy (Kaggle phoneme set, GPL-3.0, origin unknown) and uh (the owner-chosen `new2` is Kaggle UH through OpenVoice). Commit: "port 4 GPL-derived sounds". `uw` is NOT GPL: the chosen `new` is a teacher word (Shoe), converted.

## Not ported (leave Sound Garden clip as is): ao, aa-r, f (no ear-correct take; need a teacher recording)

## ReadingCraft
None of the 40 ported clips is made from ReadingCraft audio (Sound Out kept it as a local comparison clip only). The file list shipped in `public/audio` was not changed except for the 40 added files.

## Credits still to write in About/NOTICE (not done here)
CC BY-SA 3.0 Wikimedia Commons: th, dh. CC BY 4.0 Chaski: ch, j.

## Per sound
| sound | old clip | new clip | action | source |
|---|---|---|---|---|
| a | 52d84a5164bf | 519279125e9d | port | teacher recording, voice-converted |
| aa-r | 5af9ae05963a | e397c49627ae | skip-needs-recording | n/a |
| ao | 93d601c56f39 | 7c299488ab1f | skip-needs-recording | n/a |
| aw | 9c6fd23a2b23 | f335bf320ecd | port | Sound Garden's own old clip, voice-converted to River |
| ay | 6a0d8f1a74ab | 8e4e76f56174 | port | Kaggle phoneme set (GPL-3.0) |
| b | 8133a08dd804 | 449ddab9c474 | port | teacher recording, voice-converted |
| ch | 1ce029e5e747 | ee96238828fe | port | Chaski corpus (CC BY 4.0, credit needed) |
| d | 5c7242121811 | d1b69d845fa4 | port | teacher recording, voice-converted |
| dh | 00c083a32e26 | 5690208b2fd9 | port | Wikimedia Commons IPA clip (CC BY-SA 3.0, credit + share-alike) |
| e | cfe342b8c102 | 41fda83f0d72 | port | teacher recording, voice-converted |
| eh-r | ba6c4e1643cf | e8b274d64a2c | port | Sound Garden's own old clip, voice-converted to River |
| er | aa5ff4693397 | f326c0d89af7 | port | Sound Garden's own old clip, voice-converted to River |
| ey | a127212e94e4 | d55d4f743147 | port | Sound Garden's own old clip, voice-converted to River |
| f | bb5784bccae5 | 90bb59d2a986 | skip-needs-recording | n/a |
| g | d4978552b1cc | acc78f57d211 | port | teacher recording, voice-converted |
| h | 58a3803cdd0d | 421990bf70f4 | port | teacher recording, voice-converted |
| i | 31dd777bfce2 | 3a2284076934 | port | teacher recording, voice-converted |
| iy | 66f8426cbd66 | a428f354f6d7 | port | Sound Garden's own old clip, voice-converted to River |
| j | 20c20c77ba4e | 912c6c217dc3 | port | Chaski corpus (CC BY 4.0, credit needed) |
| k | b3fe3cc00ab1 | fa3a7ddb3b7d | port | teacher recording, voice-converted |
| ks | 1f72be9a285a | 258f328c2ed3 | port | teacher recording, voice-converted |
| kw | 9ec9c3df8dfb | ccafb977a328 | port | Sound Garden's own old clip, voice-converted to River |
| l | 9243fd257ab7 | 1d1cf9855e48 | port | teacher recording, voice-converted |
| m | 2c841f798461 | 766fd4b3b8f9 | port | teacher recording, voice-converted |
| n | c9e74564af78 | 30c12cb9f68f | port | teacher recording, voice-converted |
| ng-k | de2101afbc76 | 20a602710dba | port | Sound Garden's own old clip, voice-converted to River |
| ng | 9d9044cca24c | dd38750709c7 | port | Sound Garden's own old clip, voice-converted to River |
| o | 2456f5b94da1 | b00411dbc8c0 | port | teacher recording, voice-converted |
| ow | ed93e3db9ae7 | 6b8a7e0b83cf | port | Kaggle phoneme set (GPL-3.0) |
| oy | 9c4a6cef9cd5 | 8201ea8908d6 | port | Kaggle phoneme set (GPL-3.0) |
| p | e37be8c706c1 | 57bd0b75a07b | port | Sound Garden's own old clip, loudness gain only |
| r | 64c3ea891a1e | 63f5c4e7adca | port | teacher recording, voice-converted |
| s | 8ca2cc972d5d | 96fda6b33785 | port | teacher recording, voice-converted |
| sh | 960755e5c660 | 7fca20810827 | port | Sound Garden's own old clip, voice-converted to River |
| t | 95f53a881723 | 21a6e8855109 | port | teacher recording, voice-converted |
| th | c43cfe006552 | 43f7fcd6bb5d | port | Wikimedia Commons IPA clip (CC BY-SA 3.0, credit + share-alike) |
| u | 74529fe33b06 | ec2cf9cba868 | port | teacher recording, voice-converted |
| uh | d424b2a745c7 | db29a3b1101b | port | Kaggle phoneme set (GPL-3.0) |
| uw | 2239290c612d | 7ef8d6db0dcb | port | teacher word recording (Shoe), voice-converted |
| v | 4f2b11d2a26c | 1aecf28d4884 | port | Sound Garden's own old clip, loudness gain only |
| w | 43f42768e5d8 | 4630e1faf9b2 | port | teacher recording, voice-converted |
| y | 48ede4e01e54 | 03e5dec8c277 | port | teacher recording, voice-converted |
| z | caf78c4e4b6e | c1b3f5a88413 | port | Sound Garden's own old clip, voice-converted to River |

## Follow-up: where the new sound clips play (PR after #13)
New key `ph:<id>:lone` = the new clip (same file as `ph:<id>:pure`) for the 40 ported sounds (maps in `lone_keys.json`, GPL four in `lone_keys_gpl.json`). The bare `ph:<id>` is the short blend clip and was NOT changed.
Play the new clip (one sound presented alone): Sounds chart and Hear tile on the landing page (sound, then the word clip), first-run flow, meet-a-sound, warm, spell, hear, teach, guide, L1 oral preview and choice cards, L1 mastery, L1 review, practice sound chip, helper, home plant.
Still on the old short blend clips, new-voice short versions not made yet: blend, read, tricky, gate, attack, sayit and sayit-split, L1 oral segmenting, My turn word walk.
