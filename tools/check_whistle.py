#!/usr/bin/env python3
"""Listening-files gate (static): the optional on-device listener (Cactus Whistle) is kept in the repo, served from our own origin, and licensed.
  1. every file in engine/app/src/myturn/files.json exists in public/whistle/ with exactly that size and SHA-256, and no other model file is there
  2. each shipped file has its licence on disk (LICENSE-*.txt in public/whistle/) and an entry in NOTICE
  3. every file stays under GitHub's 100 MB limit (and the folder under 40 MB, so a deploy stays light)
  4. the code in engine/app/src/myturn/ makes no request to another site (no http(s):// string in a fetch/Worker/importScripts/import call) and the cache name
     is a sound-garden-... name that is neither sg-v1 nor sound-garden-code-*
  5. the service worker leaves /whistle/ alone (the page keeps those files in their own cache)
  6. the listening model is off by default (flag.js reads a stored setting that is missing on a fresh device); My turn is on by default; the lesson screens only load myturn/ after turnOn(); and only hear.js (the model's side) may import model.js / listen.js / match.js, and it is only loaded when listen is on
  7. the round-2 sound checker (myturn/sc-*.js, soundcheck.js, public/soundcheck/): files match sc-files.json, own cache name, the service worker leaves /soundcheck/ alone,
     off by default and only on with listening, loaded only behind canCheck(pid) and soundCheckOn(), and only for the ten ROUND-2 sounds
Exit 1 on a problem."""
import hashlib, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
bad = []
files = json.loads((R / 'engine/app/src/myturn/files.json').read_text())
W = R / 'public/whistle'

for f in files['files']:
    p = W / f['name']
    if not p.exists(): bad.append(f"missing: public/whistle/{f['name']}"); continue
    b = p.read_bytes()
    if len(b) != f['size']: bad.append(f"size: {f['name']} is {len(b)}, files.json says {f['size']}")
    if hashlib.sha256(b).hexdigest() != f['sha256']: bad.append(f"sha256: {f['name']} differs from files.json")
    if len(b) > 99 * 1024 * 1024: bad.append(f"over GitHub's 100 MB: {f['name']}")
names = {f['name'] for f in files['files']}
for p in W.iterdir():
    if p.name not in names and not p.name.startswith('LICENSE') and p.name != 'NOTICE': bad.append(f'not in files.json: public/whistle/{p.name}')
total = sum(p.stat().st_size for p in W.iterdir())
if total > 40 * 1024 * 1024: bad.append(f'public/whistle is {total / 1048576:.1f} MB, over the 40 MB allowance')

notice = (R / 'NOTICE').read_text() if (R / 'NOTICE').exists() else ''
for n in ['whistle.cact', 'cactus.wasm', 'cactus.js']:
    if n not in notice: bad.append(f'NOTICE has no entry for {n}')
for lic in ['LICENSE-whistle.txt', 'LICENSE-cactus-engine.txt']:
    t = (W / lic).read_text() if (W / lic).exists() else ''
    if 'Apache License' not in t: bad.append(f'public/whistle/{lic} is missing or is not the Apache-2.0 text')
if 'Apache-2.0' not in notice: bad.append('NOTICE does not name the licence (Apache-2.0)')

src = R / 'engine/app/src/myturn'
for p in sorted(src.glob('*.js')):
    if p.name.endswith('.test.js'): continue
    for n, line in enumerate(p.read_text().split('\n'), 1):
        code = re.sub(r'//.*$', '', line) if 'http://' not in line and 'https://' not in line else line
        if re.search(r"(fetch|Worker|importScripts|import|XMLHttpRequest|sendBeacon|WebSocket|EventSource)\s*\(\s*['\"`]\s*(https?:)?//", code): bad.append(f'other site: {p.relative_to(R)}:{n}: {line.strip()[:100]}')
        if re.search(r"['\"`]https?://[^'\"`]*['\"`]", code) and not line.strip().startswith(('*', '/*', '//')): bad.append(f'a web address in code: {p.relative_to(R)}:{n}: {line.strip()[:100]}')
cache = files['cache']
if not cache.startswith('sound-garden-') or cache == 'sg-v1' or cache.startswith('sound-garden-code-'): bad.append(f'cache name {cache!r} breaks the naming rules in public/sw.js')

sw = (R / 'public/sw.js').read_text()
if "startsWith(new URL('whistle/', self.registration.scope).pathname)" not in sw: bad.append("public/sw.js does not leave its own whistle/ folder (the scope's) alone")
if "includes('/whistle/')" in sw: bad.append('public/sw.js matches any path containing /whistle/')
if "'sg-v1'" in (src / 'model.js').read_text(): bad.append('model.js names sg-v1')

