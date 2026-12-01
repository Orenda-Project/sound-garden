"""SOURCE of the not-yet-listed lessons (engine/content/pending/). Edit THIS file, then run `python3 tools/build_pending.py`; never edit
the generated JSON by hand. Written for Sound Garden (course: synthetic phonics, General American, sounded r). 17 lessons that sit between
live lessons (id L4.04.1 = after L4.04). They are NOT in the live lesson path: no audio exists for them yet (see
plan/falou-gauntlet/audio-needed-new-content.json); the owner approves the audio by ear before any lesson is moved into a levels bundle.

What is new and what extends the live course (checked against engine/content/levels/L4.json):
  * ure is the only sound the live course never touches.
  * L4.04.1 (ear), L4.11.1 (zh) and L4.12.1 (schwa) EXTEND live lessons: live L4.04 already teaches ear and eer (near, deer), live L4.11 already has sion = /zhun/
    (vision) and live L4.12 has the schwa as one rule line. Those three hold only what the live lesson does not (ere/ier; naming zh and its other spellings;
    schwa practice and the weak-uh clip). They repeat none of the live words or stories.

Per lesson:
  id, after            id sorts between live lessons (L4.04.1 is after L4.04 and before L4.05)
  pairs                NEW letter-sound pairs this lesson teaches: (grapheme, 'ARPABET PHONES'[, pid]). A word may use only the pairs the live course taught
                       by `after` (engine/content/gpc.json full.sequence, main sounds only) plus the pairs of pending lessons up to and including this one;
                       a vowel letter may say its NAME only in an open syllable or a taught chunk (tools/pending_align.py open_ok).
  now_regular          live tricky words this lesson turns into regular words
  readings             {word: 'ARPA'} for a word with two readings that both decode here: the lesson says which one it means
  units                what the teach screen shows (one card per spelling-sound)
  groups               T and D sittings: real words to blend, made-up words (pseudo), words to spell
  heart                tricky words with manual alignment: word -> (graphemes, pids, indexes of the surprising graphemes)
  check                real / pseudo / dictation for the lesson check
  sentences, story     read after the sitting; every word is checked in context at this lesson, or is a tricky word taught by then
A made-up word is a plain string (the builder composes its sounds: first sound of each spelling, stress on the first vowel) or (word, 'ARPA').
A lesson whose spelling has three or more sounds gets no made-up words: which sound is "right" would be a guess.
"""

