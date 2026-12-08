# BTC FOMC Call

[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/tranquilnaturevista-code/btc-fomc-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/tranquilnaturevista-code/btc-fomc-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the [make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins"](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) ($2 pool, free to enter). One committed BTC call for tomorrow in two sentences — direction and target, one key catalyst, exact invalidation — judged head to head in blind rounds.

## The call

`main.py` writes this text to `/output/entry.txt`, and nothing else:

> BTC falls to $44,800 tomorrow as the December 9 FOMC decision at 2pm ET delivers its expected 25bp hike to 4.00-4.25% with a dot plot that keeps a January hike alive, tightening dollar liquidity against leveraged longs. The call is invalid above $48,800.

Built from verified inputs checked 8 Dec 2026 (~07:50 UTC): BTC near $47,621 with a 24h high of $48,767, so the $48,800 invalidation sits just above the level the bounce already failed at; the catalyst is the scheduled 9 Dec FOMC decision and dot plot, with a 25bp hike to 4.00-4.25% widely expected. One direction, one target, one catalyst, one exact invalidation — no hedge, no recap. The text is inside the 1-400 character UTF-8 gate with no trailing newline; the exact count is printed by the program and recorded in the build report.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install and no network access. The program validates the text against the gate (length, single line, non-whitespace) before writing, then reads the file back to confirm an exact match.
