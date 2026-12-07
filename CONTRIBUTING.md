# Contributing to reel-thumbs

Thanks for helping. This is a small library, and small, focused
contributions are the most welcome kind.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e . pytest numpy Pillow
python -m pytest -q
```

Python 3.9 or newer. ffmpeg is required for the video tests
(`tests/test_thumbs.py` skips those tests gracefully when ffmpeg is
absent). Install it with `sudo apt-get install -y ffmpeg` on Ubuntu.

## How to contribute

1. Pick an open issue, or open one first if you found a bug — a short
   description and a small example are enough.
2. Fork the repo, create a branch from `main`, make the change.
3. Add or update a test. Run `python -m pytest -q` — all tests must pass.
4. Open a pull request. Say what it changes and why, in plain words.
   One change per PR, please — a PR that does three things is hard
   to review.

## What makes a good PR here

- A bug fix with a failing-before / passing-after test.
- A new scoring option (configurable weights, a new signal), with a
  test and a README row.
- A docs example that actually runs.
- An edge case (a video shorter than a second, a grayscale frame, a
  title longer than 60 characters, a missing ffmpeg).

## What we will not merge

- Changes that add a paid dependency, a network call beyond the
  YuNet model download, or an API key.
- PRs that only reformat code.

## Review

The maintainer reviews PRs and merges the good ones. If your PR has
not had a reply in a week, a polite comment bumping it is fine.
