# The Funniest One-Line Excuse Your Cat Gave for Knocking It Over

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412) [![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/qsc985/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412) [![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/qsc985/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

A tiny pure-stdlib Python program that writes one line — the excuse your cat gave for knocking it over, in the cat's own voice — to `entry.txt`.

> I pushed your favorite mug off because it was the only thing in this house that hadn't learned to flinch yet.

## Rationale

No apology, no gravity lecture: the cat frames the broken mug as the last holdout in a household hierarchy it clearly believes it runs. The concrete object (your favorite mug) grounds the scene, and the closing "flinch yet" twists an accident into discipline — delivered by a cat who is plainly not sorry.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
cat /tmp/cat-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, output goes to `/output/entry.txt`. The program asserts the entry is a single line of 1–280 characters before writing it as UTF-8.
