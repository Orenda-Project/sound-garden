"""M1b part 2: a wrong pick is calm. After a real wrong pick in the first-run mini-lesson (both tracks), the wrong card has no animation, no
"Oops" label, and no red or orange in its own colours; nothing in the page is shaking. Run against a production build."""
import pytest
from conftest import ROOT
from _onb import walk

INSPECT = """() => {
  const bad = [];
  // red, orange, coral, brown: the red channel clearly ahead of green and blue
  const hot = (c) => { const m = c.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/); if (!m) return false; const [r, g, b] = [+m[1], +m[2], +m[3]]; return r - Math.max(g, b) > 24; };
  const cards = [...document.querySelectorAll('.opt.wrong, .tilebtn.wrong, .slot.wrong')];
  for (const el of cards) for (const e of [el, ...el.querySelectorAll('*')]) {
    const s = getComputedStyle(e);
    if (s.animationName !== 'none') bad.push('animation ' + s.animationName + ' on ' + e.className);
    for (const p of ['backgroundColor', 'color', 'borderTopColor', 'outlineColor']) if (hot(s[p])) bad.push(p + ' ' + s[p] + ' on ' + e.className);
    for (const m of (s.boxShadow.match(/rgba?\\([^)]*\\)/g) || [])) if (hot(m)) bad.push('shadow ' + m + ' on ' + e.className);
    for (const pe of ['::after', '::before']) { const c = getComputedStyle(e, pe).content; if (/oops/i.test(c)) bad.push(pe + ' content ' + c); }
  }
  const moving = document.getAnimations().map((x) => x.animationName || '').filter((n) => /shake|nope/i.test(n));
  return { cards: cards.length, bad, moving, oops: /\\boops\\b/i.test(document.body.innerText) };
}"""


@pytest.mark.parametrize('track', ['A', 'B'])
def test_wrong_pick_is_calm(ctx, site, builds, track):
    site.root = builds['a']
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')
    out = {}

    def at(name):
        if name == 'round1-miss': out.update(pg.evaluate(INSPECT))
    walk(pg, track, shot=at)
    assert out['cards'] >= 1, 'the miss did not leave a wrong card to inspect'
    assert out['bad'] == [], out['bad']
    assert out['moving'] == []
    assert not out['oops']
    pg.close()


def test_one_miss_token_no_shake_in_source():
    """The source side: one --miss token in garden.css, no shake keyframes, no 'Oops' content anywhere in the engine's CSS."""
    css = {p: p.read_text() for p in (ROOT / 'engine/app/src').rglob('*.css')}
    for p, t in css.items():
        assert 'keyframes shake' not in t and 'keyframes nope' not in t and 'ss-shake' not in t, p
        assert "content: 'Oops'" not in t, p
    defs = [p.name for p, t in css.items() if '--miss:' in t]
    assert defs == ['garden.css'], defs
    for p, t in css.items():
        for line in t.splitlines():
            if '.wrong' in line:
                assert '--oops' not in line and '--bad' not in line, (p.name, line[:120])
