# Candidates (dev window, 136 hourly bars, $10,000 start)

Bar to beat: dev leaderboard rank 10 (paid cutoff) = +$578.87 net PnL;
rank 1 = +$762.82; house buy-and-hold baseline = -$869.34 (grade-local).
Final scoring is a fresh 72h window after entries close, so candidates
were also scored on 9 cold-start rolling 72h windows inside the dev data
(starts every 8h) and on both 68h halves. Simulator replicates the house
fill model (next-open fill, 10 bps fee, 5 bps slippage, pool impact);
its buy-and-hold number matched grade-local to the cent.

| Family | Dev PnL | Median 72h | Min 72h | Trades | Verdict |
|---|---|---|---|---|---|
| Buy-and-hold baseline | -$869 | -$321 | -$686 | 7 | qualification bar |
| Pure trend/momentum (12-24h, EMA gate) | -$115..-$186 | -$2..-$88 | -$242 | 16-24 | loses in this regime |
| Single dip tier 24h -5%, TP6/SL3 | +$897 sim | $0 | -$126 | 20 | strong dev, idle in quiet windows |
| Single dip tier 8h -3%, TP3/SL4.5 | +$818 sim | +$82 | -$99 | 30 | active, weaker dev |
| Two-tier dip (24h -5% + 8h -3%) | +$877 sim | +$82 | -$129 | 32 | combined |
| Two-tier + trend sleeve 12-24% | +$513..+$852 sim | -$56..+$10 | -$265 | 36-50 | trend sleeve costs $50-390, never helps the up window |
| Two-tier + pullback-in-uptrend | +$804..+$843 sim | +$11* | -$282* | 33-34 | costs dev PnL, no rolling gain |
| **Chosen: two-tier + 1.5% trail + 4-bar cooldown** | **+$900 sim / +$851.04 grade-local** | **+$82** | **-$129** | **34** | beats cutoff by $272 on dev |

*with an early probe variant that was dropped; the shipped probe only
fires at bar 60+ when under 8 orders were sent.

Chosen parameters were not the single best cell of any grid: dip
thresholds -5%/24h and -3%/8h sit on plateaus (neighbouring cells score
within ~$30), weights are at the 24% cap because every smaller weight
scored worse in all windows, and exits are round numbers. Rolling 72h
windows: chosen bot beats buy-and-hold in 8 of 9; the exception is the
one strongly rising window (buy-and-hold +$382, bot +$82), which is the
known regime risk if the final 72h rallies hard.
