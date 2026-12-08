"""Daily Solana research formula.

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure Python 3 stdlib, deterministic, no network: the formula is embedded
below so the program reproduces byte-identical output on every run.

Gate: the text is UTF-8, 1-600 characters, not only whitespace.
"""

import os
import sys

ENTRY_TEXT = (
    "06:00 UTC daily. 1) Pull: Birdeye price+volume, Helius webhooks "
    "(top-100 token transfers), Dune solana.dex_trades, LunarCrush "
    "sentiment, CoinGecko trending. 2) Score 0-100: momentum 40, volume "
    "vs 30d median 30, whale inflow 20, sentiment 10; flag >=70. "
    "3) Confirm 2 of 3: +5% in 24h, volume >2x median, whale net "
    "inflow >$500k. 4) Alert once via Telegram @SolDeskAlert, one thread "
    "per token, 6h dedup on token+signal; 18:00 UTC digest. 5) Guard: "
    "Birdeye cache 60s, retry 3x with backoff, skip missing Dune rows, "
    "Sentry on failure, halt if API spend >$2/day. Quiet days post a "
    "'no flags' note."
)


def output_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(wanted, exist_ok=True)
        return wanted
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 600):
        raise SystemExit("entry text must be 1-600 characters")
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (target, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
