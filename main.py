#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (1-180 UTF-8 characters, one line).

The call, grounded in the 5 Dec 2026 market: BTC crashed to a $41,541
intraday low on 5 Dec 2026 (down ~25% in a week, $3.7B liquidations) as
post-quantum panic hit — on 2 Dec eight tech giants signed a joint
post-quantum statement and Cloudflare promised a fully post-quantum
network by 2027. So the line bets on a violent rebound driven by AI
trading, then escalates with the irreversible second beat the panic
implies: an AI cracking a dormant 2011 wallet and stealing
10,000 BTC in a single day. Checkable in 2027: the $250,000 print,
the 60% AI share of trading, and the theft itself. Entry is 152 chars.
"""

import os

ENTRY = (
    "Bitcoin rebounds to $250,000 by 30 June 2027 as AI agents run 60% of "
    "trading \u2014 then an AI cracks a dormant 2011 wallet and steals "
    "10,000 BTC in one day."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
