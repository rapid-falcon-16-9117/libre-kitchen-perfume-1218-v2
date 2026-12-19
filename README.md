# libre-kitchen-perfume-1218-v2

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rapid-falcon-16-9117/libre-kitchen-perfume-1218-v2/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rapid-falcon-16-9117/libre-kitchen-perfume-1218-v2/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A single-bottle, kitchen-table DIY perfume recipe inspired by Libre's public
notes (lavender split across top and heart, mandarin, blackcurrant,
petitgrain, orange blossom, jasmine, musk, vanilla, cedar, ambergris).
Original inspired-by formula — not the proprietary one. Every ingredient is
given in grams, the layers sum to a verifiable 50.0g at 20% fragrance
(eau de parfum strength), with simple mixing and maceration steps and a
patch-test safety note for a first-time maker.

The entry text is 790 characters (gate: 1–800 characters).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/libre-v2-out python3 main.py
cat /tmp/libre-v2-out/entry.txt
```

`main.py` (Python 3 standard library only) self-checks the character count,
the 50.0g ingredient sum, and the 20% fragrance share before writing
`entry.txt` (mode 0644) to `$MAKEFUN_OUTPUT_DIR`, or `/output` if unset.

Owner: rapid-falcon-16-9117 · Referral code: 9fhtyn8n
