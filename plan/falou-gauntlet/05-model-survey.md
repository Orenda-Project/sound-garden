# 05. Model survey for Sound Garden (checked 2026-11-30)

Plain-English survey of every model class we could use to (1) find where each child is weak, (2) build a helper for that child, and (3) give read-aloud feedback like Falou.

How to read the trust tags:
- **[checked]** = I opened the model card or paper and saw it.
- **[search]** = seen in search results or a blog, not confirmed on the primary page. Verify before you commit.
- **[memory]** = I know it from before 2026 and did not re-check. Verify.

Short truth first: **no open model can reliably tell a young Urdu/Balochi/Pashto-speaking child which single phoneme was wrong.** A 2026 benchmark says so directly (PEDBench, below). Every working design therefore checks "is this the word we expected, or one of its likely wrong readings?" and does NOT try to transcribe freely. The learner model and the helper content are much easier and are where most of the value is.

---

## A. Read-aloud checking in the browser

### What the evidence says (honest part)

- **Models fail at phonetic errors, even on easy data.** PEDBench (Oct 2026) tested 13 speech models on real child errors (334 clips), actor-made errors (1,188) and synthetic errors (1,083). Finding: models "do not reliably detect phonetic errors", have low precision, and often flag correctly said phonemes as wrong. Models fine-tuned on synthetic data did better at word level, but a "sim-to-real gap remains". [checked abstract] https://arxiv.org/abs/2610.20830
- **Automatic phoneme-error detection for children disagrees with humans.** An earlier children's study found the machine agreed with human raters on fewer than half of phonemes, while humans agreed with each other closely. [search] (see the search result list in https://arxiv.org/pdf/2507.16838v3 and related)
- **Whisper is weak on short child audio.** Kid-Whisper dropped 1-2 word clips from training because they have no context; the few short files added over 7% WER. No published isolated-word accuracy for young children on Whisper exists that I could find. Whisper also invents text on silence or short noise. [search] https://arxiv.org/pdf/2409.16135v2 and https://arxiv.org/html/2501.11378v1
- **Child WER is high even after fine-tuning.** On MyST (US classroom speech, ages ~8-13): fine-tuned wav2vec2 about 7.4-7.9% WER, fine-tuned Whisper medium/large about 12-13%, Kid-Whisper small 9.1% and medium 8.6% (from 13.9% and 13.2% zero-shot). Whisper tiny.en on-device fine-tune: 15.9% WER. Zero-shot open models around 25% on one 2025 study. [search] https://arxiv.org/pdf/2311.04936, https://arxiv.org/pdf/2309.07927, https://arxiv.org/html/2507.14451v1, https://arxiv.org/pdf/2502.08587
- **MyST is not our population.** It is American English, older kids, full sentences. Our learners are 5-12, South Asian accents, single words and sounds. Expect worse. There is no public Urdu/Balochi/Pashto-accented child English set I could find. We will need to record our own (with consent, kept on our server, never from the live site).
- **Dutch child reading-miscue study:** wav2vec2 Large recall 0.83, Whisper best precision, F1 0.52. So even for word-level "did they misread" the F1 is about 0.5. [search] (same list as above)
- **Norwegian child GOP (NOCASA 2025):** CTC-based goodness-of-pronunciation features for ages 5-12, word-level scoring, character-level GOP worked best. This is the closest to our design. [search] https://arxiv.org/pdf/2509.03256v1

### Candidate models

