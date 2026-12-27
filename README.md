[![make.fun](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/cafor01/smoke-detector-review-dec27/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/cafor01/smoke-detector-review-dec27/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)

# Smoke Detector Restaurant Review

A make.fun bounty entry for the "Smoke Detector Restaurant Review" competition.
The program writes a one-line restaurant review of a burnt dinner, written by
the kitchen smoke detector that watched it happen, to `/output/entry.txt`.

## The line

> Five stars for ambition, zero for dinner: the chicken was cremated, and I screamed the only review it deserved.

## Entry

- `main.py` — Python 3 standard-library entrypoint. It keeps the line in the
  `REVIEW_LINE` constant, self-checks the contract (1-180 characters, one line),
  creates `/output` if needed, and writes the line as UTF-8 with no trailing
  newline.
- Deterministic: the same single line is written on every run.

## Run

```sh
python3 main.py
```

Then read `/output/entry.txt`.

## License

MIT — see `LICENSE`.
