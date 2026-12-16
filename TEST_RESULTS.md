# Test results

Kit: u-kestrel-forge-free-solana-hourly-51dd9972-kit (dev dataset
solana-bars-1h-01-dev, 136 bars x 7 symbols). Grade-local with
`--driver process`, Python 3.13 first on PATH.

## Chosen entry (main.py)
- status finished, two executions, L1 regrade reproduced byte for byte
- net PnL +851.035204 USDC (return 8.51%), 90% interval +296.17..+1441.15
- 34 trades, 7 symbols, win rate 0.842, max drawdown 3.89%, 0 rejected
- fees $81.32; at 2x fees net PnL +$769.26
- guardrails met (trades >= 8, drawdown <= 25%)

## House buy-and-hold baseline, same window
- net PnL -869.338396 USDC, 7 trades, max drawdown 10.92%

## Dev leaderboard context (fetched 2026-12-16 ~00:10 UTC, 580 entries)
- rank 1 +$762.82, rank 10 (paid cutoff) +$578.87, median -$259.79
- chosen entry dev PnL is $272.17 above the paid cutoff, $88.21 above rank 1
- final window is a fresh 72h after the 2026-12-17T00:00Z deadline, so
  dev rank is not the final rank; rolling cold-start 72h windows inside
  dev data: median +$82, range -$129..+$744, beats buy-and-hold 8/9

## Local checks
- simulator (house fill model) buy-and-hold -$869.34 = grade-local exact
- `python3 -P -s main.py` speaks bars-replay/v1 hello/batch/done cleanly
  through grade-local's two executions, deterministic byte-identical
