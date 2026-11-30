import { describe, it, expect } from 'vitest';
import { createInstall } from './install.js';

const fakeEvent = (outcome = 'accepted') => { const e = new Event('beforeinstallprompt', { cancelable: true }); e.prompt = async () => {}; e.userChoice = Promise.resolve({ outcome }); return e; };

describe('install', () => {
  it('starts manual: no button until the browser offers install', () => {
    expect(createInstall(new EventTarget()).state()).toBe('manual');
  });
  it('becomes ready on beforeinstallprompt and keeps the browser from showing its own bar', () => {
    const t = new EventTarget(), c = createInstall(t), seen = []; c.onChange((s) => seen.push(s));
    const e = fakeEvent(); t.dispatchEvent(e);
    expect(c.state()).toBe('ready'); expect(e.defaultPrevented).toBe(true); expect(seen).toEqual(['ready']);
  });
  it('prompt() uses the event once and returns the choice', async () => {
    const t = new EventTarget(), c = createInstall(t); t.dispatchEvent(fakeEvent('accepted'));
    expect(await c.prompt()).toBe('accepted'); expect(c.state()).toBe('manual'); expect(await c.prompt()).toBe('unavailable');
  });
  it('appinstalled and standalone mode hide everything', () => {
    const t = new EventTarget(), c = createInstall(t); t.dispatchEvent(fakeEvent()); t.dispatchEvent(new Event('appinstalled'));
    expect(c.state()).toBe('installed');
    expect(createInstall(new EventTarget(), () => true).state()).toBe('installed');
  });
});
