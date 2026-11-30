"""SOURCE of the not-yet-listed lessons (engine/content/pending/). Edit THIS file, then run `python3 tools/build_pending.py`; never edit
the generated JSON by hand. Written for Sound Garden (course: synthetic phonics, General American, sounded r). 13 lessons that sit between
live lessons (id L4.04.1 = after L4.04). They are NOT in the live lesson path: no audio exists for them yet (see
plan/falou-gauntlet/audio-needed-new-content.json); the owner approves the audio by ear before any lesson is moved into a levels bundle.

Per lesson:
  id, after            id sorts between live lessons (L4.04.1 is after L4.04 and before L4.05)
  pairs                NEW letter-sound pairs this lesson teaches: (grapheme, 'ARPABET PHONES'). A word may use only the pairs the live course taught
                       by `after` (engine/content/gpc.json full.sequence, main sounds only) plus the pairs of pending lessons up to and including this one.
  units                what the teach screen shows (one card per spelling-sound)
  groups               T and D sittings: real words to blend, made-up words (pseudo), words to spell
  heart                tricky words with manual alignment: word -> (graphemes, pids, indexes of the surprising graphemes)
  check                real / pseudo / dictation for the lesson check
  sentences, story     read after the sitting; every word is checked as decodable at this point, or a taught tricky word
A made-up word is a plain string (the builder composes its sounds: first sound of each spelling, stress on the first vowel) or (word, 'ARPA').
"""

NEW_UNIT = dict  # readability

