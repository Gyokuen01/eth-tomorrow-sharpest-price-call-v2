# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Gyokuen01/eth-tomorrow-sharpest-price-call-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Gyokuen01/eth-tomorrow-sharpest-price-call-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty: [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

## The call

> ETH falls to $1,385 tomorrow as sellers stay in control after the failed push above $1,464. The call is wrong if ETH closes above $1,465.

- **Direction:** DOWN — target $1,385.
- **Catalyst:** sellers stay in control after the failed push above $1,464.
- **Invalidation (exact):** the call is wrong if ETH closes above $1,465.

## Reference prices (CoinGecko, at build time)

- Spot: $1,440.53
- 24h high: $1,464.40
- 24h low: $1,407.44

The $1,385 target sits below the 24h low, so the call needs a real
break of the range. The $1,465 invalidation sits just above the 24h
high, so a close above it kills the thesis outright.

## How to run

```sh
python3 main.py
```

Deterministic, no network access. The program writes the call to
`$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints the
character count (137, within the 240-character limit).

## Local test (verified)

```
$ python3 main.py
wrote entry (137 chars) to /output/entry.txt
$ cat /output/entry.txt
ETH falls to $1,385 tomorrow as sellers stay in control after the failed push above $1,464. The call is wrong if ETH closes above $1,465.
```

## License

MIT — see [LICENSE](LICENSE).
