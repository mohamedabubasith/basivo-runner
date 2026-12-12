"""Synthesize paragraph-by-paragraph voice_<lang>.wav + beats_<lang>.json using Maya 2 Native on CPU."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

script_path = Path(sys.argv[1])
lang = sys.argv[2]  # "ta" or "en"
voice_name = sys.argv[3]  # e.g. "Siddhant"
maya_src = Path(sys.argv[4])
out_dir = Path(sys.argv[5])
out_dir.mkdir(parents=True, exist_ok=True)

import numpy as np
import soundfile as sf
import torch

for p in (maya_src, maya_src / "scripts"):
    sys.path.insert(0, str(p))

from maya3 import hub
from maya3.prompt import DEFAULT_BUILDER, MODES, VoiceRegistry, load_named_voices
from maya3.text import normalise_text
from transformers import MimiModel
from tts.data.packing_v2 import PackerV2
from tts.model.load_s3 import load_model_for_eval
import s2_serve_controls as S

torch.set_num_threads(os.cpu_count() or 4)
dev, dt = "cpu", torch.float32
t0 = time.monotonic()

r = hub.resolve("maya-research/maya2-native", include_model_config=True)
model, _ = load_model_for_eval(
    r["ckpt"],
    device=dev,
    dtype=dt,
    config=r.get("model_config"),
    amortize_frac=1.0,
    cfg={"model": {"backbone": r["backbone_dir"], "attn": "sdpa"}, "data": {"max_tokens": 8192}},
    require_anchor=True,
    verbose=False,
)
model.eval()
model.depth.float()
mimi = MimiModel.from_pretrained(r["mimi_dir"]).eval()
packer = PackerV2(model.backbone.tokenizer, model.backbone.token_ids, max_tokens=8192)
prior = S.load_prior(str(maya_src / "configs/text_frames_prior.json"))
reg = VoiceRegistry()
load_named_voices(reg, r["voices_json"])

v = reg.get(voice_name)
_, use_mem = MODES[v.mode]
refs = np.asarray(v.ecapa, np.float32).reshape(1, 192) if v.ecapa is not None else np.zeros((1, 192), np.float32)
with torch.inference_mode():
    mem = model.depth.spk_memory(torch.as_tensor(refs)[None], "ecapa", null_mask=torch.tensor([not use_mem]))

print(f"Maya 2 voice '{voice_name}' loaded in {time.monotonic() - t0:.1f}s", flush=True)

paras = [p.strip() for p in script_path.read_text(encoding="utf-8").strip().split("\n\n") if p.strip()]
sr = 24000
lead_s, gap_s, trail_s = 0.25, 0.45, 0.8
chunks = [np.zeros(int(lead_s * sr), dtype=np.float32)]
cur_s = lead_s
beats = []

for idx, para in enumerate(paras):
    t1 = time.monotonic()
    text = normalise_text(para, lang)
    with torch.inference_mode():
        prompt, _ = S.prompt_from_example((v.builder or DEFAULT_BUILDER).example(packer, v, text, lang), model, dev, dt, 32)
        ef, er = S.expected_frames(prior, lang, len(text))
        sess = S.ServeSession(model, mem, torch.ones(1, 1, dtype=torch.bool), q_serve=32, temp=0.7, top_k=64, device=dev)
        torch.manual_seed(1000 + idx)
        codes, reason, _ = sess.speak(prompt.to(dt), cap=int(2.0 * (ef + er) + 40), stop="controlled", min_frames=max(4, int(0.5 * ef)))
        w = mimi.decode(codes[None].long())[0][0, 0].float().numpy()
    w = np.clip(w, -1.0, 1.0).astype(np.float32)

    # Trim leading/trailing silence cleanly
    raw_p = out_dir / f"_raw_{idx}.wav"
    trim_p = out_dir / f"_trim_{idx}.wav"
    sf.write(raw_p, w, sr, subtype="PCM_16")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw_p),
        "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
        "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", str(trim_p)
    ], check=True)
    _, trimmed = sf.read(trim_p, dtype="float32") if False else (sr, sf.read(trim_p, dtype="float32")[0])
    raw_p.unlink(missing_ok=True)
    trim_p.unlink(missing_ok=True)

    dur_s = len(trimmed) / sr
    beats.append({
        "beat": idx + 1,
        "start_s": round(cur_s, 3),
        "end_s": round(cur_s + dur_s, 3),
        "start_f": round(cur_s * 30),
        "end_f": round((cur_s + dur_s) * 30),
        "text": para,
    })
    chunks.append(trimmed)
    cur_s += dur_s
    if idx < len(paras) - 1:
        chunks.append(np.zeros(int(gap_s * sr), dtype=np.float32))
        cur_s += gap_s
    print(f"  Beat {idx + 1}: {dur_s:.2f}s in {time.monotonic() - t1:.1f}s ({reason})", flush=True)

chunks.append(np.zeros(int(trail_s * sr), dtype=np.float32))
cur_s += trail_s

full = np.concatenate(chunks)
wav_out = out_dir / f"voice_{lang}.wav"
sf.write(wav_out, np.clip(full, -1.0, 1.0), sr, subtype="PCM_16")

meta = {
    "lang": lang,
    "voice": voice_name,
    "duration_s": round(cur_s, 3),
    "total_frames": round(cur_s * 30),
    "beats": beats,
}
(out_dir / f"beats_{lang}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
print(f"Wrote {wav_out} ({cur_s:.2f}s, {meta['total_frames']} frames)", flush=True)
