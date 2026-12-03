// The "Practice my sounds" tile on Home. Loaded after Home has drawn (home.js), so Home is exactly what it was until this finds a sound that is still growing.
// With no still-growing sound, nothing is added and nothing on any learner screen changes.
import './helper.css';
import { h, ICON } from '../ui.js';
import { loadLearner } from './data.js';
import { planSession } from './plan.js';
import { localDay } from '../localday.js';

export async function addHelperTile(app, profile, home) {
  if (!profile?.id || home.querySelector('[data-helper-tile]')) return;
  const L = await loadLearner(profile.id);
  if (!home.isConnected || !L.profile.sounds.some(s => s.state === 'growing')) return;
  if (!planSession(L.profile, L.helper, localDay(), L.env).steps.length) return;   // no clip or material for any step: do not offer an empty round
  const b = h('button', { class: 'hp-tile', type: 'button', 'data-helper-tile': '' },
    h('span', { class: 'hp-tile-art', 'aria-hidden': 'true', html: ICON.flower }),
    h('span', { class: 'hp-tile-txt' }, h('b', {}, 'Practice my sounds'), h('small', {}, 'A short round, about 2 minutes.')),
    h('span', { class: 'hp-tile-go', 'aria-hidden': 'true', html: ICON.arrow }));
  b.addEventListener('click', () => app.helper());
  const anchor = home.querySelector('[data-practice-tile]');
  if (anchor) anchor.after(b); else home.append(b);
}