| Model | Size | Licence | Runs where | Latency | Child / accent evidence | Verdict for us |
|---|---|---|---|---|---|---|
| **Cactus Whistle** | 16.9 MB single file, 7 languages | Apache-2.0 [checked] | Cactus CPU runtime; tags say WebAssembly + browser demo [checked tags]. Android browser support not confirmed | company claims fast on M4 Pro; no phone numbers [search] | None published. Benchmarks are company-reported only; no accents, no children [search] | **Spike it first.** Only candidate small enough for our weak-data rule. Keyword biasing is exactly the "constrained to expected word" idea. Page: https://huggingface.co/Cactus-Compute/whistle . Article: https://runtimewire.com/article/cactus-whistle-16-9mb-local-speech-model |
| **Moonshine v1 tiny / base** | 27M / 61M params; ONNX q8 roughly 30-60 MB [memory] | MIT [search] | Browser via transformers.js ONNX (onnx-community/moonshine-tiny-ONNX) | Fast; built for short clips | Adult English only. No child data | Good fallback ASR. English-only is fine for us. https://huggingface.co/onnx-community/moonshine-tiny-ONNX |
| **Moonshine v2 streaming tiny / small / medium** (Feb 2026) | 34M / 123M / 245M | Not confirmed [search]. Read the LICENSE file first | Native / ONNX; browser use not confirmed | Streaming, low latency; community WER 12.0 / 7.8 / 6.7% on open ASR benchmark | No child data | Watch. Tiny is the only size that fits. https://arxiv.org/abs/2602.12241 , https://huggingface.co/moonshine-ai/moonshine-streaming-tiny |
| **Whisper tiny / base** (transformers.js, whisper.cpp WASM) | tiny 39M (~40 MB q8), base 74M (~80 MB q8) [memory] | MIT [memory] | Browser WASM; base is heavy on 2-3 GB phones | Several seconds per clip on a low-end phone; WebGPU often missing on cheap Android | Weak on children and on short clips; hallucinates. Fine-tunes exist but tiny.en child fine-tune still 15.9% WER | Use only as a last-resort fallback and only with constrained scoring, never open transcription. |
| **wav2vec2 / XLSR phoneme-CTC** (facebook/wav2vec2-xlsr-53-espeak-cv-ft) | ~1.2 GB fp32 (300M params) [memory]; q8 ~300 MB | Apache-2.0 [checked] | Build-time or our server. Too big for the phone | Seconds on server | Trained on adult Common Voice. No child data found [checked] | Use at build time for forced alignment and to make test data. Not for the learner's phone. https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft |
| **HuBERT / WavLM** | base ~95M | MIT / Apache [memory] | Server | | Best child-tuned results come from this family (Fan et al., Interspeech 2024) [search] | Only if we fine-tune on child data. Not in browser. |
| **Vosk small English** | ~40-50 MB | Apache-2.0 [memory] | WASM (vosk-browser), Android native | Real-time | Adult; old Kaldi tech; grammar-constrained mode works well for a closed word list | Real fallback for "closed-list" checking: you can give Vosk a list of 5-10 allowed words. Use if Whistle fails. |
| **sherpa-onnx** (zipformer streaming ~20M, keyword spotting, WASM) | ~20-70 MB depending on model | Apache-2.0 [memory] | WASM, Android; browser demos exist [search] | Streaming | Adult | Best runtime wrapper if we need keyword spotting or custom ASR in the browser. https://k2-fsa.github.io/sherpa/onnx/ |
| **Web Speech API** | 0 MB | n/a (browser feature) | Chrome sends audio to Google by default. `processLocally` on-device mode is opt-in; a Chromium developer said in May 2026 that Android and ChromeOS do not support it yet [search] | Fast | Unknown | **Do not use.** It breaks the rule "child audio must not leave the device", needs the network, and is unreliable across Android browsers. https://developer.mozilla.org/docs/Web/API/SpeechRecognition/processLocally |
| **Kyutai STT, other 2026 streaming ASR** | 1B+ params | CC-BY-4.0 [search] | Server GPU | | | Too big for phones. Ignore for in-browser. |
| **Child-tuned open models** | Kid-Whisper, MyST fine-tunes | mixed; MyST data licence is research-restricted [memory] | Server | | MyST WER 8.6-9.1% | Good for build-time labelling only. |

### Designs that work (use these, not free transcription)

