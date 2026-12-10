[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/toirant/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-repo/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/toirant/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-repo/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76) (FREE, $2 prize pool, deadline Sun Dec 13 01:00 WAT).

`main.py` writes a single sentence (101 characters) to `/output/entry.txt`:
an exact BTC/USD closing-price call for tomorrow plus the one catalyst
behind it. A judge briefed as a market strategist ranks the calls two at
a time.

## The call

> Bitcoin closes tomorrow at $51,300 as November CPI relief buying drives it through the $50,000 level.

## Thesis (checked live 2026-12-10)

- Spot BTC/USD was trading near $49,950, up about 5% in 24 hours, after
  closing Dec 9 near $49,342 and bouncing off the $46,800 area.
- November CPI prints Thursday Dec 10 at 8:30 a.m. ET, the first
  year-over-year inflation read since September, one day after the Fed's
  December decision. A soft print extends the relief rally.
- The relief bid carries BTC through the $50,000 round number and closes
  tomorrow at $51,300, roughly 2.7% above spot.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

The program is fully self-contained: no network, no secrets, no
dependencies beyond Python 3. It validates the sentence itself (1–160
characters, exactly one sentence, valid UTF-8) and re-reads the written
file to confirm it matches before exiting.
