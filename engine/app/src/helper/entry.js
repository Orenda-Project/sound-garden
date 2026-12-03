// The "Practice my sounds" tile on Home. Loaded after Home has drawn (home.js), so Home is exactly what it was until this finds a sound that is still growing.
// With no still-growing sound, nothing is added and nothing on any learner screen changes.
import './helper.css';
import { h, ICON } from '../ui.js';
import { helperWanted } from './data.js';

export async function addHelperTile(app, profile, home) {
  if (!profile?.id || home.querySelector('[data-helper-tile]')) return;
  if (!(await helperWanted(profile.id)) || !home.isConnected) return;   // none still growing, or no clip or material for any step: nothing is added
  const b = h('button', { class: 'hp-tile', type: 'button', 'data-helper-tile': '' },
    h('span', { class: 'hp-tile-art', 'aria-hidden': 'true', html: ICON.flower }),
    h('span', { class: 'hp-tile-txt' }, h('b', {}, 'Practice my sounds'), h('small', {}, 'A short round, about 2 minutes.')),
    h('span', { class: 'hp-tile-go', 'aria-hidden': 'true', html: ICON.arrow }));
  b.addEventListener('click', () => app.helper());
  const anchor = home.querySelector('[data-practice-tile]');
  if (anchor) anchor.after(b); else home.append(b);
}
