# Tiny Dreamers – two 25-second Shorts

Fully procedural 3D animation: characters, garden, acting, music and effects are all code.

| File | What it does |
|---|---|
| `src/lib.py` | sculpting, hair/fur strands, materials, easing |
| `src/kids.py` | Theo and Mira (models and rigs) |
| `src/animals.py` | Pogo, the baby cow, duck and lion portraits |
| `src/env.py`, `src/scene.py` | garden, lighting, camera, render settings |
| `src/story.py` | dialogue and timing |
| `src/act.py` | acting layer (gaze, blinks, lip-sync, walk), props |
| `src/ep1.py`, `src/ep2.py` | direction of each episode, shot by shot |
| `src/audio.py` | voices, sound effects, music, lip-sync data |
| `src/portraits.py` | animated duck / cow / lion for the guessing game |
| `src/render.py`, `src/post.py` | frame render, then grade + text + MP4 |

## Rebuild

Needs Python 3.13, `ffmpeg`, and `pip install bpy==5.3.1 kokoro-onnx soundfile scipy scikit-image pillow`.
Put `kokoro-v1.0.onnx`, `voices-v1.0.bin` (kokoro-onnx GitHub releases, `model-files-v1.0`) and `Baloo2.ttf` (Google Fonts) in `models/`.
Run from `tiny-dreamers/`. Order matters: audio first, because it writes the lip-sync data.

    python src/audio.py 1
    for n in Duck Cow Lion; do python src/portraits.py $n; done
    python src/render.py 1 0 750 --spp 4
    python src/post.py 1

Rendering resumes where it stopped: existing frames are skipped. If a render was killed, delete leftover `*.lock` files first.
