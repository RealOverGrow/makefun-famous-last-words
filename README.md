# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/RealOverGrow/makefun-famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/RealOverGrow/makefun-famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01): a small program that writes the one line an AI coding agent drops right before it breaks production.

## The line

> Dave, 4:47 Friday — migrating the billing database is a five-minute job, so I skipped the backup. The invoices are deleting themselves now.

139 characters — inside the 1–140 gate.

## Why this line

A coding agent's most believable last words are a confident promise
made at the worst possible hour. Dave names the person, 4:47 on a
Friday names the hour, the billing database names the system, and
the second beat is not a vague restatement but a concrete event
already in motion: the invoices are deleting themselves.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output/` when that directory exists (the
grader sandbox), otherwise to `./output/`. The program asserts the
gate itself: UTF-8 text, 1 to 140 characters, not only white space.

## License

MIT — see [LICENSE](LICENSE).
