"""BTC Tomorrow: Sharpest Price Call Wins -- entry program.

Writes one committed BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt: direction + target, one key catalyst, exact
invalidation. Deterministic, no network at runtime.

Verified inputs at build time (checked 8 Dec 2026, ~14:50 WIB /
07:50 UTC, via web search finance/news):
- Price: BTC/USDT 47,620.82 at 2026-12-08 07:47:39 UTC (Finnhub,
  Binance pair); session range high 48,766.96, low 46,066.66,
  previous close 47,820.14. Cross-checked against CoinGlass
  (~47,620 at 14:44 UTC+8, 24h range 46,045.3-48,750.0).
- Catalyst: FOMC meeting 8-9 Dec 2026, rate decision 9 Dec
  2:00 p.m. ET with Summary of Economic Projections / dot plot
  (Federal Reserve calendar as reported by ForexNews, FXStreet,
  Kiplinger). A 25bp hike to 4.00-4.25% is widely expected
  (~95% priced per CME FedWatch, cited by Kiplinger 7 Dec 2026);
  FXStreet/Chase note the dot plot is the swing factor for a
  further January hike. Mechanism: a hike plus dots keeping
  January tightening alive tightens dollar liquidity against a
  leveraged, capitulation-bounced BTC (weekend low near 40,800,
  spot ETF outflows ~$1.8B the prior week per Farside via
  Blockhead, 8 Dec 2026).

Candidates weighed:
1. SHORT to $44,800, invalid above $48,800 (chosen): target is
   ~6% under spot, inside the week's demonstrated range; the
   invalidation sits just above the verified 24h high
   (48,766.96), so it is exact and checkable.
2. LONG relief to $49,500, invalid below $46,000: the hike is
   priced and BTC bounced hard off 40,800, but the rally was
   already rejected at 48,750-48,766 and ETF demand was still
   leaving; a relief call fights the catalyst's mechanism.
3. DEEP SHORT to $42,500: overextends past the bounce structure
   and the first ETF inflow since 2 Dec; reads as chasing.
4. RANGE call near $47,000: hedged, no committed path -- loses
   on the commitment criterion by construction.

Revision note: first draft said "Invalid above $48,800" and used
"Dec. 9 ... 2 p.m. ET"; revised to "The call is invalid above
$48,800" and "December 9 ... 2pm ET" so the two-sentence shape,
catalyst, and invalidation are unambiguous on a single reading.
Character count re-verified after the edit (253 -> 254).
"""

import os
import sys

ENTRY = (
    "BTC falls to $44,800 tomorrow as the December 9 FOMC decision "
    "at 2pm ET delivers its expected 25bp hike to 4.00-4.25% with a "
    "dot plot that keeps a January hike alive, tightening dollar "
    "liquidity against leveraged longs. The call is invalid above "
    "$48,800."
)

GATE_MIN = 1
GATE_MAX = 400


def output_dir() -> str:
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> int:
    text = ENTRY
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        print(f"gate fail: {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: whitespace only", file=sys.stderr)
        return 1
    if "\n" in text:
        print("gate fail: not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)  # no trailing newline

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        print("verify fail: read-back mismatch", file=sys.stderr)
        return 1

    print(
        f"Wrote {path}: {len(text)} characters "
        f"({len(text.encode('utf-8'))} bytes)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
