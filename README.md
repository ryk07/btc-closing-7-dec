# Bitcoin Closing Price on 7 December: $48,017

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One exact Bitcoin price call for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of concrete reasoning.

## The call

> Bitcoin closes 7 December at $48,017. After the record $3.76B
> liquidation flush bottomed at $40,833 on 5 December, short-covering
> retraces 38.2% of the $59,640-$40,833 drop.

## How it works

`main.py` (Python 3 stdlib only, no network, no working-directory
assumptions) computes the call from the Fibonacci retracement of the
flush and writes it deterministically to `/output/entry.txt`
(173 characters, inside the 1–240 gate). Run it from any directory:

```sh
python3 main.py
```

## Research basis (2026-12-06 ~05:20 WIB)

- BTC fell from a 3 December high of $59,640 to a 5 December low of
  $40,833 — a -27% week — on record $3.76B of liquidations on 4 Dec.
- The $40,833 low held and price based above it (~$43,300 at build
  time); the 5 December daily close was $43,756, down from $45,500
  on 4 December.
- With forced selling exhausted, a short-covering relief rally over
  the two sessions to the 7 December close reaches the first
  meaningful retracement: 38.2% of the $59,640-$40,833 drop, which
  is $48,017.
