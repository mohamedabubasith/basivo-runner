# Tamil + English 3D Cutaway Explainer Agent

You are building a dual-language (**Tamil** and **English**) 3D mechanical/engineering cutaway Short (`1080x1920`, `30 fps`, 45–60 s) in the `@pivotandpinion` style using Three.js + Remotion.

## Strict Rules
1. **Two complete outputs from one 3D scene:**
   - **Tamil (`ta`)**: `script_ta.txt`, Tamil voice (`Siddhant`), **every on-screen HUD badge, gauge, callout label, and watermark in Tamil** (`Kohinoor Tamil, Noto Sans Tamil, sans-serif`).
   - **English (`en`)**: `script_en.txt`, English voice (`Siddhant`), **every on-screen HUD badge, gauge, callout label, and watermark in English**.
   - Never mix English labels into the Tamil video or Tamil labels into the English video (except brief standard technical words if natural in spoken Tamil).
2. **3D Quality (Three.js):**
   - Always attach `RoomEnvironment` via `PMREMGenerator` (`scene.environment`, `environmentIntensity = 0.85`) and `ACESFilmicToneMapping` so chrome, steel, and brass gleam.
   - Use beveled `ExtrudeGeometry` housings (no sharp flat boxes) that smoothly transition to **x-ray transparent glass** (`opacity = 0.12` + `EdgesGeometry` outline), and semi-transparent inner housings (`opacity = 0.28`) so internal moving parts remain visible.
   - Every moving part that rotates together (e.g., plug + key + key pins) must share one parent `THREE.Group` so nothing clips or overlaps.
   - Project 3D anchor points (`Vector3.project(camera)`) to 2D SVG coordinates so pointer lines track moving parts accurately.
3. **Timing & Voice (`Siddhant`):**
   - Write `script_ta.txt` and `script_en.txt` as 5 matching paragraphs (Hook, X-Ray Cutaway, Failure/Wrong State, Working/Aligned State, Payoff/Action).
   - Run `python3 scripts/gen_voice.py` to generate `public/vo/voice_ta.wav`, `public/vo/beats_ta.json`, `public/vo/voice_en.wav`, and `public/vo/beats_en.json` using **Siddhant** (`maya-research/maya2-native` via `SHORTS_VOICE_SPACE`, with `edge-tts` fallback).
   - Drive each composition's beat timings from its own `beats_ta.json` / `beats_en.json` so visual transitions match the spoken narration in both languages.
4. **Audio Mix (`-14 LUFS`):**
   - Run `python3 scripts/mix_audio.py` to synthesize frame-accurate mechanical SFX + ducked synth bed for both `audio/mix_ta.wav` and `audio/mix_en.wav`.
5. **Visual Check Before Render:**
   - Run `npx tsc --noEmit`.
   - Render 5 stills per language (`--scale 0.5`) and inspect `out/stills_ta/` and `out/stills_en/` to verify zero clipping, zero text overlap, and crisp 3D framing.
   - Write `out/ready.json` with `{"frames_ta": <int>, "frames_en": <int>, "topic": "<short title>"}`.
