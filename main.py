"""BTC Tomorrow: Sharpest Price Call Wins.

One committed call, written to /output/entry.txt. No hedging, no recap:
direction and target, the single catalyst that drives it inside the next
24 hours, and the exact level where the thesis is dead.

Reference spot when the call was struck (8 Dec 2026, ~00:40 UTC):
BTC ~$47,050 (Finnhub, Binance BTC/USDT), after a short-covering bounce
off Saturday's ~$40,844 low. Yesterday's high was $48,767.
"""

import os

# Tomorrow (9 Dec): fade the bounce into the FOMC. The 25bp hike itself is
# priced, so the damage comes from guidance: a hawkish 2027 dot plot at the
# 19:00 UTC decision lifts real yields into a market already bleeding spot
# ETF money ($1.8B of net outflows last week), forcing another leg of
# de-risking through the $45,000 round number toward $44,900.
CALL = (
    "BTC falls tomorrow to $44,900 as traders de-risk into the Dec 9 "
    "19:00 UTC FOMC, where a priced-in 25bp hike to 4.00-4.25% plus a "
    "hawkish 2027 dot plot lifts real yields and extends spot-ETF "
    "redemptions after $1.8B of outflows last week. "
    "A one-hour close above $48,767, yesterday's high, invalidates the call."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"entry must be 1-400 chars, got {len(text)}"
    assert text.count(". ") == 1 and text.endswith("."), "exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
