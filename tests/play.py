"""A small autoplayer for the course engine's sittings (Level 1, mouse only), used by the weakness-record tests and by tools/make_db_v1_fixture.py.

It reads the screen the way tools/engine-compat/tools/drive.py does (same selectors) and answers what is asked; `wrong` says which answers to
get wrong on purpose: a set of words/letters answered wrong on the FIRST try of a read-and-pick, letter pick or tile build.
Nothing here writes into the repository.
"""
import json, pathlib, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEX = json.loads((ROOT / 'engine/content/lexicon.json').read_text())
GPC = json.loads((ROOT / 'engine/content/gpc.json').read_text())
G2P = {o['g']: o['p'] for o in GPC['order']}
PID2G = {}
for o in GPC['order']: PID2G.setdefault(o['p'], o['g'])
for f in sorted((ROOT / 'engine/content/levels').glob('L*.json')):
    b = json.loads(f.read_text())
    for k, e in b['lexicon'].items():
        if k not in LEX: LEX[k] = e
    G2P.update(b['g2p'])
    for g, p in b['g2p'].items(): PID2G.setdefault(p, g)


def onboard(page, track='A'):
    """A profile and straight into the first sitting (the engine's own test hook)."""
    import _onb
    page.set_default_timeout(6000)
    _onb.quick(page, track)