1. **Constrained decoding.** Score the audio against a small closed list: the target word plus likely wrong readings made by rules (for example "cat" -> "cut", "kit", "cap"; /v/ and /w/ swaps and /th/ -> /t/ or /d/ for Urdu/Pashto speakers; short-vowel swaps; dropped final consonant). Ask: which of these 5-8 fits best? This turns an unsolved problem (free phoneme recognition) into a solved one (pick among a few). Vosk grammar mode or Whistle keyword biasing do this natively.
2. **Keyword spotting plus a confidence margin.** Say "right" only when the target beats all wrong readings by a margin. Otherwise say "let's try again", never "wrong". For a child, a false "wrong" is worse than a false "right".
3. **Forced alignment + GOP at build time.** Use wav2vec2-phoneme at build time to cut and check recorded clips, and to work out which confusions are acoustically distinct before shipping the confusion list.
4. **Two-stage feedback.** Stage 1: is it the target word or not (cheap, robust). Stage 2: only when the wrong reading is a known confusion, say a hint tied to that confusion. Never claim a precise phoneme diagnosis from audio.
5. **Make audio a weak signal.** In the learner model, treat a read-aloud result as a small, noisy update and treat tap-the-answer as a strong update. This is what the BKT guess/slip parameters are for.
6. **Do not judge isolated phonemes by ASR.** Single sounds are the weakest case for every model. Keep these as tap/listen tasks, with the human-picked clips.

**Recommendation A:** Primary = Cactus Whistle with keyword biasing against the expected word + rule-made misreadings (spike to confirm). Fallback = Vosk small with a closed grammar, or Moonshine tiny through transformers.js with constrained re-scoring. Build-time support = wav2vec2-xlsr phoneme model on our server.

---

## B. Learner model

What we need: per child, per grapheme-phoneme skill (about 40-100 skills), very little data per skill, no login, runs in the browser, stored in localStorage, and must explain itself ("weak on `ee` and `th`").

| Method | Data it needs | Fits? | Notes / evidence |
|---|---|---|---|
| **Bayesian Knowledge Tracing (BKT)** | 4 numbers per skill; works from the first answer | **Best fit for the core estimate** | Interpretable, tiny, handles guess/slip (needed for noisy ASR). Known weakness: degenerate parameters when per-student data is small, which is why we fix priors from pooled data and do not fit per child. [search] https://library.apsce.net/index.php/ICCE/article/download/4122/3997/5085 |
| **PFA (Performance Factors Analysis)** | A logistic regression per skill; uses counts of wins and losses | Good second choice, or a way to set the BKT priors | Competitive with deep models except on very large sets; logistic regression with good features won 4 of 9 datasets in one comparison. [search] https://jedm.educationaldatamining.org/index.php/JEDM/article/download/451/123 |
| **Elo-style rating (item and skill)** | A few numbers; online update | Good for **picking the next item** at the right difficulty | Cheap, no fitting, works on-device. I found no head-to-head Elo evidence on phonics; treat as an engineering choice, not a proven one. |
| **DKT / deep models** | Large datasets | **No** | Need much data and many parameters; no explicit ability estimates. [search] https://arxiv.org/pdf/2112.15072 |
| **FSRS / half-life regression (spacing)** | FSRS default weights work with no personal data | Use for **when to revisit** a weak skill | HLR (Duolingo): small weight vector, lowest error in their tests. [search] https://aclanthology.org/P16-1174.pdf and https://proceedings.mlr.press/v339/ilidio26a.html . I could not verify FSRS-vs-HLR evidence; FSRS ships open default weights and is a small JS function. [memory] |

Also: a 2025 study found interpretable KT models lead to faster mastery decisions in simulation, but with human teachers the difference was small. So simple and explainable wins. [search] https://arxiv.org/html/2511.02718

**Recommendation B:** Primary = BKT per skill (priors set from pooled data, guess/slip higher for read-aloud than for tap answers) + Elo-style difficulty for choosing the next item + a simple FSRS-like review gap. Fallback = PFA-style win/loss counters per skill (simplest possible). All local, under 5 KB of code, state in localStorage. Weakness report = skills with low mastery and enough attempts (say 5+). Do not claim a weakness from fewer than 3 attempts.

---

## C. Build-time content generation

### The facts
- **LLMs break hard spelling/lexical rules.** A 2026 study of 39 configs (Qwen3, Claude Haiku 4.5, GPT-5-mini) on letter-level constraints found big gaps between families (F1 0.761 vs 0.343), bigger than scale gains, and models fail on valid but unusual spellings 94-98% of the time. [checked] https://arxiv.org/abs/2511.21086
- **Phonics story generation is "variable".** BEA 2026 "Zero Shot Phonics": six LLMs, 39,096 stories: text is readable and age-appropriate but phoneme control and coherence vary; prompt and model choice both matter. [checked abstract] https://aclanthology.org/2026.bea-1.61/
- **Kiswahili decodable text benchmark (NeurIPS 2026)** shows the same failure shape for another language. [search] https://neurips.cc/virtual/2026/162754