flag = (src / 'flag.js').read_text()
if "db.setting(SETTING)" not in flag or "return !!" not in flag: bad.append('flag.js: the listening model switch no longer defaults to off')
if "db.setting(TURN_SETTING)" not in flag or "return true;" not in flag: bad.append('flag.js: My turn no longer defaults to on')
for f in ('index.js', 'turn.js', 'rec.js', 'toggle.js'):
    if re.search(r"^import .* from '\./(model|listen|match)\.js'", (src / f).read_text(), re.M): bad.append(f'myturn/{f} imports the model code statically; only hear.js may')
idx = (src / 'index.js').read_text()
if re.search(r"import\('\./hear\.js'\)", idx) and "listen ? await import('./hear.js')" not in idx: bad.append("myturn/index.js loads hear.js when the listening model is off")
for rel in ('engine/app/src/screens/meetsound.js', 'engine/app/src/screens/blend.js'):
    t = (R / rel).read_text()
    for m in re.finditer(r"import\('\.\./myturn/index\.js'\)", t):
        before = t[max(0, m.start() - 160):m.start()]
        if 'turnOn()' not in before: bad.append(f'{rel}: myturn/index.js is loaded without asking turnOn() first')
    if re.search(r"^import .* from '\.\./myturn/(?!flag)", t, re.M): bad.append(f'{rel}: a static import of myturn/ other than flag.js')

# ---- 7. the round-2 sound checker
scf = json.loads((src / 'sc-files.json').read_text()); SC = R / 'public/soundcheck'
for f in scf['files']:
    p = SC / f['name']
    if not p.exists(): bad.append(f"missing: public/soundcheck/{f['name']}"); continue
    b = p.read_bytes()
    if len(b) != f['size']: bad.append(f"size: soundcheck/{f['name']} is {len(b)}, sc-files.json says {f['size']}")
    if hashlib.sha256(b).hexdigest() != f['sha256']: bad.append(f"sha256: soundcheck/{f['name']} differs from sc-files.json")
for p in SC.iterdir():
    if p.name not in {f['name'] for f in scf['files']} and not p.name.startswith('LICENSE'): bad.append(f'not in sc-files.json: public/soundcheck/{p.name}')
if sum(p.stat().st_size for p in SC.iterdir()) > 2 * 1024 * 1024: bad.append('public/soundcheck is over 2 MB')
if not scf['cache'].startswith('sound-garden-') or scf['cache'] in ('sg-v1', files['cache']) or scf['cache'].startswith('sound-garden-code-'): bad.append(f"sound checker cache name {scf['cache']!r} breaks the naming rules")
if "startsWith(new URL('soundcheck/', self.registration.scope).pathname)" not in sw: bad.append("public/sw.js does not leave its own soundcheck/ folder alone")
if "includes('/soundcheck/')" in sw: bad.append('public/sw.js matches any path containing /soundcheck/')
if not re.search(r"export async function soundCheckOn\(\) \{\s*if \(!\(await listenOn\(\)\)\) return false;", flag) or "return !!(await db.setting(SOUND_CHECK))" not in flag: bad.append('flag.js: the sound check is not off by default, or no longer needs listening on')
for f in sorted(src.glob('*.js')):
    if f.name.endswith('.test.js') or f.name == 'soundcheck.js': continue
    for n, line in enumerate(f.read_text().split('\n'), 1):
        if re.search(r"from '\./(soundcheck|sc-core|sc-worker)\.js'", line) and f.name != 'sc-worker.js': bad.append(f'myturn/{f.name}:{n} imports the sound checker statically')
        if re.search(r"import\('\./soundcheck\.js'\)", line) and f.name not in ('index.js', 'toggle.js'): bad.append(f'myturn/{f.name}:{n} loads the sound checker')
if not re.search(r"canCheck\(pid\) && \(await soundCheckOn\(\)\) \? \(await import\('\./soundcheck\.js'\)\)", idx): bad.append('myturn/index.js loads soundcheck.js without canCheck(pid) and soundCheckOn() first')
if re.findall(r"CHECKABLE = Object\.freeze\(\[([^\]]*)\]\)", (src / 'sc-sounds.js').read_text()) != ["'ey', 'ay', 'aw', 'sh', 'v', 'h', 'b', 'p', 'w', 'y'"]: bad.append('sc-sounds.js: the checkable list is not the ten ROUND-2 sounds')
for rel in ('engine/app/src/screens/meetsound.js', 'engine/app/src/screens/blend.js'):
    if re.search(r"soundcheck|sc-core|sc-worker", (R / rel).read_text()): bad.append(f'{rel} reaches the sound checker directly; only myturn/index.js may')

for b in bad: print('HIT', b)
print('WHISTLE GATE', 'RED' if bad else 'GREEN', len(bad)); sys.exit(1 if bad else 0)
