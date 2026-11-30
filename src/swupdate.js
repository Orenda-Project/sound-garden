// Takes a new service worker live at a safe moment. The worker never swaps code under an open lesson (public/sw.js has no skipWaiting on install).
// When the child is at Home with no lesson open, and a new worker is waiting, ask it to take over; when it has, show Home again with the new code.
// A device that never reaches Home keeps working on the old code until every window is closed, then the new worker takes over by itself.
let atHome = false, sawController = false, reloaded = false, lastCheck = 0, wired = false;

async function offer() {
  if (!atHome) return;
  const reg = await navigator.serviceWorker.getRegistration();
  if (reg?.waiting) reg.waiting.postMessage({ type: 'activate' });
}

async function wire() {
  if (wired) return;
  wired = true;
  sawController = !!navigator.serviceWorker.controller;
  // only reload for a handover that happens to a page that was already controlled (a first visit has nothing to replace)
  navigator.serviceWorker.addEventListener('controllerchange', () => {
    if (!sawController || reloaded || !atHome) return;
    reloaded = true; location.reload();
  });
  const reg = await navigator.serviceWorker.getRegistration();
  reg?.addEventListener('updatefound', () => {
    const n = reg.installing;
    n?.addEventListener('statechange', () => { if (n.state === 'installed') offer(); });
  });
}

// the app calls this each time a screen mounts; home is true for the Home screen only
export function screen(home) {
  atHome = !!home;
  if (!atHome || !('serviceWorker' in navigator) || !import.meta.env.PROD) return;
  wire().then(async () => {
    await offer();
    if (Date.now() - lastCheck > 10 * 60 * 1000) { lastCheck = Date.now(); (await navigator.serviceWorker.getRegistration())?.update().catch(() => {}); }
  }).catch(() => {});
}