So: **never trust the LLM to obey the rule. Always generate, then check, then keep only what passes.**

### Method (generate, check, filter)
1. Give the model the allowed word list (taught patterns + sight words + a fixed name list), not a description of the patterns.
2. Ask for many short candidates (20-50 per set).
3. **Checker in code:** tokenise, look each word up in CMUdict (and our own pattern table for words CMUdict lacks), confirm every word is on the allowed list or maps to taught grapheme-phoneme pairs. Reject anything else. Add a letter-to-sound alignment to confirm the target pattern really is present. CMUdict is American; for words where pronunciations differ in South Asian English, we only need the grapheme pattern, so mark by spelling pattern and not by phoneme only.
4. Loop with the failing words fed back ("replace these words: ...") 2-3 rounds. Keep what passes. A human skims the survivors.
5. Constrained decoding (logit masking to the allowed vocabulary) is the strongest option if we host the model: we block every token that is not allowed, so failure is impossible. Needs a local model with a custom sampler (llama.cpp grammar / vLLM guided decoding / outlines).

### Models
| Model | Where | Licence | Use |
|---|---|---|---|
| **Claude Haiku 4.5 / Sonnet via API** | build time | commercial API | Best instruction-following in the study above; cheap at build scale. **Primary for writing** (then checker). |
| **Qwen3 (and newer Qwen3.5), 14B-32B** | our 121 GB server | Apache-2.0 for most sizes [memory] | **Fallback, and the one to use with logit masking**, free to run unlimited. |
| Gemma 3 / Llama / Mistral families | our server | Gemma terms and Llama community licence have use rules; Mistral small is Apache [memory] | Equal fallbacks; I found no phonics-specific numbers for Gemma 3 or Llama 4. Test on our own checker. |

### On-device LLMs in the browser
- WebLLM needs WebGPU; Qwen3 0.6B is about a 335 MB download and about 1.4 GB VRAM by one blog estimate. [search] https://pinggy.io/blog/run_llm_in_browser_webgpu/
- Gemma 3 270M is about 165 MB (LiteRT-LM build), under 300 MB memory when quantized, but Google recommends 4 GB RAM for even the 1B model. [search] https://developers.google.com/edge/litert-lm/overview and https://developers.googleblog.com/own-your-ai-fine-tune-gemma-3-270m-for-on-device/
- I found no measured results on 2 GB Android phones and no confirmation of WebGPU on cheap Android Chrome.
- A 90 KB site that asks for a 165-335 MB download on weak data breaks the product promise.

**Verdict: not realistic. Assemble the custom helper by rules from pre-built pieces.** For each child, the site picks: extra practice words (from a pre-made bank indexed by pattern), a pre-generated decodable story chosen from a library by the child's weak patterns (we generate hundreds, each tagged with the patterns it uses), and a pre-recorded hint clip per confusion. Ship each as a small lazy-loaded file (a few KB of text, a few tens of KB of audio). The result looks custom and costs nothing at runtime.

**Recommendation C:** Primary = Claude (Haiku, escalate to Sonnet) generate + CMUdict/pattern checker + human skim. Fallback = Qwen3 on our server with logit masking. Runtime = rule-based assembly, no on-device LLM.

---

## D. TTS at build time

