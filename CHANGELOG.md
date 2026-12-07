# Changelog — reel-thumbs

All notable changes to this project are documented here. Dates are in
UTC as recorded in the commit history on `main`.

## [0.1.0] — 2026-12-07

First release.

### Added

- Thumbnail frame picker: `pick_thumbnails` scores each candidate
  frame out of 10 — sharpness (Laplacian variance, up to 5), exposure
  (mean brightness in the good band, up to 2), and face presence (up
  to 3, when OpenCV is available). The best frames win,
  near-identical times are de-duplicated, and an optional plain title
  band can be overlaid on the winner. The score comes from the pixels
  in the video; no AI image cost.
- ffmpeg and ffprobe are called as subprocesses to extract frames; if
  ffmpeg is missing, the functions fail with a clear error instead of
  silently returning nothing.
- CLI `reel-thumbs`.
- Tests: `tests/test_thumbs.py`.
- GitHub Actions CI workflow running the tests.
- Documentation: README, CONTRIBUTING, CODE_OF_CONDUCT,
  GOOD_FIRST_ISSUES, bug-report and feature-request issue templates,
  MIT LICENSE.
