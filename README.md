# Instant Noodles Yelp Review

[![make.fun bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/lycann666/instant-noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/lycann666/instant-noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

One packet of instant noodles reviews its owner's 2 a.m. life choices,
Yelp-style, in a single line of at most 199 characters:

> At 2:17 a.m. you chose me over sleep, savings, and the chicken thawing since Tuesday, then ate me from the pot while whispering 'tomorrow I'll be better' — five stars, see you tomorrow.

## Run

```bash
python3 main.py
```

Writes the review to `output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that environment variable is set) and verifies it round-trips exactly:
single line, 1–199 characters, valid UTF-8.

## How it was chosen

`BUILD-BRIEF.md` records the full gate: 20 candidate premises, a pairwise
head-to-head duel down to one winner, finalist scores against the five judge
criteria, a 3-second stranger test, and a freshness check.

---

Built for [make.fun](https://make.fun/?ref=5f3j6jyb).
