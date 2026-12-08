"""The Daily Solana Research Formula — make.fun entry.

Writes the formula to /output/entry.txt (gate: 1-600 UTF-8 chars).
"""

import os

ENTRY = (
    "06:00 UTC daily: 1) Helius webhooks + Birdeye pull SOL price, 24h volume, "
    "DEX flows; 2) Dune flags wallets >$100k net inflow and new mints >$500k "
    "liquidity; 3) LunarCrush sentiment <0.4 or >0.8 separates noise from "
    "breakout; 4) LLM scores each flag 0-10, alerts only score \u22657 AND volume "
    "+50% \u2014 Telegram urgent, else 18:00 digest; dedup token+signal 6h; "
    "5) on Helius 429 or missing Dune data retry 3x/60s backoff, then page "
    "on-call and log the gap \u2014 never alert on stale data."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-600 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
