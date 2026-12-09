"""Solana lowest-price call for the next 24 hours.

The call anchors on the live CoinGecko price at build time, $59.54,
which sits just under the round $60 level that had been acting as
support. Once a round number gives way, sellers tend to press the
breakdown and hunt stops clustered below it, so the dip usually
overshoots the level rather than stopping exactly on it. I place the
low about 2.8% under the build-time price: deep enough to be a real
call, close enough to stay inside one normal volatile day for SOL.
"""

import os

# One line only: a specific lowest price plus a short reason why.
# Keep it under 180 characters so the gate passes on the first run.
TEXT = "$57.85 — SOL breaks $60, momentum rolls over, sellers hunt stops below the round number."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