| Model | Licence (weights) | Quality / notes | Verdict |
|---|---|---|---|
| **ElevenLabs "River"** | Paid API; commercial use per plan | Already chosen for Level 1. Clear, child-friendly | Keep for Level 1 and anything needing a consistent voice. |
| **Kokoro-82M** | Apache-2.0 [search] | Earlier test: acceptable for words and sentences. 2-3 GB VRAM or CPU | **Primary open model** for words, sentences, stories. https://huggingface.co/hexgrad/Kokoro-82M |
| **Qwen3-TTS (0.6B, 1.7B)** | Apache-2.0 [search] | 10 languages, voice cloning, streaming. Not listened to by us | Candidate if Kokoro disappoints; audition one story. |
| **Chatterbox / Turbo** | MIT | **Resemble AI retired it in Aug 2026**: code stays public, no support or updates [search] | Usable as a frozen tool for build time, but do not depend on it. https://huggingface.co/ResembleAI/chatterbox-turbo |
| **Orpheus 3B** | Apache-2.0 [search] | Expressive; large | Optional for story narration. |
| **Kyutai Pocket TTS (100M)** | code MIT; weights CC-BY-4.0 (check the card) [search] | CPU real-time; community WASM builds ~1x real-time on desktop | Only in-browser candidate worth a test; probably too slow for cheap Android. https://github.com/kyutai-labs/pocket-tts |
| **VibeVoice** | MIT then reported withdrawn [search] | Unclear status | Avoid. |
| **Fish Audio S2** | Research licence, non-commercial [search] | Good | Avoid for commercial use. |
| **XTTS v2** | CPML, non-commercial [search] | | Avoid. |
| **Sesame CSM-1B** | Apache-2.0, gated [search] | Conversational | Not needed. |
| **Piper WASM / Web Speech TTS** | MIT / n/a | Robotic; Web Speech voice varies by phone | Not for teaching sounds. Use pre-built audio files instead. |

Because isolated phonemes must stay human-picked, TTS covers only words, sentences and stories. Pre-render everything at build time as small Opus/MP3 files and lazy-load. Do not do in-browser TTS: cheap phones lack the CPU, and the files are tiny anyway. Child-friendly clarity check: slow the speaking rate, and have a native listener approve each voice on 20 minimal pairs (bit/beat, ship/chip, sheep/cheap) before bulk render.

**Recommendation D:** Primary = ElevenLabs River where already decided; Kokoro-82M for bulk words, sentences and stories. Fallback = Qwen3-TTS (Apache-2.0) on our server. Pre-rendered files, no runtime TTS.

---

## E. Pictures at build time

| Model | Licence | Fits our GPUs | Notes |
|---|---|---|---|
| **FLUX.2 [klein] 4B** | Apache-2.0 [search] | ~13 GB, fits the 121 GB server easily | Fast. Strong local pick. |
| **Z-Image-Turbo** | Apache-2.0 [search] | under 16 GB | Fast; smaller LoRA ecosystem. |
| **Qwen-Image (2025 open release)** | Apache-2.0 [search] | 12-13 GB | Good at text in image; 2026 Qwen versions are API-only [search] |
| **SDXL 1.0 + style LoRA** | OpenRAIL [search] | 6-8 GB; fits the GTX 1070 (8 GB) | Biggest style/LoRA ecosystem; most consistent look with a trained LoRA |
| FLUX.2 [dev] | Non-commercial [search] | 24 GB | Avoid for a commercial product. |

Sources: https://invideo.io/blog/open-source-image-models-licenses/ , https://andrew.ooo/answers/best-open-weight-image-generation-models-2026-ranked/ , https://artificialanalysis.ai/image/leaderboard/text-to-image/open-weights . Check each model's own Hugging Face licence line before use.

Consistent style: train one LoRA on 30-60 approved pictures from a single hand-made style sheet; fix the seed policy; same prompt template per word; flat vector look with a plain background. Generate 4 per word, an automated check removes any with text or extra objects, a human picks one. Export small SVG-ish PNG/WebP (under 15 KB each) and lazy-load. The owner's existing "flat-vector picture assets" idea fits SDXL + LoRA on the 1070.

**Recommendation E:** Primary = FLUX.2 klein 4B + a style LoRA (server). Fallback = SDXL + style LoRA (runs even on the 1070).

---

## F. Urdu / home-language helper audio and text

