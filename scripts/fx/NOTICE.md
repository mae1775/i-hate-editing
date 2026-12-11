# Notice

The scripts in this directory come from **taga-edit** by Doji Creates, MIT
licensed (`LICENSE-taga-edit`, Copyright (c) 2026 Doji Creates). They were
adapted to run inside this skill.

| taga-edit file | Here | Changes |
|---|---|---|
| `tools/_bin.py` | `_bin.py` | none |
| `tools/kinetic.py` | `kinetic.py` | dropped the `words` step (faster-whisper, auto-detected language); word times come from `scripts/transcribe.py` |
| `tools/morph.py` | `morph.py` | node deps read from `scripts/fx/node_modules` |
| `tools/images.py` | `images.py` | image folder is `--folder` (default `studio/assets/images`) instead of `IMAGES/` |
| `tools/zoom.py` | `zoom.py` | none |
| `tools/join_clips.py` | `join_clips.py` | `--folder` is required; dropped `--trim` (the EDL owns cutting here) |
| `tools/sfx.py` | `synth_sfx.py` | renamed so it is not confused with `scripts/sfx.py` |
| `tools/grade.py` | `look.py` | renamed so it is not confused with `scripts/grade.py` |
| `package.json` | `package.json` | renamed the package |

Not brought over, because this skill already does the job with stricter rules:
`trim_dead_air.py` (`silences.py` + the EDL), `captions.py` (`transcribe.py` +
`captions.py` + the proofread gate; taga-edit auto-detects the language, which
`HARD-RULES.md` forbids), `music.py` (`scripts/music.py`).

Runtime dependencies (not vendored): numpy, Pillow, FFmpeg, and for
`morph.py` the npm packages `hyperframes` and `gsap`.