LESSONS = [
    # ------------------------------------------------------------------ u: put / cup (after oo)
    dict(
        id='L3.15.1', after='L3.15', title='u Says Two Sounds',
        goal='Read words where u says the short oo of book instead of the /u/ of cup: put, push, pull, full, bush. When a word does not sound right, try the next sound.',
        newToday='u as the short oo (put, full, push), next to u as /u/ (cup)',
        review='u (cup), oo (book), sh, ll',
        heartLine='put, push, pull, full now follow a pattern.',
        pairs=[('u', 'UH')],
        now_regular=['put', 'push', 'pull', 'full'],
        intro=dict(
            say='The letter u usually says /u/, like cup. But in put, push and full it says the short oo from book. Listen: cup, put. Same letter, two sounds.',
            mouth='For the book sound, round your lips a little and keep your tongue still. For /u/ in cup, the mouth is open and relaxed.',
            note=None),
        rule=dict(title='u has two sounds',
                  text='Try /u/ first, cup. If it is not a word, flex to the short oo, book. There is no rule for which words: learn the family put, pull, push, full, bush, bull.',
                  examples=['cup', 'put', 'push', 'full']),
        units=[
            dict(g='u', kind='grapheme', pid='u', ipa='ʌ', label='u as in cup', example='cup'),
            dict(g='u', kind='grapheme', pid='uh', ipa='ʊ', label='u says the short oo, as in put', example='put'),
        ],
        groups=dict(
            T=dict(new=[], real=['put', 'push', 'pull', 'full', 'bush', 'bull', 'pudding', 'bushy', 'fully'], pseudo=[], spell=['put', 'bush']),
            D=dict(new=[], real=['pushing', 'pulling', 'pushed', 'cup', 'cut', 'rush', 'gull', 'dull', 'bus', 'hush'], pseudo=[], spell=['pull', 'rush']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['put', 'full', 'push', 'cut', 'rush'], pseudo=[], dictation=['pull']),
        sentences=['Put the pudding in the bowl.', 'Push the cart, then pull the rope.', 'The bull is by the bush.', 'The gull sat on the bus.'],
        story=dict(title='The Full Cart', text=(
            'Ben and Meg had a full cart of wood. Ben had to push. Meg had to pull. Up the hill it went, bit by bit. '
            'At the top, a bull stood by a bush. "Stop," said Meg. "Let us rest." They sat on the grass till the bull went back to its field. '
            'Then Ben and Meg ran home with the cart.')),
    ),
    # ------------------------------------------------------------------ o as /u/ (one new sound)
    dict(
        id='L3.15.2', after='L3.15.1', title='o Says /u/: son, come, love',
        goal='Read words where the letter o says /u/ instead of /o/: son, come, love, mother. When a word does not sound right, try /u/.',
        newToday='o as /u/ (son, come, love), next to /o/ (hot)',
        review='o (hot), o_e (home), th, er',
        heartLine='come, some, done, ton now follow a pattern. Still tricky: who, two, of, one.',
        pairs=[('o', 'AH'), ('o_e', 'AH')],
        now_regular=['come', 'some', 'done', 'ton'],
        intro=dict(
            say='The letter o says /o/ in hot. But in son and come it says /u/, like the start of up. Listen: hot, son, come, love. Same letter, new sound.',
            mouth='/u/ is a short, relaxed sound, mouth half open, like the start of up.',
            note=None),
        rule=dict(title='o can say /u/',
                  text='Try /o/ first, hot. If it is not a word you know, flex: try /u/, son, come, love. It is often next to m, n, v or th: month, mother, glove.',
                  examples=['hot', 'son', 'come', 'love']),
        units=[
            dict(g='o', kind='grapheme', pid='o', ipa='ɑ', label='o as in hot', example='hot'),
            dict(g='o', kind='grapheme', pid='u', ipa='ʌ', label='o says /u/, as in son', example='son'),
            dict(g='o_e', kind='split', pid='u', ipa='ʌ', label='o_e can say /u/, as in come', example='come'),
        ],
        groups=dict(
            T=dict(new=[], real=['son', 'ton', 'won', 'none', 'done', 'come', 'some', 'love', 'glove', 'month'], pseudo=[], spell=['son', 'come']),
            D=dict(new=[], real=['mother', 'brother', 'other', 'nothing', 'cover', 'front', 'wonder', 'hot', 'top'], pseudo=[], spell=['mother', 'love']),
        ),
        heart=dict(), heart_words=['who', 'two', 'of', 'one'],
        check=dict(real=['son', 'come', 'mother', 'love', 'hot'], pseudo=[], dictation=['love']),
        sentences=['My son will come with us.', 'Do not drop one glove in the sun.', 'Mother loves her son and her brother.', 'I love the sun on a hot day.'],
        story=dict(title='The Kite', text=(
            'Tom and his brother had a plan. They would fly a kite on the hill. "Come on," said Tom. "Do not let go of the string." '
            'The wind was strong, and the kite went up and up. Tom had one hand on the string. His brother had the other. '
            '"Mother will love this," said Tom. Then the kite came to rest in the grass, and they ran to get it.')),
    ),
    # ------------------------------------------------------------------ o as /oo/ (one new sound)
    dict(
        id='L3.15.3', after='L3.15.2', title='o Says /oo/: do, move',
        goal='Read words where the letter o says /oo/: do, to, move, lose, prove. When a word does not sound right, try /oo/.',
        newToday='o as /oo/ (do, to, move)',
        review='o as /o/, /oa/ and /u/; the silent e',
        heartLine='do and to now follow a pattern. Still tricky: who, two.',
        pairs=[('o', 'UW'), ('o_e', 'UW')],
        now_regular=['do', 'to'],
        intro=dict(
            say='One more sound for the letter o: /oo/, like moon. Listen: do, to, move. Same letter again.',
            mouth='Round your lips small, like for moon.',
            note=None),
        rule=dict(title='o can say /oo/',
                  text='If /o/, /oa/ and /u/ do not make a word you know, try /oo/: do, to, move, lose, prove. There are only a few of these words: learn them.',
                  examples=['do', 'to', 'move', 'lose']),
        units=[
            dict(g='o', kind='grapheme', pid='uw', ipa='u', label='o says /oo/, as in do', example='do'),
            dict(g='o_e', kind='split', pid='uw', ipa='u', label='o_e can say /oo/, as in move', example='move'),
        ],
        groups=dict(
            T=dict(new=[], real=['do', 'to', 'move', 'lose', 'prove'], pseudo=[], spell=['do', 'move']),
            D=dict(new=[], real=['movie', 'moving', 'losing', 'proving'], pseudo=[], spell=['lose']),
        ),
        heart=dict(), heart_words=['who', 'two'],
        check=dict(real=['do', 'to', 'move', 'lose', 'movie'], pseudo=[], dictation=['move']),
        sentences=['Move the box to the van.', 'Do not lose the cap.', 'I will prove it to you.', 'We had fun at the movie.'],
        story=dict(title='The Big Box', text=(
            'Dan had a big box to move. It was too big for one man. "Do not drop it," said Meg. "I will help you." '
            'They lifted the box and ran to the van. "That was hard," said Dan, "but we did it." Then they went to see a movie.')),
    ),
    # ------------------------------------------------------------------ wa: want, wash (after the war/wor lesson)
    dict(
        id='L4.02.1', after='L4.02', title='w Changes the Next Letter: wa',
        goal='Read words where a after w says /o/ instead of /a/: want, wash, watch, swan. When a word does not sound right, try the next sound.',
        newToday='wa as /wo/ (want, wash, watch, swan), and qua as /kwo/ (squad, squash)',
        review='war and wor (L4.2), w, a, sh, tch',
        heartLine='was, what: still tricky (a says /u/). want and water now follow the wa pattern.',
        pairs=[('wa', 'W AA'), ('wa', 'W AO'), ('qua', 'K W AA')],
        now_regular=['want', 'water'],
        intro=dict(
            say='Listen: wax. Now listen: want. In wax the a says /a/. But after w, the a often says /o/. Want, wash, watch. The w pulls the a round.',
            mouth='/o/ is open and round, like the start of octopus. For /a/ in wax the mouth is wide and flat.',
            note='Some speakers say wash with an r (warsh). Many speakers say water with the same vowel as want, and many others say it like the start of walk; both are fine. The spelling wa still points to the /wo/ sound.'),
        rule=dict(title='wa says wo',
                  text='After w, a often says /o/, not /a/: want, wash, watch, swan, swap. Try /a/ first, wax. If it is not a word, flex to /o/, want. qu works the same way: squad, squash.',
                  examples=['want', 'wash', 'watch', 'squad']),
        units=[
            dict(g='wa', kind='grapheme', pid='w-aa', ipa='wɑ', label='a after w says /o/, as in want', example='want'),
            dict(g='wa', kind='grapheme', pid='w-ao', ipa='wɔ', label='wa can say /waw/, as in water (many speakers say it like want)', example='water'),
            dict(g='qua', kind='grapheme', pid='k-w-aa', ipa='kwɑ', label='a after qu says /o/, as in squad', example='squad'),
        ],
        groups=dict(
            T=dict(new=['wa', 'qua'], real=['want', 'wash', 'watch', 'swan', 'swap', 'wasp', 'wand'], pseudo=['wamp', 'swant'], spell=['want']),
            D=dict(new=[], real=['wad', 'squad', 'squash', 'squat', 'water', 'wax', 'wag', 'swam'], pseudo=['squap', 'wanch'], spell=['wash', 'wax']),
        ),
        heart=dict(), heart_words=['was', 'what'],
        check=dict(real=['want', 'wash', 'swan', 'wax', 'squad'], pseudo=['wamp', 'swant', 'squap', 'wanch'], dictation=['watch']),
        sentences=['I want to wash the cat.', 'The swan sat by the water.', 'Do not swap the wand for a watch.', 'A wasp is on the squash.'],
        story=dict(title='The Swan', text=(
            'Pam and Dan went to the pond to watch the swan. The swan sat in the water and did not move. "I want to pet it," said Dan. '
            '"No," said Pam. "Do not. A swan can bite." Dan sat back. Then the swan got up, shook its wings, and swam off. '
            '"I wish I could swim like that," said Dan.')),
    ),
    # ------------------------------------------------------------------ ear: EXTENDS live L4.04 (ear, eer already taught there)
    dict(
        id='L4.04.1', after='L4.04', extends='L4.04', title='More Ways to Spell /ear/: here, pier',
        goal='Live L4.04 teaches ear and eer for the sound /ear/ (near, deer). This adds two more spellings, ere (here) and ier (pier), and a name for the third sound of ear (learn).',
        newToday='ere (here) and ier (pier) say /ear/; ear can also say /er/ (learn)',
        review='ear, eer (L4.4); air, are; ar, or, er, ir, ur',
        heartLine='there, where (they say /air/, like bear); earth',
        pairs=[('ere', 'IH R'), ('ere', 'IY R', 'ih-r'), ('ier', 'IH R'), ('ier', 'IY R', 'ih-r'), ('ear', 'IY R', 'ih-r'), ('eer', 'IY R', 'ih-r'), ('ear', 'ER')],
        intro=dict(
            say='You know the sound /ear/ from near and deer. It has two more spellings. Listen: here, pier. Same sound again: ear.',
            mouth='Smile a little and say /i/. Then pull your tongue back for /r/. It is one slide: i, r.',
            note='In some accents (England, Australia, South Africa) the r is not said and the sound is a gliding vowel (near sounds like nia). The letters are the same; either way of saying it is fine.'),
        rule=dict(title='ere and ier say /ear/',
                  text='ere and ier say /ear/ too: here, pier. Try /ear/ first for ear, near. If it is not a word, flex to /air/, bear, then /er/, learn.',
                  examples=['here', 'pier', 'learn']),
        units=[
            dict(g='ere', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='ere says /ear/, as in here', example='here'),
            dict(g='ier', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='ier says /ear/, as in pier', example='pier'),
            dict(g='ear', kind='grapheme', pid='er', ipa='ɝ', label='ear can say /er/, as in learn', example='learn'),
        ],
        groups=dict(
            T=dict(new=['ere', 'ier'], real=['here', 'mere', 'pier', 'tier', 'fierce', 'gear', 'beard', 'peer', 'nearly'], pseudo=['treer', 'bleer'], spell=['here', 'pier']),
            D=dict(new=[], real=['learn', 'early', 'earn', 'search', 'near', 'cheer'], pseudo=['gleer', 'spleer'], spell=['learn', 'near']),
        ),
        heart=dict(there=(['th', 'ere'], ['dh', 'eh-r'], [1]), where=(['wh', 'ere'], ['w', 'eh-r'], [1]), earth=(['ear', 'th'], ['er', 'th'], [0])),
        heart_words=['there', 'where', 'earth'],
        check=dict(real=['here', 'pier', 'fierce', 'gear', 'learn'], pseudo=['treer', 'bleer', 'gleer', 'spleer'], dictation=['pier']),
        sentences=['Come here and see the pier.', 'It is clear that the sea is near.', 'Learn to swim, and do not fear the sea.', 'Cheer for the fierce team!'],
        story=dict(title='At the Pier', text=(
            'Dad and Meg went to the pier to fish. The sea was flat and the sky was clear. Meg felt a tug on her line. "Dad, come here!" she said. '
            'Dad came near and held her arm. They pulled and pulled. Up came a big fish. Meg did a cheer. Then they let it swim back, and it swam off.')),
    ),
    # ------------------------------------------------------------------ ure: the one sound the live course never teaches
    dict(
        id='L4.04.2', after='L4.04.1', title='The ure Sound: pure, lure, tour',
        goal='Hear and read the sound /ure/ (ʊr), the short oo of book and then /r/: lure, pure, tour, poor.',
        newToday='the sound /ure/ (ʊr); spellings ure, our (tour) and oor (poor)',
        review='ear, eer (L4.4 and the ear lesson); the short oo of book',
        heartLine='sure (it starts with /sh/), door and floor (oor says /or/ there), your',
        pairs=[('ure', 'UH R'), ('ure', 'Y UH R'), ('our', 'UH R'), ('oor', 'UH R')],
        intro=dict(
            say='Listen: lure, pure, tour. They end with the same sound: ure. It is the short oo of book, and then /r/. In some words a small /y/ slides in front, like pure and cure. Say it with me: ure.',
            mouth='Round your lips a little, like for book. Then pull your tongue back for /r/. In pure and cure, start with a tiny /y/.',
            note='Many speakers say sure, poor and tour with a different vowel: shur or sher, por, tor. Both are fine. The spellings ure, our and oor still point to this family.'),
        rule=dict(title='ure says /ure/',
                  text='ure says /ure/, the short oo of book and then /r/: lure, tour, poor. In some words a small y slides in front: pure, cure, endure. Listen for it. oor says /or/ in door and floor: learn those two whole.',
                  examples=['lure', 'pure', 'tour', 'poor']),
        units=[
            dict(g='ure', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='ure as in lure', example='lure'),
            dict(g='ure', kind='grapheme', pid='y-uh-r', ipa='jʊɹ', label='ure with a small y in front, as in pure', example='pure'),
            dict(g='our', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='our says /ure/ in tour (our also says /ow-er/ in hour, later)', example='tour'),
            dict(g='oor', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='oor says /ure/, as in poor', example='poor'),
        ],
        groups=dict(
            T=dict(new=['ure', 'our', 'oor'], real=['lure', 'pure', 'cure', 'purely', 'cured', 'lured', 'endure'], pseudo=['vure', 'wure'], spell=['pure']),
            D=dict(new=[], real=['tour', 'tours', 'detour', 'poor', 'moor'], pseudo=['slure', 'trure'], spell=['tour', 'poor']),
        ),
        heart=dict(sure=(['s', 'ure'], ['sh', 'uh-r'], [0]), door=(['d', 'oor'], ['d', 'ao-r'], [1]), floor=(['f', 'l', 'oor'], ['f', 'l', 'ao-r'], [2])),
        heart_words=['sure', 'door', 'floor'],
        check=dict(real=['pure', 'lure', 'tour', 'poor', 'cured'], pseudo=['vure', 'wure', 'slure', 'trure'], dictation=['cure']),
        sentences=['The tour is not far.', 'A pure stream runs by the farm.', 'The poor cat is wet.', 'I am sure the cure will help.'],
        story=dict(title='The Tour', text=(
            'Meg went on a tour of the farm. The farmer led the way. They met a pig, a hen, and a poor sick goat. '
            '"Is there a cure?" asked Meg. "Rest and pure water," said the farmer. By the end of the week, the goat could run in the grass. '
            '"I am sure it feels much better," said Meg.')),
    ),
    # ------------------------------------------------------------------ ey, eigh, ei (after silent letters)
    dict(
        id='L4.08.1', after='L4.08', title='ey, eigh, ei: Other Ways to Spell /ee/ and /ay/',
        goal='Read words with ey, eigh and ei. ey says /ee/ in key and money, and /ay/ in they and grey. eigh says /ay/ in eight, and ei says /ay/ in vein.',
        newToday='ey (key, they), eigh (eight), ei (vein): new spellings for sounds you know',
        review='ai, ay (a_e sound); ee, ea (ee sound); gn (silent g)',
        heartLine='they now follows a pattern.',
        pairs=[('ey', 'IY'), ('ey', 'EY'), ('eigh', 'EY'), ('ei', 'EY'), ('ei', 'IY')],
        now_regular=['they'],
        readings={'lived': 'L IH1 V D'},
        intro=dict(
            say='Listen: key, money, donkey. The ey says /ee/. Now listen: they, grey, eight, vein. These say /ay/, like the name of the letter a. Same letters, two sounds.',
            mouth='/ee/ is a smile, tongue high. /ay/ glides from a half-open mouth to a smile.',
            note=None),
        rule=dict(title='ey, eigh and ei',
                  text='Try /ee/ first for ey: key, money, donkey. If it is not a word, flex to /ay/: they, grey, obey. eigh says /ay/: eight, weigh. ei usually says /ay/: vein. ei says /ee/ in ceiling.',
                  examples=['key', 'they', 'eight', 'vein']),
        units=[
            dict(g='ey', kind='grapheme', pid='iy', ipa='i', label='ey says /ee/, as in key', example='key'),
            dict(g='ey', kind='grapheme', pid='ey', ipa='eɪ', label='ey can say /ay/, as in they', example='they'),
            dict(g='eigh', kind='grapheme', pid='ey', ipa='eɪ', label='eigh says /ay/, as in eight', example='eight'),
            dict(g='ei', kind='grapheme', pid='ey', ipa='eɪ', label='ei says /ay/, as in vein', example='vein'),
            dict(g='ei', kind='grapheme', pid='iy', ipa='i', label='ei can say /ee/, as in ceiling', example='ceiling'),
        ],
        groups=dict(
            T=dict(new=['ey', 'eigh', 'ei'], real=['key', 'money', 'honey', 'donkey', 'monkey', 'hockey', 'valley', 'chimney', 'kidney', 'jockey'], pseudo=['tonkey', 'lunkey'], spell=['key', 'money']),
            D=dict(new=[], real=['they', 'grey', 'obey', 'prey', 'hey', 'eight', 'weigh', 'weight', 'sleigh', 'eighty', 'vein', 'veil', 'reign', 'ceiling'], pseudo=['gleigh'], spell=['they', 'eight']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['key', 'they', 'eight', 'vein', 'money'], pseudo=['tonkey', 'lunkey', 'gleigh'], dictation=['weigh']),
        sentences=['They have eight grey hens.', 'The monkey has a key.', 'A donkey is in the valley.', 'The bag has a weight of eight pounds.'],
        story=dict(title='The Key to the Shed', text=(
            'A grey donkey and a monkey lived in a green valley. In the shed was a jar of honey. The monkey had the key. '
            'But the key did not turn. "Hey," said the donkey, "it is the wrong key!" They looked at the eight keys on the ring. '
            'The monkey tried one key, then the next. At last the lock gave way. They ate the honey in the sun.')),
    ),
    # ------------------------------------------------------------------ silent t (after consonant-le)
    dict(
        id='L4.10.1', after='L4.10', title='The Silent t: castle, listen, often',
        goal='Read words where the letter t is silent: in -stle (castle, whistle), -sten (listen, fasten) and -ften (often, soften).',
        newToday='silent t in stle, sten and ften',
        review='le (L4.10), silent letters kn wr gn mb (L4.8)',
        heartLine='none new',
        pairs=[('stle', 'S AH L'), ('sten', 'S AH N'), ('ften', 'F AH N')],
        intro=dict(
            say='Listen: castle. Listen: whistle. You do not say the t. The word is not cas-tle, it is cass-ul. The t is in the spelling, but not in the sound. Listen: listen, often. Same thing.',
            mouth='Say the s, then go straight to the ul or un. No t in between.',
            note='Some speakers do say the t in often. Both are fine.'),
        rule=dict(title='The silent t',
                  text='In -stle, -sten and -ften the t is silent: castle, whistle, listen, fasten, often, soften. Read the chunk: stle says /sul/, sten says /sun/, ften says /fun/.',
                  examples=['castle', 'whistle', 'listen', 'often']),
        units=[
            dict(g='stle', kind='pattern', pid='s-ah-l', ipa='sʌl', label='the t is silent: castle', example='castle'),
            dict(g='sten', kind='pattern', pid='s-ah-n', ipa='sʌn', label='the t is silent: listen', example='listen'),
            dict(g='ften', kind='pattern', pid='f-ah-n', ipa='fʌn', label='the t is silent: often', example='often'),
        ],
        groups=dict(
            T=dict(new=['stle'], real=['castle', 'whistle', 'hustle', 'bustle', 'rustle', 'wrestle', 'thistle', 'nestle'], pseudo=['gastle', 'jastle'], spell=['castle']),
            D=dict(new=['sten', 'ften'], real=['listen', 'glisten', 'fasten', 'often', 'soften'], pseudo=['dasten', 'fisten'], spell=['listen', 'often']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['castle', 'whistle', 'listen', 'fasten', 'often'], pseudo=['gastle', 'jastle', 'dasten', 'fisten'], dictation=['castle']),
        sentences=['Listen to the whistle.', 'We often rest at the castle.', 'Fasten your coat, then listen to the rain.', 'A bit of water will soften the old bread.'],
        story=dict(title='The Sand Castle', text=(
            'Ben and his mother made a castle on the sand. They often came to the beach on a hot day. '
            '"Listen," said Ben. "I can hear the waves." Ben put a flag on the top of the castle. '
            'Then the tide came in and began to soften the walls. The castle fell, bit by bit. "We can make it again," said his mother.')),
    ),
    # ------------------------------------------------------------------ ou, part 1: /oo/ and /u/
    dict(
        id='L4.10.2', after='L4.10.1', title='ou Says /oo/ and /u/: soup, touch',
        goal='Read words where ou does not say /ow/ (out): /oo/ in soup, group, you, and /u/ in touch, young, country. When a word does not sound right, try the next sound.',
        newToday='ou as /oo/ (soup, you) and ou as /u/ (touch, young), next to ou as /ow/ (out)',
        review='ou (out, loud) (L4.6), oo, le',
        heartLine='you now follows a pattern. your stays tricky.',
        pairs=[('ou', 'UW'), ('ou', 'AH')],
        now_regular=['you'],
        intro=dict(
            say='You know ou in out and loud. But ou is a busy spelling. In soup it says /oo/. In touch it says /u/. Listen: out, soup, touch. Same letters, new sounds.',
            mouth='Say each one slowly and watch your lips: /ow/ opens wide, /oo/ rounds small, /u/ is relaxed.',
            note=None),
        rule=dict(title='ou has three sounds here',
                  text='Try /ow/ first, out. If it is not a word, flex: /oo/, soup, group, you, then /u/, touch, young, country, double.',
                  examples=['out', 'soup', 'touch', 'young']),
        units=[
            dict(g='ou', kind='grapheme', pid='aw', ipa='aʊ', label='ou as in out', example='out'),
            dict(g='ou', kind='grapheme', pid='uw', ipa='u', label='ou says /oo/, as in soup', example='soup'),
            dict(g='ou', kind='grapheme', pid='u', ipa='ʌ', label='ou says /u/, as in touch', example='touch'),
        ],
        groups=dict(
            T=dict(new=[], real=['out', 'loud', 'cloud', 'soup', 'group', 'you', 'youth', 'touch', 'young', 'country'], pseudo=[], spell=['soup', 'touch']),
            D=dict(new=[], real=['couple', 'double', 'trouble', 'touchy', 'mouth', 'round'], pseudo=[], spell=['young', 'group']),
        ),
        heart=dict(), heart_words=['your'],
        check=dict(real=['out', 'soup', 'touch', 'young', 'group'], pseudo=[], dictation=['soup']),
        sentences=['Stir the soup in the round pot.', 'You can touch the soft young pup.', 'A young couple sat in the country.', 'The youth gave a loud shout.'],
        story=dict(title='The Salty Soup', text=(
            'A young man made soup for a group of his pals. He mixed the pot round and round. Too much salt went in. '
            '"No!" he said. "It is too salty." One pal took a sip. "Add some milk," she said. He did, and the soup was fine. '
            'They sat on the grass with the pot and ate the whole lot.')),
    ),
    # ------------------------------------------------------------------ ou, part 2: could, would, should, shoulder
    dict(
        id='L4.10.3', after='L4.10.2', title='ould and the ou in shoulder',
        goal='Read could, would and should (ould says the short oo of book) and the two words with ou as /oa/: shoulder, boulder.',
        newToday='the chunk ould (could, would, should) and ou as /oa/ (shoulder, boulder)',
        review='ou (all three sounds so far); oo (book)',
        heartLine='could, would, should now follow a pattern.',
        pairs=[('ould', 'UH D'), ('ou', 'OW')],
        now_regular=['could', 'would', 'should'],
        intro=dict(
            say='Three small words end the same way: could, would, should. The ould says the short oo of book, and the l is silent. And in shoulder and boulder, ou says /oa/. Listen: could, should, shoulder.',
            mouth='Round your lips a little for the book sound: could, would, should.',
            note=None),
        rule=dict(title='ould and shoulder',
                  text='The chunk ould says the short oo of book: could, would, should. The l is silent. In shoulder and boulder, ou says /oa/.',
                  examples=['could', 'would', 'should', 'shoulder']),
        units=[
            dict(g='ould', kind='pattern', pid='uh-d', ipa='ʊd', label='ould says the short oo, as in could', example='could'),
            dict(g='ou', kind='grapheme', pid='ow', ipa='oʊ', label='ou can say /oa/, as in shoulder', example='shoulder'),
        ],
        groups=dict(
            T=dict(new=['ould'], real=['could', 'would', 'should'], pseudo=[], spell=['could']),
            D=dict(new=[], real=['shoulder', 'boulder'], pseudo=[], spell=['should']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['could', 'would', 'should', 'shoulder', 'boulder'], pseudo=[], dictation=['should']),
        sentences=['I could not lift the boulder.', 'You should rest your shoulder.', 'He would help if he could.', 'She sat on the boulder.'],
        story=dict(title='The Boulder', text=(
            'Dan went on a hike. A big boulder sat in the path. "I could move it," he said, "but I should not hurt my shoulder." '
            'He sat and had a snack. A bit later, a friend came to help. They pushed as one, and the boulder moved off the path.')),
    ),
    # ------------------------------------------------------------------ ough, part 1: bought / though
    dict(
        id='L4.10.4', after='L4.10.3', title='ough, part 1: bought and though',
        goal='Read the common words with ough that rhyme with bought (/aw/ + t) and with though (/oa/). ough has many sounds: learn these two families first, by heart, and say each word aloud.',
        newToday='ough as /aw/ (bought, thought, brought, fought, ought) and as /oa/ (though, dough, although)',
        review='gh (L4.9), ou, al, aw, au',
        heartLine='none new',
        pairs=[('ough', 'AO'), ('ough', 'OW')],
        intro=dict(
            say='ough is the busiest spelling in English. Today we learn two families. In bought, thought and brought it says /aw/. In though and dough it says /oa/. Listen: bought, though.',
            mouth='Do not sound ough out letter by letter. Learn each family as a group, and say each word aloud.',
            note='Many speakers say bought and thought with the same vowel as hot. If that is how you say them, say them your way: the family is the same.'),
        rule=dict(title='Two ough families',
                  text='ough has many sounds. Learn these two families by heart: bought, thought, brought, fought, ought say /aw/ and then t. though, dough, although say /oa/.',
                  examples=['bought', 'thought', 'though', 'dough']),
        units=[
            dict(g='ough', kind='grapheme', pid='ao', ipa='ɔ', label='ough says /aw/, as in bought', example='bought'),
            dict(g='ough', kind='grapheme', pid='ow', ipa='oʊ', label='ough says /oa/, as in though', example='though'),
        ],
        groups=dict(
            T=dict(new=['ough'], real=['bought', 'thought', 'brought', 'fought', 'ought'], pseudo=[], spell=['bought']),
            D=dict(new=[], real=['though', 'dough', 'although'], pseudo=[], spell=['though']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['bought', 'thought', 'brought', 'though', 'dough'], pseudo=[], dictation=['thought']),
        sentences=['I thought I bought a loaf, but it was dough.', 'They brought bread, though it was late.', 'Although it was late, they fought on.', 'You ought to rest.'],
        story=dict(title='The Loaf', text=(
            'Sam bought a loaf at the shop. He brought it home, though it was late, and cut it. It was dough! "I thought it was bread," said Sam. '
            'He went back to the shop. The man said sorry and gave him a good loaf.')),
    ),
    # ------------------------------------------------------------------ ough, part 2: tough / cough
    dict(
        id='L4.10.5', after='L4.10.4', title='ough, part 2: tough and cough',
        goal='Read the ough words that end in an f sound: tough and rough (/uf/), cough and trough (/off/). Three more common ough words are tricky words: through, bough, drought.',
        newToday='ough as /uf/ (tough, rough) and /off/ (cough, trough)',
        review='ough (bought, though), gh = /f/ (L4.9)',
        heartLine='through, bough, drought, enough: learn them whole',
        pairs=[('ough', 'AH F'), ('ough', 'AO F')],
        intro=dict(
            say='Two more ough families end in an f sound. In tough and rough it says /uf/. In cough and trough it says /off/. Listen: tough, rough, cough. Three more words you should learn whole: through, bough, drought.',
            mouth='tough and rough rhyme with stuff. cough and trough rhyme with off.',
            note='Many speakers say cough and trough with the same vowel as hot. Say them your way: the family is the same.'),
        rule=dict(title='ough that ends in f',
                  text='tough and rough say /uf/. cough and trough say /off/. If one does not sound right, try the other. through, bough and drought are tricky words: learn them whole.',
                  examples=['tough', 'rough', 'cough', 'trough']),
        units=[
            dict(g='ough', kind='grapheme', pid='ah-f', ipa='ʌf', label='ough says /uf/, as in tough', example='tough'),
            dict(g='ough', kind='grapheme', pid='ao-f', ipa='ɔf', label='ough says /off/, as in cough', example='cough'),
        ],
        groups=dict(
            T=dict(new=[], real=['tough', 'rough'], pseudo=[], spell=['tough']),
            D=dict(new=[], real=['cough', 'trough'], pseudo=[], spell=['cough']),
        ),
        heart=dict(through=(['th', 'r', 'ough'], ['th', 'r', 'uw'], [2]), bough=(['b', 'ough'], ['b', 'aw'], [1]), drought=(['d', 'r', 'ough', 't'], ['d', 'r', 'aw', 't'], [2]),
                   enough=(['e', 'n', 'ough'], ['i', 'n', 'ah-f'], [0, 2])),
        heart_words=['through', 'bough', 'drought', 'enough'],
        check=dict(real=['tough', 'rough', 'cough', 'trough', 'bought'], pseudo=[], dictation=['rough']),
        sentences=['The road was rough, and the walk was tough.', 'I have a cough, so I will rest.', 'A pig ate from the trough.', 'We had enough soup.'],
        story=dict(title='The Rough Road', text=(
            'Sam and his son set off on a rough road. Though the road was long, they did not stop. They went through a dark wood and up a steep hill. '
            'Sam began to cough, and his son gave him a drink. "It is tough," he said, "but we will not quit." At the top they sat and began to laugh. '
            'They thought it was the best day they had ever had.')),
    ),
    # ------------------------------------------------------------------ augh
    dict(
        id='L4.10.6', after='L4.10.5', title='augh: laugh and caught',
        goal='Read the common words with augh: laugh (/af/) and caught, taught, daughter, naughty (/aw/).',
        newToday='augh as /af/ (laugh) and /aw/ (caught, taught)',
        review='ough (all families); au (L4.7)',
        heartLine='laugh now follows a pattern.',
        pairs=[('augh', 'AE F'), ('augh', 'AO')],
        now_regular=['laugh'],
        intro=dict(
            say='augh has two sounds. In laugh it says /af/. In caught, taught and daughter it says /aw/. Listen: laugh, caught, taught.',
            mouth='laugh rhymes with half. caught rhymes with taught.',
            note='Many speakers say caught and taught with the same vowel as hot. Say them your way.'),
        rule=dict(title='augh',
                  text='augh says /af/ in laugh and /aw/ in caught, taught, daughter, naughty. Try /aw/ first. If it is not a word, try /af/.',
                  examples=['caught', 'taught', 'daughter', 'laugh']),
        units=[
            dict(g='augh', kind='grapheme', pid='ao', ipa='ɔ', label='augh says /aw/, as in caught', example='caught'),
            dict(g='augh', kind='grapheme', pid='ae-f', ipa='æf', label='augh says /af/, as in laugh', example='laugh'),
        ],
        groups=dict(
            T=dict(new=['augh'], real=['caught', 'taught', 'daughter', 'naughty'], pseudo=[], spell=['caught']),
            D=dict(new=[], real=['laugh', 'laughed', 'laughing'], pseudo=[], spell=['laugh']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['caught', 'taught', 'daughter', 'naughty', 'laugh'], pseudo=[], dictation=['caught']),
        sentences=['The class laughed at the joke.', 'She caught the ball.', 'My daughter taught me a game.', 'The naughty pup ran off.'],
        story=dict(title='A New Game', text=(
            'Ben had a daughter. She taught him a new game. He tried to catch the ball, but he dropped it. Then he caught it with one hand. '
            'The next day the naughty pup caught the ball first, and they all laughed.')),
    ),
    # ------------------------------------------------------------------ zh: EXTENDS live L4.11 (sion = /zhun/ in vision already there)
    dict(
        id='L4.11.1', after='L4.11', extends='L4.11', title='The Buzzing Sound: zh',
        goal='Live L4.11 has sion saying /zhun/ in vision, without naming the sound. This names the sound /zh/, the buzzing twin of /sh/, and shows its other spellings: s in measure, and ge in beige.',
        newToday='the sound /zh/ (ʒ): s between vowels (measure), sion (vision), ge (beige)',
        review='sh, -sion, -tion, ge (soft g)',
        heartLine='garage (the last sound is /zh/); sure keeps its /sh/ (see the ure lesson)',
        pairs=[('s', 'ZH'), ('ure', 'ER'), ('ge', 'ZH')],
        prefer={'sion': 'ZH AH N', 's': 'ZH', 'ure': 'ER', 'ge': 'ZH'},
        intro=dict(
            say='You know /sh/, like ship. Now say it again, and turn your voice on: /zh/. It buzzes. Listen: vision, measure, treasure. The middle sound is /zh/. English has no letter for it. It hides inside other spellings.',
            mouth='Say /sh/ and keep your lips pushed forward. Put a finger on your throat and turn your voice on: it buzzes. That is /zh/.',
            note=None),
        rule=dict(title='The sound zh',
                  text='/zh/ is the buzzing twin of /sh/. It has no letter of its own. The letter s can say /zh/ between two vowel sounds: measure, treasure, pleasure. sion after a vowel says /zhun/: vision, division. ge says /zh/ in beige. After n or s it is /sh/ instead: tension, mission.',
                  examples=['measure', 'vision', 'treasure', 'beige']),
        units=[
            dict(g='s', kind='grapheme', pid='zh', ipa='ʒ', label='s between vowels can say /zh/, as in measure', example='measure'),
            dict(g='sion', kind='grapheme', pid='zh-ah-n', ipa='ʒʌn', label='sion after a vowel says /zhun/, as in vision', example='vision'),
            dict(g='ge', kind='grapheme', pid='zh', ipa='ʒ', label='ge can say /zh/, as in beige', example='beige'),
        ],
        groups=dict(
            T=dict(new=[], real=['measure', 'pleasure', 'treasure', 'leisure'], pseudo=['fasure', 'dasure'], spell=['measure']),
            D=dict(new=[], real=['vision', 'division', 'fusion', 'beige'], pseudo=['nision', 'pision'], spell=['vision', 'treasure']),
        ),
        heart=dict(garage=(['g', 'ar', 'a', 'ge'], ['g', 'er', 'aa', 'zh'], [1, 2, 3])),
        heart_words=['garage'],
        check=dict(real=['measure', 'vision', 'treasure', 'beige', 'pleasure'], pseudo=['fasure', 'dasure', 'nision', 'pision'], dictation=['measure']),
        sentences=['Use a tape to measure the box.', 'It is a pleasure to see you.', 'A beige hat is on the shelf.', 'Pam has good vision.'],
        story=dict(title='The Map', text=(
            'Meg and Dan found a map in a box. On the map was a spot with a red cross. "Measure ten steps from the tree," said Meg. '
            'They stepped and counted. At ten steps, Dan dug in the sand. Out came a small beige bag. In the bag was a shell and a note. '
            '"The best treasure is the fun of the hunt," said the note. They laughed, and they put the shell back for the next pair to find.')),
    ),
    # ------------------------------------------------------------------ schwa: EXTENDS live L4.12 (the rule line is there; this is the sound and practice)
    dict(
        id='L4.12.1', after='L4.12', extends='L4.12', title='The Weakest Sound: uh (schwa)',
        goal='Live L4.12 ends its rule with one line, "unstressed vowels often say uh". This names the weak /uh/ (schwa), the most common vowel sound in English, plays it, and practises it: about, sofa, banana, lemon.',
        newToday='the weak /uh/ sound (ə), spelled by any vowel letter in a weak syllable',
        review='Syllable division (L4.12); open and closed syllables; consonant-le',
        heartLine='a, the, of, to (the commonest weak-vowel words)',
        pairs=[],
        intro=dict(
            say='Listen: about. Listen again: a-BOUT. The first part is quiet and lazy. It says /uh/. This is the weakest sound in English. It is in more words than any other vowel sound. Listen: sofa, banana, lemon. Every one has a lazy /uh/.',
            mouth='Let your mouth fall open and relax. Make a very short, quiet /uh/. No lip shape, no tongue effort.',
            note='In some words, speakers say the weak sound a little differently (a short /i/ in rabbit). That is fine.'),
        rule=dict(title='The weak uh',
                  text='In a syllable you do not stress, any vowel letter can say the weak /uh/: a-bout, so-fa, lem-on. Say the word aloud. The loud syllable is clear and the weak one says /uh/. If a vowel does not say what you expect, try /uh/.',
                  examples=['about', 'sofa', 'lemon', 'banana']),
        units=[
            dict(g='ə', kind='grapheme', pid='ax', ipa='ə', label='the weak /uh/, as in about', example='about'),
        ],
        groups=dict(
            T=dict(new=['ə'], real=['about', 'ago', 'away', 'alone', 'asleep', 'banana', 'sofa', 'salad', 'lemon', 'melon'],
                   pseudo=[('zemma', 'Z EH1 M AH0'), ('hivet', 'HH IH1 V AH0 T')], spell=['sofa']),
            D=dict(new=[], real=['pencil', 'button', 'cotton', 'lesson', 'wagon', 'ribbon', 'robin', 'seven', 'open', 'problem', 'animal', 'pilot'],
                   pseudo=[('bunam', 'B AH1 N AH0 M'), ('wemit', 'W EH1 M AH0 T')], spell=['lemon', 'button']),
        ),
        heart=dict(), heart_words=['a', 'the', 'of', 'to'],
        check=dict(real=['about', 'sofa', 'lemon', 'pencil', 'animal'], pseudo=[('zemma', 'Z EH1 M AH0'), ('hivet', 'HH IH1 V AH0 T'), ('bunam', 'B AH1 N AH0 M'), ('wemit', 'W EH1 M AH0 T')], dictation=['sofa']),
        sentences=['I sat on a sofa and ate a banana.', 'A robin sat on the wagon.', 'Put the pencil on the sofa.', 'Open the box and find a button.'],
        story=dict(title='The Lemon Tree', text=(
            'Mom has a lemon tree. A robin sat in it all day. "Do not go away," said Ben to the robin. '
            'Mom took a lemon and made a drink. Ben had the drink on the porch, and the robin hopped about. '
            'When Ben got up, the bird flew up to the tree. "Come back again," said Ben.')),
    ),
    # ------------------------------------------------------------------ -er / -est
    dict(
        id='L4.13.1', after='L4.13', title='-er and -est: More and Most',
        goal='Read and spell words with -er (more) and -est (most): fast, faster, fastest. Use the spelling rules from L4.13: double the last letter (big, biggest), drop the silent e (nice, nicest), change y to i (happy, happiest).',
        newToday='-est (the most), and -er for more; -est is said quickly, like /ist/ or /ust/',
        review='-er (L2.11); doubling, drop-e, y to i (L4.13)',
        heartLine='none new',
        pairs=[('est', 'AH S T'), ('est', 'IH S T'), ('i', 'IY')],
        intro=dict(
            say='Look at three hills. This hill is tall. This one is taller. And this one is the tallest. Add -er to compare two things. Add -est for the most of three or more. Listen: fast, faster, fastest.',
            mouth='-est is said quickly and softly, like /ist/ or /ust/. Do not stress it.',
            note=None),
        rule=dict(title='-er and -est',
                  text='-er means more: tall, taller. -est means most: tall, tallest. The base word follows the spelling rules: big, bigger, biggest; nice, nicer, nicest; happy, happier, happiest. In best and nest, est is part of the word, not an ending. -er can also name a person who does something: farmer.',
                  examples=['tallest', 'biggest', 'nicest', 'happiest']),
        units=[
            dict(g='est', kind='suffix', pid='ah-s-t', ipa='ʌst', label='-est means the most (said quickly, /ist/ or /ust/)', example='tallest'),
        ],
        groups=dict(
            T=dict(new=['est'], real=['fastest', 'tallest', 'smallest', 'oldest', 'coldest', 'kindest', 'biggest', 'hottest', 'saddest'], pseudo=['blunkest', 'glumpest'], spell=['fastest']),
            D=dict(new=[], real=['thinnest', 'nicest', 'latest', 'largest', 'widest', 'happiest', 'funniest', 'easiest', 'best', 'nest', 'taller', 'bigger', 'nicer'],
                   pseudo=['stimpest', 'crenkest'], spell=['biggest', 'nicest']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['fastest', 'biggest', 'nicest', 'happiest', 'oldest'], pseudo=['blunkest', 'glumpest', 'stimpest', 'crenkest'], dictation=['tallest']),
        sentences=['The cat is fat, the dog is fatter, and the pig is the fattest.', 'This is the biggest hill and that is the smallest.', 'It is the coldest day of the year.', 'Meg is the happiest and the funniest.'],
        story=dict(title='Three Hills', text=(
            'Ben and Meg saw three hills. The first hill was small. The next hill was taller. The last hill was the tallest of all. '
            '"Let us go up the tallest hill," said Meg. It was hard, and the path was steep. At the top the wind was cold. '
            '"This is the best spot in the land," said Ben. They sat and ate bread, and it was the nicest lunch of the year.')),
    ),
    # ------------------------------------------------------------------ -ish
    dict(
        id='L4.13.2', after='L4.13.1', title='-ish: a Little Bit Like',
        goal='Read words that end in the suffix -ish. After a colour or a size it means a little bit like (reddish, pinkish). After a noun it means like a ... (childish, sheepish). Some other words just end in ish (finish, polish): the chunk is not stressed.',
        newToday='the ending -ish (/ish/): reddish, childish; and the chunk ish in finish, polish',
        review='sh, -ed, -er (L2); doubling and drop-e (L4.13); -est',
        heartLine='none new',
        pairs=[],
        readings={'polish': 'P AA1 L IH0 SH'},
        intro=dict(
            say='Listen: red. Reddish. Reddish means a little bit red, not fully red. Add -ish to a colour to say a little bit like it: greenish, pinkish. Add it to a noun to say like a ...: childish means like a child. And -ish is also the end of some words that are not made this way: finish, polish.',
            mouth='-ish is said quickly: /ish/, with a short i and a /sh/.',
            note=None),
        rule=dict(title='-ish',
                  text='After a colour, -ish means a little bit like: reddish, pinkish. After a noun, it means like a ...: childish, sheepish, foolish. Read the base word and then add /ish/. Some words just end in ish: finish, punish, polish. Say the last chunk quickly: /ish/.',
                  examples=['reddish', 'childish', 'finish', 'polish']),
        units=[
            dict(g='ish', kind='suffix', pid='ih-sh', ipa='ɪʃ', label='-ish: a little bit like, or like a ...', example='reddish'),
        ],
        groups=dict(
            T=dict(new=['ish'], real=['reddish', 'greenish', 'bluish', 'pinkish', 'selfish', 'foolish', 'sheepish', 'bookish', 'childish', 'boyish', 'snobbish'], pseudo=['zibbish', 'drenkish'], spell=['reddish']),
            D=dict(new=[], real=['finish', 'punish', 'polish', 'vanish', 'publish', 'radish', 'garnish', 'furnish', 'perish', 'cherish'], pseudo=['glunkish', 'stampish'], spell=['finish', 'polish']),
        ),
        heart=dict(), heart_words=[],
        check=dict(real=['reddish', 'selfish', 'foolish', 'finish', 'polish'], pseudo=['zibbish', 'drenkish', 'glunkish', 'stampish'], dictation=['pinkish']),
        sentences=['The sky is bluish and the hill is greenish.', 'Finish the fish and the radish.', 'The bookish boy sat with a book all day.', 'Do not be selfish or foolish.'],
        story=dict(title='The Paint Pots', text=(
            'Meg had three pots of paint. One was reddish. One was bluish. One was greenish. She began to paint a big wall. '
            'The reddish paint made a sun. The bluish paint made a sky. The greenish paint made a hill. '
            'When the wall was done, it looked bright and happy. "It is a bit foolish," she said, "but I love it."')),
    ),
]