- **Urdu TTS:** open options are weak and mostly single-speaker research models (Matcha-TTS Urdu, Tacotron Urdu/Punjabi, Meta MMS). A 2025 Interspeech paper from the authors of a Tacotron model says theirs beat MMS on intelligibility; self-reported. [search] https://www.isca-archive.org/interspeech_2025/naseem25_interspeech.html , https://huggingface.co/AhsanTalal/urdu-matcha-tts . Piper has no good Urdu voice (community attempt gave distorted output). [search] I found no checked evidence on Qwen3-TTS or ElevenLabs Urdu quality, so audition them yourselves. I believe ElevenLabs supports Urdu [memory]; confirm in the account.
- **Urdu text/translation:** NLLB-200 is a reasonable open baseline; IndicTrans2 beat it on English-to-Urdu in one 2024 study; frontier LLMs are strong on Urdu in general benchmarks but I found no Urdu-specific numbers for Claude. [search] https://aclanthology.org/2024.loresmt-1.4.pdf . Pashto and Balochi: nothing reliable found; treat support as weak.
- **Practical approach:** the helper only needs maybe 100-200 short fixed phrases ("Good try", "Say it again", "This sound is in the middle of the word"). Write them once, have a native Urdu speaker check every one, record them with a human or ElevenLabs, ship as files. For Balochi and Pashto, start with text-only labels checked by a native speaker, and add recorded audio only if a speaker volunteers. Do not auto-translate into Balochi or Pashto.

**Recommendation F:** Primary = LLM draft (Claude) + native-speaker review + human or ElevenLabs recording. Fallback = NLLB-200 draft for a first pass only, still human-reviewed.

---

## G. Getting more students (model-based, brief)

- **Auto share cards:** a build-time script renders one card per child milestone ("I learned 12 sounds") as a small SVG/PNG using the same image style. No personal data; shareable on WhatsApp, the main channel in Pakistan.
- **SEO pages:** generate one static page per phonics pattern (e.g. "words with ee for kids") with Claude at build time, checked by the same decodability checker, each linking into the app. Keep them genuinely useful, not thin pages.
- **Teacher/parent print packs:** auto-made PDFs of the decodable stories (works offline in schools).
- Low-cost, no runtime inference. Do not auto-post to social media.

---

## One-page recommended stack

| Job | Primary | Fallback | Runs where | Download for the learner | Risk |
|---|---|---|---|---|---|
| A. Read-aloud check | Cactus Whistle + keyword bias to target word and rule-made misreadings | Vosk small closed grammar, or Moonshine tiny (transformers.js) | Browser/WASM | ~17 MB (Whistle) or ~40-60 MB (fallbacks); lazy-load only when child taps "read it" | High: no child/accent data; Android WASM unproven; must show "try again", never "wrong" |
| A2. Phoneme-level diagnosis | Not offered live; use build-time wav2vec2-xlsr for alignment and test data | none | Our server | 0 | Very high if attempted live (PEDBench) |
| B. Learner model | BKT per skill + Elo item pick + FSRS-like gaps | PFA-style win/loss counters | Browser, localStorage | under 5 KB | Low |
| C. Story/sentence writing | Claude Haiku/Sonnet + CMUdict/pattern checker | Qwen3 with logit masking on our server | Build time | 0 (text files, a few KB each) | Medium: checker must be strict; CMUdict is American |
| C2. On-device LLM | None; assemble by rules from pre-built pieces | none | Browser (rules) | few KB per story/hint | Low |
| D. TTS words/sentences/stories | ElevenLabs River (Level 1), Kokoro-82M (bulk) | Qwen3-TTS | Build time | audio files, ~5-15 KB per word | Low-medium: needs the owner's ear on each voice |
| D2. Isolated sounds | Human-picked recorded clips (existing decision) | none | Static files | existing | None |
| E. Pictures | FLUX.2 klein 4B + style LoRA | SDXL + LoRA (fits GTX 1070) | Build time | WebP ~10-15 KB each, lazy | Medium: style drift; needs human pick |
| F. Urdu helper audio/text | Claude draft + native review + human/ElevenLabs recording | NLLB-200 first pass, human reviewed | Build time | small audio files | Medium: Balochi/Pashto unsupported; native reviewer required |
| G. Growth | Build-time share cards, SEO pages, print packs | none | Build time | 0 | Low |

---

## Spikes to run first (with pass/fail numbers)

Record each spike with a small test set: at least 30 children if possible (ages 5-12, Urdu/Balochi/Pashto-L1), 40 target words, 3 likely misreadings each, consent and storage on our server only.

