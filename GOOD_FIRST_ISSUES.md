# Seeded good-first-issues for reel-thumbs

These are real, small, scoped issues to file on GitHub once the repo
exists. File them one at a time (not all at once), label each
`good first issue`, and keep each one finishable in a single PR.
Do not file fake issues — each of these is a genuine gap in the
package as shipped in v0.1.0.

1. **Configurable score weights** — `score_frame` hard-codes
   sharpness 0–5, exposure 0–2, face 0–3. Add a `weights` parameter
   (defaulting to the current split) so a caller who cares more
   about faces than sharpness can re-weight, with tests.
   Labels: `good first issue`, `enhancement`.
2. **A `--json` / `--quiet` CLI flag** — the CLI always prints the
   full JSON list. Add a `--quiet` flag that prints only the winning
   thumbnail path, with a test.
   Labels: `good first issue`, `enhancement`.
3. **Title overlay font on macOS / Windows** — `_overlay_title`
   only tries the DejaVu path that exists on Linux and falls back to
   Pillow's tiny default font. Look for a bold system font on macOS
   and Windows too, with a test that the band is drawn.
   Labels: `good first issue`, `bug`.
4. **A video shorter than a second returns fewer thumbnails than
   asked** — `pick_thumbnails` extracts 2x frames spread across the
   duration; on a 0.5s video several extraction times collapse to
   the same frame and de-duplication drops them. Handle very short
   videos so `count` is honoured when the frames exist, with a test.
   Labels: `good first issue`, `bug`.
5. **Score should mention blur in the reason** — a very soft frame
   today gets the reason "usable frame", which hides the problem.
   Add a "blurry" reason when the sharpness sub-score is below 1,
   with a test.
   Labels: `good first issue`, `enhancement`.
6. **Cache the YuNet model download check** — `_face_bonus` calls
   `_ensure_yunet_model` on every frame, which checks the cache
   directory each time. Cache the resolved model path in the module
   after the first successful lookup, with a test.
   Labels: `good first issue`, `enhancement`.
7. **Example test video in the repo** — tests generate a video with
   ffmpeg at setup, but there is no small committed example video or
   image for a new contributor to try the CLI on. Add a tiny
   generated example (or a script that makes one) and a README
   walkthrough of running the CLI on it, with a test.
   Labels: `good first issue`, `documentation`.
8. **`pick_thumbnails` should accept a `Path`, not just a string** —
   today it calls `Path(video_path)` so a `Path` works, but the CLI
   and the docstring do not say so. Document it, add a test that
   passes a `Path` object, and make `out_dir` accept a `Path` too.
   Labels: `good first issue`, `documentation`.
