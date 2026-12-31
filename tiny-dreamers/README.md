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

## Episodes 3–6 (four formats)

| ep | Title | Length | Script | World |
|---|---|---|---|---|
| 3 | Can You Guess Who Says Moo? | 23 s | `ep3.py` | `worlds.Farm` |
| 4 | Which Fruit Disappeared? | 25 s | `ep4.py` | `worlds.Picnic` |
| 5 | Can You Count to Five? | 22 s | `ep5.py` | `worlds.Pond` |
| 6 | Sharing Is Fun! | 25 s | `ep6.py` | `worlds.Playroom` |

Build order for one episode (N = seconds × 30):

1. `python audio4.py EP` – voices, animal sounds, foley, music, lip-sync and subtitle timing
2. `python portraits.py Duck|Cow|Cat` – picture loops (episode 3 only)
3. `python render.py EP 0 N --w 900 --h 1600 --spp 2 --threads 2` – can be started twice; workers share frames
4. `python post4.py EP` – titles, subtitles, grade, 1080×1920 encode

All sounds, including the animals, are synthesised; no recordings, stock footage or paid services are used.

## Episodes 7–8 (puzzle and rainy day)

| Ep | Title | Length | Staging | World and props |
|---|---|---|---|---|
| 7 | Can You Solve Pogo's Puzzle? | 25 s | `ep7.py` | `sets7.MagicRoom`, `sets7.Board` (the shape order is defined once, in `Board.ORDER`) |
| 8 | What Do We Need on a Rainy Day? | 25 s | `ep8.py` | `sets7.Cozy`, `sets7.RainyGarden`, umbrella, boots, sunglasses, bag |

Built like episodes 3–6: `audio4.py EP`, then `render.py EP 0 750 --w 900 --h 1600 --spp 2`, then `post4.py EP`.
All voices, music, rain and splashes are synthesised; no recordings or stock footage are used.
