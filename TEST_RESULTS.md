# Test results — selected variant (not submitted)

Entry: main.py in this folder. Two-tier dip-reversion, max-size 24.9% seats:
deep -5.5%/24h TP+4% SL-3%; fast -3%/8h TP+3.6% SL-4.5%; max hold 24h;
trailing arm +2% / trail 1.0%; cooldown 4 bars; min-trades probe unchanged.

## Numbers (scratch simulator, house fill model)
- Dev PnL (136 bars, sim): $+1,026.00, 35 trades
- Incumbent same sim: $+899.76 (grade-local +$851.04, sim ~+$49 hot)
- Estimated grade-local dev: ~$+977 (applying the incumbent sim-to-grade offset; not measured, no grade-local run in this task)
- Gap to live paid-10 cutoff +$1,101.01: $-75 on sim, ~$-124 estimated grade-local. Target dev > $1,101 NOT reached by the selected variant; the only variant above it was the calm-vol stack ($+1,297 sim), rejected for fresh-window reasons in CANDIDATES.md.
- Rolling 72h cold-start (9 windows): median $+102.2 (incumbent $+81.7), range $-107..$+840, beats buy-and-hold 8/9
- Rolling windows: $+840, $+467, $+496, $+102, $+2, $-4, $-23, $-107, $+165
- Dense rolling (33 windows, 2h starts): median $+102, mean $+155 (incumbent median $+82, mean $+127)

## Prediction
- Dev leaderboard terms: estimated ~$977 sits between incumbent $851 (rank 38) and cutoff $1,101 (rank 10); predicted dev rank roughly 15-25, still outside paid on dev alone.
- Final is a fresh 72h: predicted PnL median ~$+102, mean ~$+155, range $-107..$+840 from rolling windows. That is +$20 median / +$28 dense-mean over incumbent, but a paid-10 finish still needs a final window in the top part of that range (roughly the best 2-3 of 9 rolling windows) unless the fresh-window cutoff lands far below the dev cutoff. Honest call: better entry, not yet a favourite.

## Checks
- main.py syntax ok; speaks bars-replay/v1 hello/batch/done on a synthetic smoke test (empty orders on bar 0).
- Weight 24.9% is under the 25% house cap; buy() also caps at 98% of cash.
- NOT submitted, no repo created, state.json untouched, no credentials read.
