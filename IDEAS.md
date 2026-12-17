# Project Ideas, Future Plans & Brainstorms

> **Purpose:** Capture every side-project idea, feature concept, and architectural experiment that comes up while building **Jarvis**.
> 1. Keeps us laser-focused on the current milestone without losing creative sparks.
> 2. Serves as **real personal seed data** later when we test Jarvis's Long-Term Memory and Document Ingestion engine!

---

## Side-Project Ideas (Standalone Repos / Libraries)

### 1. Zero-Library HTTP/1.1 Server from Scratch
- **Date Logged:** 2026-10-29
- **Concept:** Build a working HTTP server from first principles using zero third-party frameworks—pure OS sockets (`socket()`, `bind()`, `listen()`, `accept()`, `recv()`, `send()`).
- **Goal:** Deeply master TCP sockets, raw HTTP byte parsing, routing dictionaries, non-blocking event loops, and the ASGI boundary (separating the socket server from the web framework).
- **Ultimate Boss Test:** Make our homemade server implement the real ASGI 3.0 `await app(scope, receive, send)` contract so it can actually boot and serve a real FastAPI `app` without Uvicorn!
- **Candidate Languages:** Python (`import socket` + `asyncio` only) or C/C++ (`<winsock2.h>` / `<sys/socket.h>`).

### 2. Developer Load, Resource-Limit & Failure-Mode Simulator Library
- **Date Logged:** 2026-10-29
- **Concept:** A developer-friendly library/tool to bombard a service with high-concurrency simulated traffic under strict resource caps (CPU, RAM, connection pools) to observe **when, where, and how** the system breaks.
- **Interesting Twist / Gap to Explore:** Traditional load testers (`k6`, `Locust`, `wrk`) focus on standard REST APIs. Modern apps (especially AI/LLM backends, WebSockets, and database-heavy apps) fail in unique ways: event-loop blocking, connection pool starvation, memory leaks on long-lived streams, and cascading upstream `429` rate limits. A tool that pairs load generation with real-time resource bottleneck & failure-mode diagnostics could be super valuable.

### 3. First-Principles Synth & Chromatic Instrument Tuner Studio (Audio Math Playground)
- **Date Logged:** 2026-11-04
- **Concept:** A zero-sample-file web/desktop audio lab with two halves that teach both directions of digital sound:
  1. **Play Instruments (Synthesis — Math → Speakers):** Generate playable keyboard/guitar/drum sounds purely from oscillation equations ($y(t) = A \sin(2\pi f t)$), waveforms (`sine`, `triangle`, `sawtooth`, `square`), ADSR volume envelopes, filters, and the 20-line Karplus-Strong plucked-string algorithm—visualized live on an oscilloscope canvas.
  2. **Tune Real Instruments (DSP Analysis — Microphone → Math):** Capture live microphone PCM samples, run **FFT / Autocorrelation pitch detection** to identify the exact note and cent deviation (e.g., `A4 = 440.0 Hz`, `-8 cents flat`), and render both Time-Domain (waveform) and Frequency-Domain (spectrum) graphs in real time.
- **Goal:** Demystify digital audio from scratch—sample rates (`44.1 kHz` / `48 kHz`), `Float32Array` PCM buffers, harmonics/timbre, Fourier transforms, and Web Audio API / Python `sounddevice` + `numpy`.
- **Bonus Payoff for Jarvis:** Mastering raw mic streams, PCM chunking, RMS silence/voice detection (VAD), and FFT spectrograms directly prepares us to build Jarvis's real-time Voice Interface (wake-word + STT + live voice waveform UI) without treating audio as a black box.
- **Candidate Stack:** Pure JS (`Web Audio API` + `<canvas>`) for instant browser playability, optionally paired with a Python DSP backend/CLI (`sounddevice` + `numpy.fft`).

### 4. First-Principles Indian Equities Screener, Tranche-Sizing & Quant Backtester
- **Date Logged:** 2026-11-06
- **Origin:** Real portfolio lessons from holding **MCX** (+900% structural monopoly + operating leverage, under-sized due to waiting for dips), **IEX** (regulatory market-coupling moat risk), and **Shree Renuka Sugars** (commodity/policy cyclicality).
- **3-Stage Learning & Build Roadmap:**
  1. **Master Stock & Accounting Parameters:** Understand P&L, Balance Sheet, Cash Flow (`CFO vs PAT`), `ROCE`/`ROE`, Operating Leverage, Valuation (`P/E`, `EV/EBITDA`, `PEG`), and sector nuances (e.g., Banks/NBFCs vs. Exchanges/Manufacturing).
  2. **Personal Systematic Workflow:** Rule-based filtering + 3-tranche *averaging-up* (pyramiding on earnings + strength) + thesis-invalidation exit rules so winners compound and losers stay capped.
  3. **Institutional / Quant Pipeline (Standalone Lab or Jarvis Skill):** Historical NSE backtesting (bias-free, no look-ahead/survivorship traps), Quality + Momentum factor scoring, and automated Screener/filing ingestion inside Jarvis.

