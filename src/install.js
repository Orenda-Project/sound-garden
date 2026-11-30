// "Install as an app": Chrome on Android, Chromebook and desktop offers install through the `beforeinstallprompt` event. We keep that event, show an Install button
// only while the browser really offers it, and give a plain line for every browser that does not. Nothing here touches the service worker.
// createInstall(target) is the logic (testable with any EventTarget); the page uses one shared instance made in main.js before the first route.
export function createInstall(target, standalone = () => false) {
  let ev = null, done = false; const subs = new Set();
  const tell = () => subs.forEach((f) => { try { f(state()); } catch { /* a listener threw: the rest still hear */ } });
  const state = () => (done || standalone() ? 'installed' : ev ? 'ready' : 'manual');
  target.addEventListener('beforeinstallprompt', (e) => { e.preventDefault?.(); ev = e; tell(); });
  target.addEventListener('appinstalled', () => { done = true; ev = null; tell(); });
  return {
    state,                                   // 'ready' (the browser offers install), 'installed', or 'manual' (use the browser menu)
    onChange(f) { subs.add(f); return () => subs.delete(f); },
    async prompt() {
      if (!ev) return 'unavailable';
      const e = ev; ev = null; tell();       // a prompt event can be used once
      try { await e.prompt(); const r = await e.userChoice; return r?.outcome || 'dismissed'; } catch { return 'dismissed'; }
    },
  };
}

export const FALLBACK = 'To keep Sound Garden on this device, open the browser menu and choose Install app or Add to Home screen.';
const isStandalone = () => { try { return matchMedia('(display-mode: standalone)').matches || navigator.standalone === true; } catch { return false; } };
let shared = null;
export const install = () => shared || (shared = createInstall(window, isStandalone));

// Markup for a slot, and the wiring that keeps it right. `withFallback`: the grown-ups page always says how; the landing hero says nothing when the button is not offered.
export const installHtml = (withFallback) => `<div class="sg-install" data-install>
  <button class="sg-install-btn" type="button" hidden><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 5v15M9 14l7 7 7-7M6 26h20" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Install</span></button>
  ${withFallback ? `<p class="sg-install-note" hidden>${FALLBACK}</p>` : ''}</div>`;

export function wireInstall(root, ctl = install()) {
  const box = root.querySelector('[data-install]'); if (!box) return () => {};
  const btn = box.querySelector('.sg-install-btn'), note = box.querySelector('.sg-install-note');
  const paint = (s) => { btn.hidden = s !== 'ready'; if (note) note.hidden = s !== 'manual'; box.hidden = s === 'installed' || (s === 'manual' && !note); };
  btn.addEventListener('click', () => ctl.prompt());
  paint(ctl.state());
  return ctl.onChange(paint);
}
