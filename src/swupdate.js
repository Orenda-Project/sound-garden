// Takes a new service worker live at a safe moment, and is the way a broken build gets replaced. Started by src/main.js on every page.
// Safe moment = Home, or any page that is not the lesson app (the landing page, the teacher page): the page reloads straight after the takeover.
// If the child leaves Home during a takeover, the page keeps working on old code (the worker still serves old chunks) and reloads at the next Home.
// Boot watchdog: if the lesson app has not shown a single screen 15 s after boot, the build is treated as broken and a waiting worker is offered
// the takeover anyway. A device that never reaches a safe moment keeps its old code until every window is closed, then the new worker takes over by itself.
let safe = false, stale = false, hadController = false, pending = false, reloading = false, lastCheck = 0, wired = false, shown = false;
const sw = () => ('serviceWorker' in navigator && import.meta.env.PROD ? navigator.serviceWorker : null);

async function offer() {
  const reg = await sw()?.getRegistration();
  if (safe && reg?.waiting) reg.waiting.postMessage({ type: 'activate' });
}

function reload() { if (!reloading) { reloading = true; location.reload(); } }

function wire() {
  if (wired || !sw()) return;
  wired = true;
  hadController = !!sw().controller;
  sw().addEventListener('controllerchange', () => {
    if (!hadController) return;                  // a first visit has nothing to replace
    stale = true;                                // this page now holds old code under the new worker
    if (safe) reload(); else pending = true;     // not at a safe moment: stay on old code, reload at the next one
  });
}

// a page that runs the new code lets the worker clear the old code out; a page that lived through a takeover is still on old code and must not
function tidy() { if (sw()?.controller && !stale) sw().controller.postMessage({ type: 'cleanup' }); }

function atSafeMoment() {
  safe = true; shown = true;
  if (pending) return reload();
  offer();
  if (Date.now() - lastCheck > 10 * 60 * 1000) { lastCheck = Date.now(); sw()?.getRegistration().then((r) => r?.update()).catch(() => {}); }
}

// the lesson app calls this each time a screen mounts; home is true for the Home screen only
export function screen(home) {
  if (!sw()) return;
  shown = true; safe = !!home;
  wire(); if (home) atSafeMoment();
}

// every page, from src/main.js, with the registration
export function boot(reg) {
  if (!sw()) return;
  wire();
  reg?.addEventListener('updatefound', () => {
    const n = reg.installing;
    n?.addEventListener('statechange', () => { if (n.state === 'installed') offer(); });
  });
  const inApp = () => location.hash.startsWith('#/play');
  const sync = () => { if (!inApp()) atSafeMoment(); else safe = false; };
  window.addEventListener('hashchange', sync);
  sync();
  setTimeout(tidy, 3000);
  setTimeout(() => {                             // watchdog: the lesson app never showed a screen
    if (shown) return;
    safe = true; reg?.update().catch(() => {}); offer();
  }, window.__sgWatchdogMs || 15000);
}