1. **Whistle on a real 2-3 GB Android phone in the browser.** Pass: loads in under 5 s on weak data after first visit; page peak memory under 400 MB; under 1.5 s from end of speech to result; no crash in 20 runs. Fail: any crash or over 3 s.
2. **Constrained word check accuracy (Whistle, then Vosk, then Moonshine tiny).** On 40 words x 30 children, with a human rater as ground truth. Pass: correct reading accepted at least 90%; wrong reading accepted (false "right") at most 10%; and silence/noise never accepted. Fail: below 80% accept or above 20% false accept. Report per accent group.
3. **Silence and hallucination test.** 100 clips of silence, background noise, classroom chatter. Pass: at most 2 returned as "child said the word". Whisper-class models will likely fail this; that is why they are the last fallback.
4. **Misreading confusion list value.** Does adding the rule-made wrong readings raise the right-vs-wrong separation versus target-only? Pass: false accept falls by at least 30% relative.
5. **Phoneme-level truth test (build time).** Run wav2vec2-xlsr phoneme on the same clips against human phoneme labels for 10 confusions. Pass for live use: precision at least 85% on a given confusion. I expect fail, which confirms the "no phoneme diagnosis live" design.
6. **BKT/Elo simulation.** On 200 simulated children (and on real pilot data once we have it): the weak-skill list should match the real weak skills (from a tap-test with 5 items per skill) with at least 80% top-3 agreement after 30 attempts. Priors fixed, not fit per child.
7. **Story checker yield.** Ask Claude Haiku and Qwen3-32B (masked) for 50 stories each over 3 pattern sets. Pass: at least 60% of Claude stories pass the checker within 3 repair rounds; masked Qwen should pass 100% by construction but check it reads well (human rating at least 4/5 on 20 samples).
8. **TTS audition.** 20 minimal-pair words and 5 sentences, Kokoro vs Qwen3-TTS vs River, blind-rated by 3 native-ish listeners and 5 children for clarity. Pass: Kokoro clarity at least 90% of River's on a repeat-after-me task.
9. **Image style LoRA.** 100 words; pass if at least 80% of generations need no retry and 3 reviewers rate style consistency at least 4/5.
10. **Urdu phrase review.** 150 helper phrases: pass if a native reviewer approves at least 95% after one edit round.

## What NOT to use, and why

- **Web Speech API:** sends child audio to Google by default; on-device mode not on Android per a Chromium developer (May 2026); breaks the privacy rule and offline use.
- **Whisper tiny/base for free transcription of a child:** invents words, weak on 1-2 word clips and on child and accented speech, heavy on 2-3 GB phones.
- **Any live "you said /th/ wrong" claim from audio:** PEDBench and the child-MDD results show current models have low precision. Wrongly marking a correct child as wrong damages trust.
- **Synthesized isolated phonemes:** already rejected by the owner by ear. Keep human clips.
- **On-device LLM (WebLLM, Gemma 3, Qwen 0.5-1B):** 165-335+ MB download, WebGPU not reliable on cheap Android, no 2 GB-phone evidence, and the output still would not obey the decodable rule.
- **Deep Knowledge Tracing:** too little data per child and not explainable.
- **Fish Audio S2, XTTS v2:** non-commercial licences. **VibeVoice:** licence status unclear or withdrawn. **FLUX.2 [dev]:** non-commercial.
- **Chatterbox as a long-term dependency:** retired Aug 2026, no support. Usable only as a frozen build-time tool.
- **Auto-translating into Balochi or Pashto:** no reliable evidence of quality; use native speakers.
- **Per-user cloud inference:** no budget, and it would send child audio off the device.

## Gaps in this survey (do not assume answers)

- No published numbers for Whistle on accents or children; no confirmed browser WASM build on Android.
- Moonshine v2 licence not confirmed.
- No isolated-word accuracy numbers for young children for any model.
- No Urdu TTS quality comparison including ElevenLabs or Qwen3-TTS; no Claude Urdu translation numbers; no Pashto or Balochi results.
- FSRS-vs-HLR evidence not found.
- Several licence statements come from blog roundups; check each model's own card before shipping.
