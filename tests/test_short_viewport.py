"""PR 4 review blocker: with orientation `any`, a phone held sideways (640x360, 800x360) must show the buttons a learner taps without scrolling.
tools/check_short_viewport.py walks the real first run and the first sittings of Level 1 on both tracks (child and grown-up looks) with the course driver and, on every
new screen, checks that each primary control is inside the viewport at scroll 0 (a control that is sticky or fixed counts as pinned and is allowed)."""
import subprocess, sys, pytest
from conftest import ROOT


@pytest.mark.parametrize('vp', ['640x360', '800x360'])
def test_primary_controls_in_view_without_scrolling(site, builds, vp):
    site.root = builds['a']
    port = site.url.rstrip('/').rsplit(':', 1)[1]
    r = subprocess.run([sys.executable, 'tools/check_short_viewport.py', '--port', port, '--vp', vp, '--until', 'L1.01'], cwd=ROOT, capture_output=True, text=True, timeout=1500)
    assert r.returncode == 0, r.stdout[-3500:] + r.stderr[-1500:]
    assert 'screens' in r.stdout and int(r.stdout.split('SHORT VIEWPORT')[1].split()[1]) >= 12, r.stdout[-800:]   # it really visited the screens
