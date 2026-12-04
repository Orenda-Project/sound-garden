#!/usr/bin/env python3
"""Make the sound-checker test fixtures in tests/fixtures/sc/ and the golden scores next to them.

  python3 tools/make_sc_fixtures.py [path/to/onnxruntime-python-env-python]

Inputs: the app's own teacher clips for the sounds the checker may confirm (public/audio, via engine/content/audio_index.json) plus tests/fixtures/mic/sat.wav.
They are recordings made by the course, NOT children. They are used only to compare the in-browser path with the scored path on real audio.
Outputs (committed, small): tests/fixtures/sc/<name>.wav (16 kHz mono, 16-bit), tests/fixtures/sc/fixtures.json:
  tight   [start, end) sample range of the sounding part, found here by a different rule from the browser's trim (5 ms smoothed |x| over 2% of the peak),
          standing in for the forced-aligner cuts the scorer was measured on
  golden  onnxruntime (python) probabilities for that tight clip, fed through the JS front end exactly as plan/falou-gauntlet/spike-checker/gauntlet/repro_200.py does
Needs ffmpeg, numpy, onnxruntime, node. Re-run after any change to the model or front end.
"""
import json, pathlib, subprocess, sys, tempfile
import numpy as np
import onnxruntime as ort

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / 'tests/fixtures/sc'; OUT.mkdir(parents=True, exist_ok=True)
SOUNDS = ['sh', 'h', 'b', 'ay', 'w', 'v', 'p', 'y', 'aw', 'ey']
cfg = json.load(open(R / 'public/soundcheck/mel_config.json')); KEYS = cfg['keys']
idx = json.load(open(R / 'engine/content/audio_index.json'))['clips']


def wav16k(src, dst):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-ac', '1', '-ar', '16000', '-map_metadata', '-1', '-c:a', 'pcm_s16le', str(dst)], check=True)


def read(p):
    import wave
    with wave.open(str(p)) as w:
        assert w.getframerate() == 16000 and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(np.float32) / 32768


files = {}
for s in SOUNDS:
    wav16k(R / 'public/audio' / (idx[f'ph:{s}:pure']['id'] + '.ogg'), OUT / f'{s}.wav'); files[s] = s
(OUT / 'sat.wav').write_bytes((R / 'tests/fixtures/mic/sat.wav').read_bytes()); files['sat'] = None
for name in list(files):
    if name == 'sat':
        wav16k(R / 'tests/fixtures/mic/sat.wav', OUT / 'sat.wav')

meta = {}; clips = []
for name in files:
    x = read(OUT / f'{name}.wav'); a = np.abs(x)
    sm = np.convolve(a, np.ones(80) / 80, mode='same')   # 5 ms
    on = np.nonzero(sm >= 0.02 * sm.max())[0]
    tight = [int(on[0]), int(on[-1]) + 1]
    meta[name] = {'sound': files[name], 'samples': int(len(x)), 'tight': tight}
    clips.append([float(v) for v in x[tight[0]:tight[1]]])

with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d); json.dump(clips, open(d / 'c.json', 'w'))
    exp = R / 'tests/js/sc-ref'
    subprocess.run(['node', str(exp / 'featurize_dump.cjs'), str(d / 'c.json'), str(R / 'public/soundcheck/mel_config.json'), str(d / 'm.json')], check=True)
    mm = json.load(open(d / 'm.json'))
so = ort.SessionOptions(); so.intra_op_num_threads = 1
sess = ort.InferenceSession(str(R / 'public/soundcheck/sound_checker.onnx'), so, providers=['CPUExecutionProvider'])
for (name, m) in zip(files, mm):
    p = sess.run(None, {'logmel': np.array(m['mel'], np.float32).reshape(1, 40, 101), 'valid': np.array(m['valid'], np.float32)[None]})[0][0]
    meta[name]['golden'] = [round(float(v), 7) for v in p]
    meta[name]['mel_sum'] = round(float(np.sum(m['mel'])), 3)
json.dump({'keys': KEYS, 'clips': meta}, open(OUT / 'fixtures.json', 'w'), indent=1)
print('fixtures:', ', '.join(f"{n} {m['samples']/16000:.2f}s tight {m['tight'][0]}-{m['tight'][1]}" for n, m in meta.items()))