LESSONS = [
    # ------------------------------------------------------------------ o: four sounds (after open syllables / soft c g)
    dict(
        id='L3.15.2', after='L3.15.1', title='o Says Four Sounds',
        goal='Read words where the letter o does not say /o/. o can say /o/ (hot), /oa/ (go), /u/ (son, come, love) and /oo/ (do, move). When a word does not sound right, try the next sound.',
        newToday='o as /u/ (son, come) and o as /oo/ (do, move), next to /o/ (hot) and /oa/ (go)',
        review='o (hot), open o (go), o_e (home), th, er',
        heartLine='come, some, done, ton, do, to now follow a pattern. Still tricky: who, two, of.',
        pairs=[('o', 'AH'), ('o', 'UW'), ('o_e', 'AH'), ('o_e', 'UW')],
        now_regular=['come', 'some', 'done', 'ton', 'do', 'to'],
        intro=dict(
            say='The letter o is a busy letter. It says /o/ in hot. It says its name in go. And in son and come it says /u/. Listen: son, come, love. Same letter, new sound.',
            mouth='/u/ is a short, relaxed sound, mouth half open, like the start of up. /oo/ in do has round lips, like moon.',
            note=None),
        rule=dict(title='o has four sounds',
                  text='Try the sound you know: hot. At the end of a word, or with a silent e, try its name: go, home. If it is not a word you know, flex: try /u/, son, come, love, often next to m, n, v or th. Then try /oo/, do, move.',
                  examples=['hot', 'go', 'son', 'do']),
        units=[
            dict(g='o', kind='grapheme', pid='o', ipa='ɑ', label='o as in hot', example='hot'),
            dict(g='o', kind='grapheme', pid='ow', ipa='oʊ', label='o as in go', example='go'),
            dict(g='o', kind='grapheme', pid='u', ipa='ʌ', label='o says /u/, as in son', example='son'),
            dict(g='o_e', kind='split', pid='u', ipa='ʌ', label='o_e can say /u/, as in come', example='come'),
            dict(g='o', kind='grapheme', pid='uw', ipa='u', label='o says /oo/, as in do', example='do'),
            dict(g='o_e', kind='split', pid='uw', ipa='u', label='o_e can say /oo/, as in move', example='move'),
        ],
        groups=dict(
            T=dict(new=[], real=['son', 'ton', 'won', 'none', 'done', 'come', 'some', 'love', 'glove', 'month'], pseudo=[], spell=['son', 'come']),
            D=dict(new=[], real=['mother', 'brother', 'other', 'nothing', 'cover', 'front', 'wonder', 'do', 'to', 'move', 'lose', 'prove'], pseudo=[], spell=['mother', 'move']),
        ),
        heart=dict(who=(['wh', 'o'], ['h', 'uw'], [0])),
        heart_words=['who', 'two', 'of', 'one'],
        check=dict(real=['son', 'come', 'mother', 'do', 'move'], pseudo=[], dictation=['love']),
        sentences=['Tom, my son, will come with us.', 'Do not lose one glove in the cold.', 'Mother loves her son and her brother.', 'I love to go home on a cold day.'],
        story=dict(title='The Kite', text=(
            'Tom and his brother had a plan. They would fly a kite on the hill. "Come on," said Tom. "Do not lose the string." '
            'The wind was strong, and the kite went up and up. Tom had one hand on the string. His brother had the other. '
            '"Mother will love this," said Tom. Then the kite came to rest in the grass, and they ran to get it.')),
    ),
    # ------------------------------------------------------------------ u: put / cup (after oo)
    dict(
        id='L3.15.1', after='L3.15', title='u Says Two Sounds',
        goal='Read words where u says the short oo of book instead of the /u/ of cup: put, push, pull, full, bush. When a word does not sound right, try the next sound.',
        newToday='u as /oo/ (put, full, push), next to u as /u/ (cup)',
        review='u (cup), oo (book), sh, ll',
        heartLine='put, push, pull, full now follow a pattern.',
        pairs=[('u', 'UH')],
        now_regular=['put', 'push', 'pull', 'full'],
        intro=dict(
            say='The letter u usually says /u/, like cup. But in put, push and full it says the short oo from book. Listen: cup, put. Same letter, two sounds.',
            mouth='For the book sound, round your lips a little and keep your tongue still. For /u/ in cup, the mouth is open and relaxed.',
            note=None),
        rule=dict(title='u has two sounds',
                  text='Try /u/ first, cup. If it is not a word, flex to the short oo, book. It often says the book sound after p, b or f, before l, sh or t: put, pull, push, full, bush.',
                  examples=['cup', 'put', 'push', 'full']),
        units=[
            dict(g='u', kind='grapheme', pid='u', ipa='ʌ', label='u as in cup', example='cup'),
            dict(g='u', kind='grapheme', pid='uh', ipa='ʊ', label='u says the short oo, as in put', example='put'),
        ],
        groups=dict(
            T=dict(new=[], real=['put', 'push', 'pull', 'full', 'bush', 'bull', 'pudding', 'bushy', 'fully'], pseudo=[], spell=['put', 'bush']),
            D=dict(new=[], real=['pushing', 'pulling', 'pushed', 'cup', 'cut', 'rush', 'gull', 'dull', 'bus', 'hush'], pseudo=[], spell=['pull', 'rush']),
        ),
        heart=dict(),
        heart_words=[],
        check=dict(real=['put', 'full', 'push', 'cut', 'rush'], pseudo=[], dictation=['pull']),
        sentences=['Put the pudding in the bowl.', 'Push the cart, then pull the rope.', 'A full bush is by the pond.', 'The bull stood in the wood.'],
        story=dict(title='The Full Cart', text=(
            'Ben and Meg had a full cart of wood. Ben had to push. Meg had to pull. Up the hill it went, bit by bit. '
            'At the top, a bull stood by a bush. "Stop," said Meg. "Let us rest." They sat on the grass till the bull went back to its field. '
            'Then Ben and Meg ran home with the cart.')),
    ),
    # ------------------------------------------------------------------ wa: want, wash (after the war/wor lesson)
    dict(
        id='L4.02.1', after='L4.02', title='w Changes the Next Letter: wa',
        goal='Read words where a after w says /o/ instead of /a/: want, wash, watch, swan. When a word does not sound right, try the next sound.',
        newToday='wa as /wo/ (want, wash, watch, swan), and qua as /kwo/ (squad, squash)',
        review='war and wor (L4.2), w, a, sh, tch',
        heartLine='was, what: still tricky (a says /u/). water now follows the wa pattern.',
        pairs=[('wa', 'W AA'), ('wa', 'W AO'), ('qua', 'K W AA')],
        now_regular=['want', 'water'],
        intro=dict(
            say='Listen: wax. Now listen: want. In wax the a says /a/. But after w, the a often says /o/. Want, wash, watch. The w pulls the a round.',
            mouth='/o/ is open and round, like the start of octopus. For /a/ in wax the mouth is wide and flat.',
            note='Some speakers say wash with an r (warsh) or as /wawsh/; both are heard. The spelling wa still points to the /wo/ sound.'),
        rule=dict(title='wa says wo',
                  text='After w, a often says /o/, not /a/: want, wash, watch, swan, swap. Try /a/ first, wax. If it is not a word, flex to /o/, want. qu works the same way: squad, squash.',
                  examples=['want', 'wash', 'watch', 'squad']),
        units=[
            dict(g='wa', kind='grapheme', pid='w-aa', ipa='wɑ', label='a after w says /o/, as in want', example='want'),
            dict(g='wa', kind='grapheme', pid='w-ao', ipa='wɔ', label='wa can say /waw/, as in water', example='water'),
            dict(g='qua', kind='grapheme', pid='k-w-aa', ipa='kwɑ', label='a after qu says /o/, as in squad', example='squad'),
        ],
        groups=dict(
            T=dict(new=['wa', 'qua'], real=['want', 'wash', 'watch', 'swan', 'swap', 'wasp', 'wand'], pseudo=['wamp', 'swant'], spell=['want']),
            D=dict(new=[], real=['wad', 'squad', 'squash', 'squat', 'water', 'wax', 'wag', 'swam'], pseudo=['squap', 'wapt', 'swad'], spell=['wash', 'wax']),
        ),
        heart=dict(),
        heart_words=['was', 'what'],
        check=dict(real=['want', 'wash', 'swan', 'wax', 'squad'], pseudo=['wamp', 'swant', 'squap', 'wapt'], dictation=['watch']),
        sentences=['I want to wash the cat.', 'The swan sat by the water.', 'Do not swap the wand for a watch.', 'A wasp is on the squash.'],
        story=dict(title='The Swan', text=(
            'Pam and Dan went to the pond to watch the swan. The swan sat in the water and did not move. "I want to pet it," said Dan. '
            '"No," said Pam. "Do not. A swan can bite." Dan sat back. Then the swan got up, shook its wings, and swam off. '
            '"I wish I could swim like that," said Dan.')),
    ),
    # ------------------------------------------------------------------ ear (after air/are/ear/eer)
    dict(
        id='L4.04.1', after='L4.04', title='Near and Here: the ear Sound',
        goal='Hear and read the sound /ear/ (near, deer, here, pier) and learn that the spelling ear can also say /air/ (bear) and /er/ (learn).',
        newToday='the sound /ear/ (ɪr); new spellings ere (here) and ier (pier)',
        review='air, are, ear, eer (L4.4); ar, or, er, ir, ur',
        heartLine='there, where (they say /air/, like bear); earth',
        # CMUdict writes the same sound two ways: near = IH R, hear/here = IY R. Both are /ear/ (pid ih-r); the third item says so.
        pairs=[('ere', 'IH R'), ('ere', 'IY R', 'ih-r'), ('ier', 'IH R'), ('ier', 'IY R', 'ih-r'), ('ear', 'IY R', 'ih-r'), ('eer', 'IY R', 'ih-r'), ('ear', 'ER')],
        intro=dict(
            say='Listen: near, hear, deer. They all end with the same sound. It is /i/ and then /r/, slid together: ear. Say it with me: ear.',
            mouth='Smile a little and say /i/. Then pull your tongue back for /r/. It is one slide: i, r.',
            note='In some accents (England, Australia, South Africa) the r is not said and the sound is a gliding vowel (near sounds like nia). The letters are the same; either way of saying it is fine.'),
        rule=dict(title='ear has three sounds',
                  text='Try /ear/ first, near. If it is not a word, flex to /air/, bear. Then try /er/, learn. The spellings eer, ere and ier say /ear/ too: deer, here, pier.',
                  examples=['near', 'bear', 'learn', 'deer']),
        units=[
            dict(g='ear', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='ear as in near', example='near'),
            dict(g='eer', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='eer says /ear/, as in deer', example='deer'),
            dict(g='ere', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='ere says /ear/, as in here', example='here'),
            dict(g='ier', kind='grapheme', pid='ih-r', ipa='ɪɹ', label='ier says /ear/, as in pier', example='pier'),
            dict(g='ear', kind='grapheme', pid='eh-r', ipa='ɛɹ', label='ear can say /air/, as in bear', example='bear'),
            dict(g='ear', kind='grapheme', pid='er', ipa='ɝ', label='ear can say /er/, as in learn', example='learn'),
        ],
        groups=dict(
            T=dict(new=['ere', 'ier'], real=['near', 'hear', 'year', 'dear', 'fear', 'clear', 'gear', 'beard', 'deer', 'cheer', 'steer', 'peer'], pseudo=['plear', 'spleer'], spell=['near', 'deer']),
            D=dict(new=[], real=['here', 'mere', 'pier', 'tier', 'fierce', 'nearly', 'bear', 'wear', 'pear', 'learn', 'early', 'earn', 'search'], pseudo=['treer', 'bleer', 'gleer'], spell=['here', 'learn']),
        ),
        heart=dict(there=(['th', 'ere'], ['dh', 'eh-r'], [1]), where=(['wh', 'ere'], ['w', 'eh-r'], [1]), earth=(['ear', 'th'], ['er', 'th'], [0])),
        heart_words=['there', 'where', 'earth'],
        check=dict(real=['near', 'deer', 'here', 'pier', 'clear'], pseudo=['plear', 'spleer', 'treer', 'bleer', 'gleer'], dictation=['near']),
        sentences=['A deer is near the stream.', 'I can hear a bird here.', 'It is clear, and the pier is near.', 'Cheer for the team this year.'],
        story=dict(title='The Deer by the Stream', text=(
            'Meg and her dad sat near a stream. A deer came from the trees. It was a rare sight, and Meg did not make a peep. '
            'The deer drank, then lifted her chin. Did she hear them? Meg did not move. Then the deer turned and went back to the trees. '
            '"That was the best part of the year," said Meg.')),
    ),
    # ------------------------------------------------------------------ ure (after the ear lesson)
    dict(
        id='L4.04.2', after='L4.04.1', title='Sure and Pure: the ure Sound',
        goal='Hear and read the sound /ure/ (ʊr), the book sound with an r: pure, cure, lure, tour, poor.',
        newToday='the sound /ure/ (ʊr); spellings ure, our (tour) and oor (poor)',
        review='ear, eer (L4.4 and the ear lesson); the short oo of book',
        heartLine='sure (it starts with /sh/), your',
        pairs=[('ure', 'UH R'), ('ure', 'Y UH R'), ('our', 'UH R'), ('oor', 'UH R')],
        intro=dict(
            say='Listen: pure, cure, tour. They end with the same sound: ure. It is the short oo of book, and then /r/. In pure and cure a small /y/ slides in front, like cute. Say it with me: ure.',
            mouth='Round your lips a little, like for book. Then pull your tongue back for /r/. In pure and cure, start with a tiny /y/.',
            note='Many speakers say sure and poor with a different vowel (shur, por). Both are fine. The spellings ure, our and oor still point to this family.'),
        rule=dict(title='ure says ur',
                  text='ure says /ure/, the short oo of book and then /r/: lure, endure. After p or c it often adds a small y: pure, cure. our and oor can say it too: tour, poor.',
                  examples=['pure', 'lure', 'tour', 'poor']),
        units=[
            dict(g='ure', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='ure as in lure', example='lure'),
            dict(g='ure', kind='grapheme', pid='y-uh-r', ipa='jʊɹ', label='ure with a small y, as in pure', example='pure'),
            dict(g='our', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='our says /ure/, as in tour', example='tour'),
            dict(g='oor', kind='grapheme', pid='uh-r', ipa='ʊɹ', label='oor says /ure/, as in poor', example='poor'),
        ],
        groups=dict(
            T=dict(new=['ure', 'our', 'oor'], real=['pure', 'cure', 'lure', 'purely', 'cured', 'lured'], pseudo=['gure', 'vure'], spell=['pure']),
            D=dict(new=[], real=['tour', 'tours', 'detour', 'poor', 'moor', 'endure'], pseudo=['zure', 'wure'], spell=['tour', 'poor']),
        ),
        heart=dict(sure=(['s', 'ure'], ['sh', 'uh-r'], [0])),
        heart_words=['sure'],
        check=dict(real=['pure', 'lure', 'tour', 'poor', 'cured'], pseudo=['gure', 'vure', 'zure', 'wure'], dictation=['cure']),
        sentences=['The tour is not far.', 'A pure stream runs by the farm.', 'The poor cat is wet.', 'I am sure the cure will help.'],
        story=dict(title='The Tour', text=(
            'Meg went on a tour of the farm. The farmer led the way. They met a pig, a hen, and a poor sick goat. '
            '"Is there a cure?" asked Meg. "Rest and pure water," said the farmer. By the end of the week, the goat could run in the grass. '
            '"I am sure it feels much better," said Meg.')),
    ),
    # ------------------------------------------------------------------ ey, eigh, ei (after silent letters)
    dict(
        id='L4.08.1', after='L4.08', title='ey, eigh, ei: Other Ways to Spell /ay/ and /ee/',
        goal='Read words with ey, eigh and ei. ey says /ay/ in they and grey, and /ee/ in key and money. eigh and ei say /ay/ in eight and vein.',
        newToday='ey (they, key), eigh (eight), ei (vein): new spellings for sounds you know',
        review='ai, ay (a_e sound); ee, ea (ee sound); gn (silent g)',
        heartLine='they now follows a pattern.',
        pairs=[('ey', 'EY'), ('ey', 'IY'), ('eigh', 'EY'), ('ei', 'EY'), ('ei', 'IY')],
        now_regular=['they'],
        intro=dict(
            say='Listen: they, eight, vein. Three different spellings, and they all say /ay/, like the name of the letter a. And key, money, donkey: ey says /ee/ there. Same letters, two sounds.',
            mouth='/ay/ glides from a half-open mouth to a smile. /ee/ is a smile, tongue high.',
            note=None),
        rule=dict(title='ey, eigh and ei',
                  text='eigh says /ay/: eight, weigh. ei usually says /ay/ too: vein. ey says /ay/ in short words, they, grey, and /ee/ at the end of longer words, key, money. ei says /ee/ in ceiling. If it is not a word, try the other sound.',
                  examples=['they', 'eight', 'vein', 'money']),
        units=[
            dict(g='ey', kind='grapheme', pid='ey', ipa='eɪ', label='ey as in they', example='they'),
            dict(g='ey', kind='grapheme', pid='iy', ipa='i', label='ey can say /ee/, as in key', example='key'),
            dict(g='eigh', kind='grapheme', pid='ey', ipa='eɪ', label='eigh says /ay/, as in eight', example='eight'),
            dict(g='ei', kind='grapheme', pid='ey', ipa='eɪ', label='ei says /ay/, as in vein', example='vein'),
            dict(g='ei', kind='grapheme', pid='iy', ipa='i', label='ei can say /ee/, as in ceiling', example='ceiling'),
        ],
        groups=dict(
            T=dict(new=['ey', 'eigh', 'ei'], real=['they', 'grey', 'obey', 'prey', 'hey', 'eight', 'weigh', 'weight', 'sleigh', 'vein', 'veil', 'reign'], pseudo=['twey', 'gleigh'], spell=['they', 'eight']),
            D=dict(new=[], real=['key', 'money', 'honey', 'donkey', 'monkey', 'hockey', 'valley', 'chimney', 'kidney', 'jockey', 'ceiling', 'eighty'], pseudo=['tonkey', 'lunkey'], spell=['key', 'money']),
        ),
        heart=dict(),
        heart_words=[],
        check=dict(real=['they', 'eight', 'vein', 'key', 'money'], pseudo=['twey', 'gleigh', 'tonkey', 'lunkey'], dictation=['weigh']),
        sentences=['They have eight grey hens.', 'The monkey has a key.', 'A donkey is in the valley.', 'The weight of the sleigh is not great.'],
        story=dict(title='The Key to the Shed', text=(
            'A grey donkey and a monkey lived in a green valley. In the shed was a jar of honey. The monkey had the key. '
            'But the key did not turn. "Hey," said the donkey, "it is the wrong key!" They looked at the eight keys on the ring. '
            'The monkey tried one key, then the next. At last the lock gave way. They ate the honey in the sun.')),
    ),
    # ------------------------------------------------------------------ ou (after ph/gh)
    dict(
        id='L4.10.2', after='L4.10.1', title='ou Says Five Sounds',
        goal='Read words with ou. ou says /ow/ in out, /oo/ in soup, /u/ in touch, the short oo in could, and /oa/ in shoulder. When a word does not sound right, try the next sound.',
        newToday='ou as /oo/ (soup, you), /u/ (touch, young), short oo (could, would, should) and /oa/ (shoulder)',
        review='ou (out, loud) (L4.6), oo, ow',
        heartLine='could, would, should, you, young, country now follow a pattern. your stays tricky.',
        pairs=[('ou', 'UW'), ('ou', 'AH'), ('ould', 'UH D'), ('ou', 'OW')],
        now_regular=['could', 'would', 'should', 'you'],
        intro=dict(
            say='You already know ou in out and loud. But ou is a busy spelling. In soup it says /oo/. In touch it says /u/. In could it says the short oo of book. Listen: out, soup, touch, could. Same letters, new sounds.',
            mouth='Say each one slowly and watch your lips: /ow/ opens wide, /oo/ rounds small, /u/ is relaxed.',
            note=None),
        rule=dict(title='ou has five sounds',
                  text='Try /ow/ first, out. If it is not a word, flex: /oo/, soup, then /u/, touch. The chunk ould says the short oo: could, would, should. In shoulder it says /oa/.',
                  examples=['out', 'soup', 'touch', 'could']),
        units=[
            dict(g='ou', kind='grapheme', pid='aw', ipa='aʊ', label='ou as in out', example='out'),
            dict(g='ou', kind='grapheme', pid='uw', ipa='u', label='ou says /oo/, as in soup', example='soup'),
            dict(g='ou', kind='grapheme', pid='u', ipa='ʌ', label='ou says /u/, as in touch', example='touch'),
            dict(g='ould', kind='pattern', pid='uh-d', ipa='ʊd', label='ould says the short oo, as in could', example='could'),
            dict(g='ou', kind='grapheme', pid='ow', ipa='oʊ', label='ou can say /oa/, as in shoulder', example='shoulder'),
        ],
        groups=dict(
            T=dict(new=['ould'], real=['out', 'loud', 'cloud', 'soup', 'group', 'you', 'youth', 'touch', 'young', 'country'], pseudo=['bloud', 'vound'], spell=['soup', 'touch']),
            D=dict(new=[], real=['couple', 'double', 'trouble', 'touchy', 'shoulder', 'boulder', 'could', 'would', 'should', 'mouth', 'round'], pseudo=['gloun', 'plount', 'frouch'], spell=['could', 'young']),
        ),
        heart=dict(),
        heart_words=['your'],
        check=dict(real=['out', 'soup', 'touch', 'could', 'young'], pseudo=['bloud', 'vound', 'gloun', 'plount'], dictation=['group']),
        sentences=['Stir the soup in the round pot.', 'You can touch the soft young pup.', 'The group has trouble with the double lock.', 'She could not hear the loud youth.'],
        story=dict(title='The Salty Soup', text=(
            'A young man made soup for a group of his pals. He mixed the pot round and round. Too much salt went in. '
            '"Not good," he said, "now I have trouble!" One pal took a sip of the soup. "It is a bit salty," she said. '
            '"You could add some milk." He did, and the soup was fine. They sat on the grass with the pot and ate the whole lot.')),
    ),
    # ------------------------------------------------------------------ ough, augh (after the ou lesson)
    dict(
        id='L4.10.3', after='L4.10.2', title='ough and augh: Letters with Many Sounds',
        goal='Read common words with ough and augh. ough has the most sounds of any spelling in English: though, through, tough, cough, bought, bough. Learn them in word families, and try the next family when a word does not sound right.',
        newToday='ough (6 sounds) and augh (2 sounds), learned as word families',
        review='gh (L4.9), ou (all five sounds), al, aw, au',
        heartLine='enough, laugh (still tricky, but now they match a family)',
        now_regular=['laugh'],
        pairs=[('ough', 'OW'), ('ough', 'UW'), ('ough', 'AH F'), ('ough', 'AO F'), ('ough', 'AO'), ('ough', 'AW'), ('augh', 'AE F'), ('augh', 'AO')],
        intro=dict(
            say='ough is the busiest spelling in English. It can say /oa/ in though, /oo/ in through, /uf/ in tough, /off/ in cough, and /aw/ in bought. We learn it in families. Listen: though, through, tough, cough, bought.',
            mouth='Do not try to sound out ough letter by letter. Learn each family as a group, and say each word aloud.',
            note=None),
        rule=dict(title='ough is learned in families',
                  text='ough has six sounds: though, dough (/oa/); through (/oo/); tough, rough (/uf/); cough, trough (/off/); bought, thought, brought, fought, ought (/aw/ + t); bough, drought (/ow/). augh says /af/ in laugh and /aw/ in caught, taught. For a new word, try each family in turn.',
                  examples=['though', 'through', 'tough', 'bought']),
        units=[
            dict(g='ough', kind='grapheme', pid='ow', ipa='oʊ', label='ough as in though', example='though'),
            dict(g='ough', kind='grapheme', pid='uw', ipa='u', label='ough says /oo/, as in through', example='through'),
            dict(g='ough', kind='grapheme', pid='ah-f', ipa='ʌf', label='ough says /uf/, as in tough', example='tough'),
            dict(g='ough', kind='grapheme', pid='ao-f', ipa='ɔf', label='ough says /off/, as in cough', example='cough'),
            dict(g='ough', kind='grapheme', pid='ao', ipa='ɔ', label='ough says /aw/, as in bought', example='bought'),
            dict(g='ough', kind='grapheme', pid='aw', ipa='aʊ', label='ough says /ow/, as in bough', example='bough'),
            dict(g='augh', kind='grapheme', pid='ae-f', ipa='æf', label='augh says /af/, as in laugh', example='laugh'),
            dict(g='augh', kind='grapheme', pid='ao', ipa='ɔ', label='augh says /aw/, as in caught', example='caught'),
        ],
        groups=dict(
            T=dict(new=['ough', 'augh'], real=['though', 'dough', 'although', 'through', 'tough', 'rough', 'cough', 'bought', 'thought', 'brought', 'fought', 'ought'], pseudo=[], spell=['though', 'tough']),
            D=dict(new=[], real=['bough', 'drought', 'trough', 'laugh', 'caught', 'taught', 'daughter', 'naughty'], pseudo=[], spell=['through', 'caught']),
        ),
        heart=dict(enough=(['e', 'n', 'ough'], ['i', 'n', 'ah-f'], [0])),
        heart_words=['enough'],
        check=dict(real=['though', 'through', 'tough', 'cough', 'bought'], pseudo=[], dictation=['thought']),
        sentences=['I thought I bought a loaf, but it was dough.', 'It is tough to cough and laugh.', 'The cat caught a bug and brought it to the barn.', 'Although it was rough, they fought on.'],
        story=dict(title='The Rough Road', text=(
            'Sam and his daughter set off on a rough road. Though the road was long, they did not stop. '
            'They went through a dark wood and up a steep hill. Sam began to cough, and his daughter gave him a drink. '
            '"It is tough," he said, "but we will not quit." At the top they sat, and they both began to laugh. '
            'They thought it was the best day they had ever had.')),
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
            T=dict(new=['stle'], real=['castle', 'whistle', 'hustle', 'bustle', 'rustle', 'wrestle', 'thistle', 'nestle'], pseudo=['gastle', 'pistle'], spell=['castle']),
            D=dict(new=['sten', 'ften'], real=['listen', 'glisten', 'fasten', 'often', 'soften'], pseudo=['dasten', 'fisten'], spell=['listen', 'often']),
        ),
        heart=dict(),
        heart_words=[],
        check=dict(real=['castle', 'whistle', 'listen', 'fasten', 'often'], pseudo=['gastle', 'pistle', 'dasten', 'fisten'], dictation=['castle']),
        sentences=['Listen to the whistle.', 'We often rest at the castle.', 'Fasten the strap, then rustle the leaves.', 'The wet grass will soften the fall.'],
        story=dict(title='The Sand Castle', text=(
            'Ben and his mother made a castle on the sand. They often came to the beach on a hot day. '
            '"Listen," said Ben. "I can hear the waves." The wind began to rustle in the grass. Ben put a flag on the top of the castle. '
            'Then the tide came in and began to soften the walls. The castle fell, bit by bit. "We can make it again," said his mother.')),
    ),
    # ------------------------------------------------------------------ zh (after -tion/-sion)
    dict(
        id='L4.11.1', after='L4.11', title='The Buzzing Sound: zh',
        goal='Hear and read the sound /zh/, the buzzing twin of /sh/, in measure, treasure, vision and beige.',
        newToday='the sound /zh/ (ʒ); spellings sure (measure), sion (vision), ge (beige)',
        review='sh, -sion, -tion, ge (soft g)',
        heartLine='garage (the last sound is /zh/)',
        pairs=[('sure', 'ZH ER'), ('ge', 'ZH')],
        prefer={'sion': 'ZH AH N', 'sure': 'ZH ER', 'ge': 'ZH'},
        intro=dict(
            say='You know /sh/, like ship. Now say it again, and turn your voice on: /zh/. It buzzes. Listen: vision, measure, treasure. The middle sound is /zh/. English has no letter for it. It hides inside other spellings.',
            mouth='Say /sh/ and keep your lips pushed forward. Put a finger on your throat and turn your voice on: it buzzes. That is /zh/.',
            note=None),
        rule=dict(title='The sound zh',
                  text='/zh/ is the buzzing twin of /sh/. It has no letter of its own. It is spelled s in sure and sion (measure, vision) and ge in some words (beige). In -sure, the sound is /zher/.',
                  examples=['measure', 'vision', 'treasure', 'beige']),
        units=[
            dict(g='sure', kind='pattern', pid='zh-er', ipa='ʒɝ', label='sure says /zher/, as in measure', example='measure'),
            dict(g='sion', kind='grapheme', pid='zh-ah-n', ipa='ʒʌn', label='sion says /zhun/ after a vowel, as in vision', example='vision'),
            dict(g='ge', kind='grapheme', pid='zh', ipa='ʒ', label='ge can say /zh/, as in beige', example='beige'),
        ],
        groups=dict(
            T=dict(new=['sure'], real=['measure', 'pleasure', 'treasure', 'vision', 'division'], pseudo=['lision', 'bosion'], spell=['measure']),
            D=dict(new=[], real=['leisure', 'fusion', 'version', 'beige'], pseudo=['tusion', 'kesion', 'nision'], spell=['vision', 'treasure']),
        ),
        heart=dict(garage=(['g', 'ar', 'a', 'ge'], ['g', 'er', 'aa', 'zh'], [1, 2, 3])),
        heart_words=['garage'],
        check=dict(real=['measure', 'vision', 'treasure', 'beige', 'pleasure'], pseudo=['lision', 'bosion', 'tusion', 'kesion', 'nision'], dictation=['measure']),
        sentences=['It is a pleasure to measure the treasure.', 'A beige hat is on the shelf.', 'Pam has good vision.', 'I read this version of the story.'],
        story=dict(title='The Map', text=(
            'Meg and Dan found a map in a box. On the map was a spot with a red cross. "Measure ten steps from the tree," said Meg. '
            'They stepped and counted. At ten steps, Dan dug in the sand. Out came a small beige bag. In the bag was a shell and a note. '
            '"The best treasure is the fun of the hunt," said the note. They laughed, and they put the shell back for the next pair to find.')),
    ),
    # ------------------------------------------------------------------ schwa (after breaking words apart)
    dict(
        id='L4.12.1', after='L4.12', title='The Weakest Sound: uh (schwa)',
        goal='Hear and read the weak /uh/ (schwa), the most common vowel sound in English. It hides in the syllable you do not stress: about, sofa, banana, listen.',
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
            T=dict(new=['ə'], real=['about', 'ago', 'away', 'alone', 'asleep', 'banana', 'sofa', 'salad', 'lemon', 'melon'], pseudo=[('zemma', 'Z EH1 M AH0'), ('pidon', 'P IH1 D AH0 N')], spell=['sofa']),
            D=dict(new=[], real=['pencil', 'button', 'cotton', 'lesson', 'wagon', 'ribbon', 'robin', 'seven', 'open', 'problem', 'animal', 'pilot'], pseudo=[('bunam', 'B AH1 N AH0 M'), ('kelab', 'K EH1 L AH0 B'), ('sabon', 'S AE1 B AH0 N')], spell=['lemon', 'button']),
        ),
        heart=dict(),
        heart_words=['a', 'the', 'of', 'to'],
        check=dict(real=['about', 'sofa', 'lemon', 'pencil', 'animal'], pseudo=[('zemma', 'Z EH1 M AH0'), ('pidon', 'P IH1 D AH0 N'), ('bunam', 'B AH1 N AH0 M'), ('kelab', 'K EH1 L AH0 B'), ('sabon', 'S AE1 B AH0 N')], dictation=['sofa']),
        sentences=['I sat on a sofa and ate a banana.', 'A robin sat on the wagon.', 'Put the pencil on the sofa.', 'Open the box and find a button.'],
        story=dict(title='The Lemon Tree', text=(
            'Mom has a lemon tree. A robin sat in it all day. "Do not go away," said Ben to the robin. '
            'Mom took a lemon and made a drink. Ben had the drink on the porch, and the robin hopped about. '
            'When Ben got up, the bird flew into the tree. "Come back again," said Ben.')),
    ),
    # ------------------------------------------------------------------ -est (after suffix spelling)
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
                  text='-er means more: tall, taller. -est means most: tall, tallest. The base word follows the spelling rules: big, bigger, biggest; nice, nicer, nicest; happy, happier, happiest. In best and nest the e is stressed, not the ending.',
                  examples=['tallest', 'biggest', 'nicest', 'happiest']),
        units=[
            dict(g='est', kind='suffix', pid='ah-s-t', ipa='ʌst', label='-est means the most (said quickly, /ist/ or /ust/)', example='tallest'),
        ],
        groups=dict(
            T=dict(new=['est'], real=['fastest', 'tallest', 'smallest', 'oldest', 'coldest', 'kindest', 'biggest', 'hottest', 'saddest'], pseudo=['blunkest', 'glumpest'], spell=['fastest']),
            D=dict(new=[], real=['thinnest', 'nicest', 'latest', 'largest', 'widest', 'happiest', 'funniest', 'easiest', 'best', 'nest', 'forest', 'taller', 'bigger', 'nicer'], pseudo=['stimpest', 'frendest', 'blunkest'], spell=['biggest', 'nicest']),
        ),
        heart=dict(),
        heart_words=[],
        check=dict(real=['fastest', 'biggest', 'nicest', 'happiest', 'oldest'], pseudo=['blunkest', 'glumpest', 'stimpest', 'frendest'], dictation=['tallest']),
        sentences=['The cat is fat, the dog is fatter, and the pig is the fattest.', 'This is the biggest hill and that is the smallest.', 'It is the coldest day of the year.', 'Meg is the happiest and the funniest.'],
        story=dict(title='Three Hills', text=(
            'Ben and Meg saw three hills. The first hill was small. The next hill was taller. The last hill was the tallest of all. '
            '"Let us go up the tallest hill," said Meg. It was hard, and the path was steep. At the top the wind was cold. '
            '"This is the best spot in the land," said Ben. They sat and ate bread, and it was the nicest lunch of the year.')),
    ),
    # ------------------------------------------------------------------ -ish
    dict(
        id='L4.13.2', after='L4.13.1', title='-ish: a Little Bit Like',
        goal='Read words that end in -ish. As an ending it means a little bit like (reddish, tallish). In other words, ish is just the last chunk (finish, punish). It says /ish/ and is not stressed.',
        newToday='the ending -ish (/ish/): reddish; and the chunk ish in finish, polish',
        review='sh, -ed, -er (L2); doubling and drop-e (L4.13); -est',
        heartLine='none new',
        pairs=[],
        intro=dict(
            say='Listen: red. Reddish. Reddish means a little bit red, not fully red. Add -ish to a word to say a little bit like it: greenish, pinkish. And -ish is also the end of some words that are not made this way: fish, finish, polish.',
            mouth='-ish is said quickly: /ish/, with a short i and a /sh/.',
            note=None),
        rule=dict(title='-ish',
                  text='-ish means a little bit like: reddish, pinkish, foolish. Read the base word and then add /ish/. Some words just end in ish: finish, punish, polish. Say the last chunk quickly: /ish/.',
                  examples=['reddish', 'pinkish', 'finish', 'polish']),
        units=[
            dict(g='ish', kind='suffix', pid='ih-sh', ipa='ɪʃ', label='-ish means a little bit like', example='reddish'),
        ],
        groups=dict(
            T=dict(new=['ish'], real=['reddish', 'greenish', 'bluish', 'pinkish', 'selfish', 'foolish', 'sheepish', 'bookish', 'childish', 'boyish', 'snobbish'], pseudo=['zibbish', 'drenkish'], spell=['reddish']),
            D=dict(new=[], real=['finish', 'punish', 'polish', 'vanish', 'publish', 'radish', 'garnish', 'furnish', 'perish', 'cherish', 'fish', 'wish', 'dish'], pseudo=['glunkish', 'stampish', 'frobbish'], spell=['finish', 'polish']),
        ),
        heart=dict(),
        heart_words=[],
        check=dict(real=['reddish', 'selfish', 'foolish', 'finish', 'polish'], pseudo=['zibbish', 'drenkish', 'glunkish', 'stampish'], dictation=['pinkish']),
        sentences=['The sky is bluish and the hill is greenish.', 'Finish the fish and the radish.', 'A bookish man will polish the lamp.', 'Do not be selfish or foolish.'],
        story=dict(title='The Paint Pots', text=(
            'Meg had three pots of paint. One was reddish. One was bluish. One was greenish. She began to paint a big wall. '
            'The reddish paint made a sun. The bluish paint made a sky. The greenish paint made a hill. '
            'When she had to finish, the wall looked bright and happy. "It is a bit foolish," she said, "but I love it."')),
    ),
]
