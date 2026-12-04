# Audit — refresh4 candidate (PREP ONLY, not submitted)

## What this is
Refresh 2's page, re-composed fresh, with only the verified fact
fixes refresh 3 established. Standing entry stays refresh 2
(01a2408d, judge 977,885, DEV 0.977885) until a parent decision.

## Deltas vs refresh 2 (the complete list)
1. FIX — Kyiv panel: headline now "RUSSIAN STRIKE ON KYIV MALL
   KILLS 24"; body "Missiles and drones hit the Oasis mall in
   Obolon after an all-clear; 24 dead, dozens hurt." (Refresh 2
   said "KILLING FOUR".) Verified: refresh-3 audit + two top-10
   rivals (lavenderhawk 991,099) carried the same corrected toll.
2. ADD — Mauritania tile: "224 DEAD OFF MAURITANIA" / "Canaries
   boat capsizes; few of 300+ survive." The day's biggest disaster,
   absent from refresh 2. Same corroboration as above.
3. ADD — Kim Keon Hee tile: "KIM KEON HEE TERM UPHELD" / "Court
   upholds ex-first lady's 5-year term." Absent from refresh 2;
   qpmboly (990,619) carried "Kim Keon Hee 5y upheld".
4. GEOMETRY (forced by 2+3): tile band 6 cols -> 7 cols x 2 rows,
   14 tiles; tile width 158 -> 134 px. Every other band keeps
   refresh-2 geometry exactly; all 61 refresh-2 stories retained,
   63 total, 24 panels, ALSO ON unchanged (39 briefs).
5. RENDER GUARD: tier-3 headlines step down a size until they fit
   two lines. Refresh 2's own code silently clipped the Bitcoin
   headline's third line ("WARNING"); here it fits at size 10.
   Data unchanged.

## Verification done before any submit decision
- Facts: the three deltas cross-checked against refresh-3's audit
  record and the live board's top entries (two independent lines).
  All other stories are refresh 2's verified set, untouched.
- Text fit: programmatic wrap check on every panel — no headline
  or body truncates at its box width (one fix round: Mauritania
  body shortened, Bitcoin headline size-stepped).
- Gate: entry.png 1024x1024, 169,470 B <= 1,048,576, render
  deterministic across two builds, main.py gate + copy verified.
- Scrub: grep (opendata|openbio|toplaunchs|super|jame + Binance
  address) = 0, text and binary.
- owner.json: BVb3 wallet, exactly 57 B.

## Loophole check
None used: single image, code-drawn, no external assets, no copied
artwork, deterministic. The page claims only 3 Dec 2026 stories and
says so in its footer.
