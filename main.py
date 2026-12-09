"""ETH Tomorrow: Sharpest Price Call Wins (make.fun entry).

Call: ETH falls to $1,385 tomorrow.

Reference prices (CoinGecko, at build time):
  - spot: $1,440.53
  - 24h high: $1,464.40
  - 24h low: $1,407.44

Direction is DOWN: sellers stay in control after the failed push
above $1,464. The call is wrong if ETH closes above $1,465.

Why $1,385: the target sits below the 24h low of $1,407.44, so the
call requires a genuine break of the current range, not a drift
inside it. A mere retest of the low would not be enough.
Why $1,465: the invalidation sits just above the 24h high of
$1,464.40, so a close above $1,465 proves the failed push was not
a rejection at all and the sellers-lose-control thesis is dead.

Deterministic, no network access at run time. The program writes
exactly one call (1-2 sentences, at most 240 characters) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "ETH falls to $1,385 tomorrow as sellers stay in control "
    "after the failed push above $1,464. "
    "The call is wrong if ETH closes above $1,465."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry ({len(ENTRY)} chars) to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
