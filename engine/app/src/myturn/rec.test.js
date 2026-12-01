import { describe, it, expect } from 'vitest';
import { micSupport, reasonOf, IN_APP, downsample, wavBlob } from './rec.js';

const CHROME = 'Mozilla/5.0 (Linux; Android 11; SM-A105F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36';
const good = over => ({ navigator: { userAgent: CHROME, mediaDevices: { getUserMedia() {} } }, isSecureContext: true, AudioContext: function () {}, MediaRecorder: function () {}, ...over });

describe('micSupport', () => {
  it('a normal phone browser is fine', () => { expect(micSupport(good())).toEqual({ ok: true }); });
  it('no microphone API', () => {
    expect(micSupport(good({ navigator: { userAgent: CHROME } }))).toEqual({ ok: false, reason: 'nomic' });
    expect(micSupport(good({ navigator: { userAgent: CHROME, mediaDevices: {} } }))).toEqual({ ok: false, reason: 'nomic' });
  });
  it('no MediaRecorder is fine while samples can be captured; with neither, there is no way to record', () => {
    expect(micSupport(good({ MediaRecorder: undefined }))).toEqual({ ok: true });
    expect(micSupport(good({ AudioContext: undefined }))).toEqual({ ok: true });
    expect(micSupport(good({ MediaRecorder: undefined, AudioContext: undefined }))).toEqual({ ok: false, reason: 'norecorder' });
  });
  it('an insecure page', () => { expect(micSupport(good({ isSecureContext: false }))).toEqual({ ok: false, reason: 'insecure' }); });
  it('the WhatsApp and other in-app browsers', () => {
    for (const ua of [CHROME + ' WA4A/2.24.9.1', 'Mozilla/5.0 (iPhone) WhatsApp/2.24.9 I', CHROME + ' [FBAN/FB4A;FBAV/400]', 'Mozilla/5.0 (Linux; Android 11; SM-A105F Build/RP1A; wv) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36']) {
      expect(micSupport(good({ navigator: { userAgent: ua, mediaDevices: { getUserMedia() {} } } }))).toEqual({ ok: false, reason: 'inapp' });
    }
    expect(IN_APP.test(CHROME)).toBe(false);
  });
});

describe('reasonOf', () => {
  it('names what went wrong', () => {
    expect(reasonOf({ name: 'NotAllowedError' })).toBe('denied');
    expect(reasonOf({ name: 'NotFoundError' })).toBe('nomic');
    expect(reasonOf({ name: 'NotReadableError' })).toBe('nomic');
    expect(reasonOf(new Error('x'))).toBe('error');
    expect(reasonOf(null)).toBe('error');
  });
});

describe('samples', () => {
  it('downsample keeps the length ratio and the level', () => {
    const raw = new Float32Array(48000).fill(0.25), out = downsample(raw, 48000);
    expect(out.length).toBe(16000);
    expect(out[100]).toBeCloseTo(0.25, 5);
    expect(downsample(new Float32Array(44100).fill(0.5), 44100).length).toBe(16000);
    expect(downsample(raw, 16000)).toBe(raw);
  });
  it('wavBlob is a mono 16-bit WAV of the right size', async () => {
    const b = wavBlob(new Float32Array([0, 1, -1, 0.5]), 48000), v = new DataView(await b.arrayBuffer());
    expect(b.type).toBe('audio/wav');
    expect(b.size).toBe(44 + 8);
    expect(String.fromCharCode(v.getUint8(0), v.getUint8(1), v.getUint8(2), v.getUint8(3))).toBe('RIFF');
    expect(v.getUint32(24, true)).toBe(48000);
    expect(v.getInt16(46, true)).toBe(32767);
    expect(v.getInt16(48, true)).toBe(-32767);
  });
});
