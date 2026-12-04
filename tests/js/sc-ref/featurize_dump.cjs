// node featurize_dump.cjs clips.json mel_config.json out.json   (clips.json = [[float...], ...]) -> out.json = [{mel:[...], valid:[...]}]
const fs = require('fs'); const { makeFeaturizer } = require('./featurize.cjs');
const clips = JSON.parse(fs.readFileSync(process.argv[2])), cfg = JSON.parse(fs.readFileSync(process.argv[3])), f = makeFeaturizer(cfg);
const t0 = Date.now(); const out = clips.map(c => { const r = f(Float32Array.from(c)); return { mel: Array.from(r.mel), valid: Array.from(r.valid) }; });
fs.writeFileSync(process.argv[4], JSON.stringify(out)); console.error('JS front end: ' + ((Date.now() - t0) / clips.length).toFixed(2) + ' ms per clip');