### 5. Exhaustive Samsung Galaxy S25 Ultra Configuration & Tuning Guide (GitHub Repo)
- **Date Logged:** 2026-11-29
- **Concept:** Systematically map out and document every possible configuration on the Samsung Galaxy S25 Ultra—One UI settings, Display/Camera/Battery/Audio tuning, Good Lock modules, Modes & Routines, S Pen actions, Developer Options, and safe ADB/power-user tweaks—and publish it as a structured, searchable reference on GitHub.

### 6. AI Code-Quality Auditor + Codebase Rulebook / Skill Generator (with Its Own Rating Layer)
- **Date Logged:** 2026-12-01
- **Origin:** The Opensphere notes modularization. One feature used on five screens had five separate, drifting copies. One refactor removed about 4,800 lines and fixed bugs once for every screen. A second look against react.dev then showed more to clean (big files, hand-made data loading, effects used to sync state). A lot of this code was AI-written, and the AI kept copying instead of reusing.
- **Concept:** Use frontier models to audit a codebase feature by feature (duplicated components, the same logic in several places, files doing two jobs, state and effect anti-patterns, access rules that disagree), then generate a **repo-specific rulebook / agent skill** (CLAUDE.md rules, a Claude Code skill, lint rules) so AI coding agents and people stay inside the codebase's patterns from the first line, not after a refactor.
- **Three parts:**
  1. **Auditor:** map features to files, find duplication and drift, score each feature (reuse, file size and jobs, state and effects, consistency with official docs such as react.dev).
  2. **Rulebook / skill generator:** turn findings into short, checkable rules with examples from the repo itself ("a new notes place passes settings to `NotesPanel`", "every backend notes path checks access with the shared helper"), plus lint rules where a rule can be checked by machine.
  3. **Rating layer (the hard part):** prove the auditor and the rules are right, not just plausible.
- **Rating layer ideas:**
  - **History replay:** take merged PRs, run the auditor on the code before, and check whether it predicted the bugs later found by reviewers (the Codex review comments on the notes PRs are ready-made labels).
  - **Seeded defects:** plant known duplication, stale-reply races and access holes; measure what the auditor catches (precision and recall).
  - **A/B coding runs:** the same task done by an AI agent with and without the rulebook; compare review findings, duplicated lines and rule breaks.
  - **Human agreement:** a small set of features rated by hand to calibrate the scores.
- **Checkpoints:** treat each cleanup as a checkpoint, re-audit after it, and track the score over time (the notes work: checkpoint 1 = shared components; checkpoint 2 = file splits, reducers, data library).
- **Start with:** the Opensphere frontend and backend (big, real, already has a before / after case study).
- **Prior art to compare against:** ESLint, jscpd (copy-paste detection), SonarQube, CodeScene. The gap: they flag problems but do not learn the repo's own patterns, write rules an AI agent follows, or prove their own accuracy.

---

## Future Jarvis Ideas & Seeds

### 1. Dogfooding This File & Imported AI Memory (`.md`) into Jarvis's Memory
- Once Jarvis has PostgreSQL + `pgvector` semantic memory and safe file-reading tools, ingest `IDEAS.md`, `RESOURCES.md`, and exported personal memory `.md` files from other AI assistants (kept strictly gitignored in a local `data/` folder—never committed to Git!) as initial personal knowledge so Jarvis knows our preferences, background, learning goals, and project backlog.

### 2. Rebuilding Jarvis's Offline Neural Voice Pipeline from First Principles (No Wrapper Magic)
- **Date Logged:** 2026-11-06
- **Why:** In `Explainers/tools/build_voiceover.py`, we used `kokoro-onnx` + `soundfile` pragmatically to narrate explainer videos—but before shipping Voice inside **Jarvis**, we want to understand every byte well enough to write it ourselves without AI or black-box wrappers.
- **4-Step "Zero-Magic" Build Path (When We Reach the Voice Milestone):**
  1. **Raw `.wav` Binary Writer in Pure Python (`struct.pack`, 0 third-party libraries):** Hand-write the 44-byte RIFF/WAVE header + 16-bit signed PCM integers from scratch so audio files stop feeling mysterious.
  2. **Text → Phonemes → Token IDs (`G2P`):** Understand why TTS models consume IPA phonetic symbols (`"enough"` → `ɪˈnʌf` → integer IDs) rather than raw English spelling.
  3. **Direct `onnxruntime.InferenceSession` (Drop the `kokoro-onnx` Wrapper):** Load `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin` directly with `onnxruntime` + `numpy`, inspect the exact input tensors (`tokens`, 256-float `style` voice vector—even blending two voice vectors mathematically!—and `speed`), and capture the raw `float32` waveform array.
  4. **Real-Time Async Sentence Streaming in FastAPI:** Pipe Ollama's streaming text tokens into a sentence splitter + background worker so Jarvis starts speaking Sentence #1 out loud while Sentence #2 is still generating.
