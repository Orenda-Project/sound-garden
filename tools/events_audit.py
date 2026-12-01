"""Audit of the weakness record against what the screens did: every graded answer mark in the engine's trace must be one event, 1:1.

A mark is the app's own record of a tap (engine/app/src `mark(...)`). The events are what the learner module keeps (evidence.js). Pairs:

  gate-answer + gate-timeout   <->  events of a read-and-pick word item   (item has no ':', ev 'tap')
  spell-word                   <->  events of a tile build                  (item 'spell:<word>')
  spell-letter + warm-pick     <->  events of a letter pick                 (item 'letter:<g>')
  l1-pick                      <->  events of a picture/sound/letter card   (oral: namesound: bdpq: mletter: heart: context:)
  selfcheck-answer             <->  events with ev 'self'
  helper-judged                <->  events of a person-heard judgement      (item 'say:<word>')

Used by tests/test_weakness_events.py and by tools/engine-compat/tools/drive.py (the full walks). Returns a list of problem strings (empty = good).
"""
import collections, json

CARD_HEADS = ('oral:', 'namesound:', 'bdpq:', 'mletter:', 'heart:', 'context:')


def classify_event(e):
    it = e['it']
    if it.startswith('spell:'): return 'spell-word'
    if it.startswith('letter:'): return 'letter'
    if it.startswith(CARD_HEADS): return 'l1-pick'
    if it.startswith('say:'): return 'helper-judged'
    if e['ev'] == 'self': return 'selfcheck-answer'
    return 'gate'


def audit(trace, events, tag=''):
    marks = collections.Counter()
    for m in trace:
        t = m['type']
        if t in ('gate-answer', 'gate-timeout'): marks['gate'] += 1
        elif t in ('spell-letter', 'warm-pick'): marks['letter'] += 1
        elif t in ('spell-word', 'l1-pick', 'selfcheck-answer', 'helper-judged'): marks[t] += 1
    got = collections.Counter(classify_event(e) for e in events)
    out = []
    for k in sorted(set(marks) | set(got)):
        if marks[k] != got[k]: out.append(f'{tag} weakness record: {marks[k]} {k} marks but {got[k]} events')
    for e in events:
        if not e.get('sk') and e['it'].split(':')[0] in ('letter', 'spell') and not e.get('np'): out.append(f"{tag} event with no skills: {e['it']}")
        if (e.get('n') or 1) > 1 and e['ev'] == 'tap' and e.get('pk') is None and not e.get('to') and not e.get('np'): out.append(f"{tag} retry without a pick: {e['it']}")
        if e.get('np'): out.append(f"{tag} event without pick details (np): {e['it']} kind {e['kd']}")
    return out


def page_problems(page, tag=''):
    """Read the trace and this learner's events from a live page and audit them."""
    trace = page.evaluate('window.__engine.trace')
    events = page.evaluate("""async () => { const d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); });
      const pid = await new Promise(r => { const q = d.transaction('settings').objectStore('settings').get('active'); q.onsuccess = () => r(q.result.value); });
      return await window.__engine.weakness.events(pid); }""")
    by = collections.Counter(classify_event(e) for e in events)
    print(f"{tag} weakness record: {len(events)} events ({sum(1 for e in events if (e.get('n') or 1) > 1)} retries, {sum(1 for e in events if e.get('to'))} timeouts) " + ', '.join(f'{k} {v}' for k, v in sorted(by.items())) + f"; avg {sum(len(json.dumps(e, separators=(',', ':'))) for e in events) // max(1, len(events))} bytes")
    return audit(trace, events, tag)
