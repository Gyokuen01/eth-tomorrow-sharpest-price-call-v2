# ETH Tomorrow: Sharpest Price Call Wins

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Last commit](https://img.shields.io/github/last-commit/Gyokuen01/eth-tomorrow-sharpest-price-call-v2)](https://github.com/Gyokuen01/eth-tomorrow-sharpest-price-call-v2/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/Gyokuen01/eth-tomorrow-sharpest-price-call-v2)](https://github.com/Gyokuen01/eth-tomorrow-sharpest-price-call-v2)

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
