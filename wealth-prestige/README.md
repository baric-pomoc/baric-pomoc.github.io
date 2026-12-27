# Wealth & Prestige, Episode 01

Source for the 7:42 documentary "5 Skills That Can Make You More Money in 2027" (1920x1080, 30 fps).

Set `WP_OUT` (output folder) and `TD_MODELS` (voice model and font folder), then run from `src/`:

1. `voice.py` narration and word timing
2. `music.py` original score, sound effects and mix
3. `r3.py all` 3D keyframes (Blender `bpy`; slow on CPU, skips finished frames)
4. `assemble.py srt`, then `assemble.py PART NPARTS` for each part; join the parts and mux with `mix.wav`
5. `thumb.py` 1280x720 thumbnail

`script.py` holds the narration, `plan.py` the edit list, `sets.py`/`w3.py` the 3D scenes and cast,
`mg.py` the motion graphics. Rendered media is not committed.
