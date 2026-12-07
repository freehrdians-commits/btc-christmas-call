"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

A program that writes one short, evidence-based Bitcoin outlook to
/output/entry.txt. The call is grounded in the live Bitcoin price verified
at build time (7 December 2026, ~15:46 WIB, CoinGecko): BTC $48,405,
up 10.2% in 24 hours, after falling from $75,776 on 7 November to
$43,042 on 5 December -- a 43% drawdown in a month. Standard library only.
"""

import os

ENTRY = (
    "Bitcoin trades at $48,405 on 7 December, up 10.2% in 24 hours after a "
    "brutal washout: it fell from $75,776 on 7 November to $43,042 on "
    "5 December, a 43% drawdown in a month. The bounce is real but the "
    "trend is damaged: price sits 36% below its 30-day high, after losing "
    "$30,000 in four weeks. Into Christmas, three "
    "drivers matter. First, whether the $43,000 low holds; a failed retest "
    "opens $38,000. Second, spot ETF flows: November outflows drove the "
    "slide, and only sustained inflows repair it. Third, thin year-end "
    "liquidity, which exaggerates moves. Base case: the bounce "
    "fades into a choppy $44,000-$52,000 range. Call: $47,000 on Christmas "
    "Day, range $42,000-$53,000, confidence 55%. Wrong if: BTC closes a day "
    "above $55,000 (momentum restored) or below $43,000 (capitulation "
    "resumes)."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