def step(page, wrong, state):
    """One reaction to whatever is on screen. Returns 'end' when the end screen shows."""
    time.sleep(0.12)
    if page.locator('#teacher-start, .startbtn').count(): page.locator('.startbtn').first.click(); return None
    if page.locator('.endscreen').count(): return 'end'
    mt = page.locator('.mt')                                     # My turn (on by default): tap the microphone, say it, "I said it right"; no microphone = the old buttons come back
    if mt.count():
        st = mt.first.get_attribute('data-state')
        if st == 'ready' and page.locator('.mt-mic').is_visible(): page.click('.mt-mic'); return None
        if st == 'listening': time.sleep(1.2); page.click('.mt-stop'); return None
        if st == 'choose': page.click('.mt-right'); return None
        if st in ('asking', 'hearing', 'confirmed', 'repair'): return None
    if page.locator('button.lettercard:not(.small)').count(): page.click('button.lettercard:not(.small)'); time.sleep(0.2)
    if page.locator('canvas.trace').count():
        tg = page.evaluate('window.__engine.traceGuide'); cv = page.locator('canvas.trace').bounding_box()
        if tg and cv:
            x0, y0, x1, y1 = tg['box']; k = cv['width'] / 300
            for _ in range(2):
                if not page.locator('canvas.trace').count() or page.locator('.foot .next:not([hidden])').count(): break
                page.mouse.move(cv['x'] + x0 * k, cv['y'] + y0 * k); page.mouse.down(); y = y0
                while y <= y1:
                    page.mouse.move(cv['x'] + x0 * k, cv['y'] + y * k, steps=3); page.mouse.move(cv['x'] + x1 * k, cv['y'] + y * k, steps=6); y += 7
                page.mouse.up(); time.sleep(0.5)
    nxt_tile = page.locator('.printed.tiles .g.next')
    if nxt_tile.count(): nxt_tile.first.click(); return None
    if page.locator('.saidit').count() and page.locator('.saidit').is_visible(): page.click('.saidit'); return None
    l1 = page.locator('.l1-opts .opt[data-ok] .opt-pick:not([disabled])')
    if l1.count(): l1.first.click(); time.sleep(0.25); return None
    picks = page.locator('.options:not(.three):not(.l1-opts) .opt-pick:not([disabled])')
    if picks.count() in (3, 4):                                  # the read-and-pick gate
        word = page.evaluate("window.__engine.trace.filter(e => e.type === 'gate-show').slice(-1)[0].word")
        att = page.evaluate("window.__engine.trace.filter(e => e.type === 'attempt').slice(-1)[0].n")
        miss = (word in wrong and att == 1) or (word + '#2' in wrong and att <= 2)
        sel = '.opt:not([data-cell=target]) .opt-pick' if miss else '.opt[data-cell=target] .opt-pick'
        if word + '#vowel' in wrong and att == 1: sel = '.opt[data-cell=vowel] .opt-pick'
        page.locator(sel).first.click(); time.sleep(0.3); return None
    warm = page.locator('.options.three .opt')
    if warm.count() and page.locator('.lettercard.small').count():
        letter = page.inner_text('.lettercard.small').strip()
        first = not state.setdefault('warm', {}).get(letter)
        state['warm'][letter] = True
        if first and ('w:' + letter) in wrong:
            page.locator(f".options.three .opt:not([data-sound='{letter}']) .opt-pick").first.click(); time.sleep(0.3); return None
        page.locator(f".options.three .opt[data-sound='{letter}'] .opt-pick").click(); time.sleep(0.3); return None
    tb = page.locator('.tray .tilebtn[data-letter]:not(.wrong):not(.right)')
    if tb.count():                                               # letter pick: which letter makes this sound
        pid = page.get_attribute('.speaker.big', 'data-key').split(':')[1]
        cands = [t for t in page.evaluate("[...document.querySelectorAll('.tray .tilebtn[data-letter]:not(.wrong)')].map(b => b.dataset.letter)") if G2P.get(t) == pid]
        taught = page.evaluate("window.__engine.trace.filter(e => e.type === 'step' && e.letter).map(e => e.letter)")
        g = next((l for l in reversed(taught) if l in cands), cands[0] if cands else PID2G[pid])
        key = f'l:{g}#{state.get("lp", 0)}'
        state['lp'] = state.get('lp', 0) + 1
        if key in wrong or 'l:*' in wrong and not state.get('did-wrong-letter'):
            state['did-wrong-letter'] = True
            other = [t for t in page.evaluate("[...document.querySelectorAll('.tray .tilebtn[data-letter]')].map(b => b.dataset.letter)") if t != g]
            if other: page.click(f".tilebtn[data-letter='{other[0]}']"); time.sleep(0.3); return None
        page.click(f".tilebtn[data-letter='{g}']"); time.sleep(0.3); return None
    if page.locator('.slot').count() and page.locator('.tray .tilebtn[data-g]').count():   # tile build
        w = page.get_attribute('.speaker.big', 'data-key').split(':', 1)[1]; g = LEX[w]['g']
        slots = page.evaluate("[...document.querySelectorAll('.slot')].map(s => [s.dataset.g || '', s.classList.contains('wrong')])")
        if any(bad for _, bad in slots):                          # a miss: take the wrong tiles back out
            for i, (_, bad) in enumerate(slots):
                if bad: page.locator('.slot').nth(i).click(); time.sleep(0.1)
            return None
        idx = next((i for i, (v, _) in enumerate(slots) if not v), None)
        if idx is None: return None                               # full and right: the screen is moving on
        tiles = page.locator('.tray .tilebtn[data-g]:not([disabled])')
        if idx == 0 and ('t:' + w) in wrong and not state.get('t:' + w) and len(set(g)) > 1:
            state['t:' + w] = True                                # first try wrong on purpose: a different tile in the first slot
            other = [t for t in page.evaluate("[...document.querySelectorAll('.tray .tilebtn[data-g]:not([disabled])')].map(b => b.dataset.g)") if t != g[0]]
            if other: page.locator(f".tray .tilebtn[data-g='{other[0]}']:not([disabled])").first.click(); time.sleep(0.15); return None
        mine = page.locator(f".tray .tilebtn[data-g='{g[idx]}']:not([disabled])")
        (mine if mine.count() else tiles).first.click(); time.sleep(0.15); return None
    if page.locator('.printed.tricky').count():
        w = page.evaluate("[...document.querySelectorAll('.printed.tricky .g')].map(x => x.textContent).join('')")
        e = LEX.get(w) or LEX.get(w.lower())
        for i in (e or {}).get('heartIdx', []):
            b = page.locator(f".printed.tricky .g[data-i='{i}']")
            if 'heart' not in (b.get_attribute('class') or ''): b.click(); time.sleep(0.2)
    if page.locator('.page .word').count() and page.locator('.row .btn:not([hidden])').count():
        page.locator('.page .word').first.click(); time.sleep(0.6); page.locator('.page .word').first.click(); time.sleep(0.4); page.locator('.row .btn').first.click(); return None
    ans = page.locator('.answer:not(.chosen)')
    if ans.count() == 3: ans.first.click(); return None
    nb = page.locator('.foot .next:not([hidden]):not([disabled])')
    if nb.count(): nb.click(); return None
    return None


def play_sitting(page, key, wrong=(), secs=150):
    """Run one sitting by `key` (e.g. 'L1.02:A:A') to its end screen. `wrong` = answers to miss on the first try (see the module docstring)."""
    page.evaluate('(k) => { window.__engine.trace.length = 0; window.__engine.app.sitting(k); }', key)
    state, end = {}, time.time() + secs
    while time.time() < end:
        try:
            if step(page, set(wrong), state) == 'end': return True
        except Exception as e:      # a screen changed under the click: look again
            if 'Timeout' not in str(e) and 'detached' not in str(e) and 'Target' not in str(e): pass
    raise AssertionError(f'sitting {key} did not finish in {secs}s; on screen: ' + page.evaluate("(document.querySelector('.screen,.home,.endscreen')||document.body).innerText.slice(0, 160)"))
