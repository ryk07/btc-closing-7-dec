#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026 (make.fun program/v1).

Writes one exact price call plus one sentence of reasoning to
/output/entry.txt. Deterministic, standard library only, no network,
no working-directory assumptions: every path is absolute.
"""
import os

# Market facts checked on 6 December 2026 (all Binance BTC/USDT):
#   - 3 Dec daily high:        $59,640
#   - 5 Dec capitulation low:  $40,833  (record $3.76B of liquidations
#     on 4 Dec flushed longs; price then based above $40,833)
#   - 5 Dec daily close:       $43,756; live price at build ~$43,300
# The call is the 38.2% Fibonacci retracement of the $59,640-$40,833
# flush: the first meaningful retracement a short-covering relief
# rally reaches after a -27% week, before the breakdown zone above.
HIGH_USD = 59640
LOW_USD = 40833
RETRACE = 0.382

CALL_USD = round(LOW_USD + RETRACE * (HIGH_USD - LOW_USD))

ENTRY_TEXT = (
    "Bitcoin closes 7 December at ${price:,}. "
    "After the record $3.76B liquidation flush bottomed at $40,833 on "
    "5 December, short-covering retraces 38.2% of the "
    "$59,640-$40,833 drop.".format(price=CALL_USD)
)


def main():
    # Gate self-check: the sealed scorer only accepts 1-240 UTF-8
    # characters, non-blank, with exactly one price and one reason.
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count("${:,}".format(CALL_USD)) == 1, "one price call"
    out_path = os.path.join("/output", "entry.txt")
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(out_path)


if __name__ == "__main__":
    main()
