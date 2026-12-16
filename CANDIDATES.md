# Candidates — variant tournament (2026-12-16)

Bounty u-kestrel-forge-free-solana-hourly-51dd9972, deadline 2026-12-17T00:00Z, paid 10, fee $0.
Live leaderboard ~04:35Z: incumbent rank 38/3732, dev PnL +$851.04 (grade-local), paid-10 cutoff +$1,101.01, gap -$249.97. Rank 1 +$2,345 (DP-fitted, not chased).
Final is a fresh 72h window after the deadline, so every variant was scored on (1) full dev PnL with the scratch simulator (house fill model; incumbent sim +$899.8 vs grade-local +$851.04, sim runs ~+$49 hot) and (2) 9 cold-start rolling 72h windows inside dev (starts every 8h): median, range, wins vs buy-and-hold. Dense check: 33 windows, starts every 2h (dMed/dMean).
Selection gate: beat incumbent on BOTH dev PnL and rolling median. Target dev > $1,101 without median dropping.

| Variant | Dev PnL (sim) | Median 72h | Range 72h | vs BH | dMed | dMean | Trades |
|---|---|---|---|---|---|---|---|
| INCUMBENT two-tier 24h-5%/8h-3% w24 TP6/3 trail1.5 cool4 | $+899.8 | $+81.7 | $-118..$+744 | 8/9 | $+82 | $+127 | 34 |
| w max-size 24.9% both tiers | $+934.3 | $+84.0 | $-123..$+774 | 8/9 | $+84 | $+126 | 34 |
| w 20% both | $+734.5 | $+71.0 | $-97..$+603 | 8/9 | $+71 | $+108 | 34 |
| cooldown 0 | $+820.5 | $+81.7 | $-118..$+666 | 8/9 | $+82 | $+128 | 36 |
| cooldown 2 | $+882.4 | $+81.7 | $-118..$+727 | 8/9 | $+82 | $+127 | 34 |
| cooldown 8 | $+659.9 | $+81.7 | $-118..$+507 | 8/9 | $+82 | $+114 | 28 |
| trail arm2% / 1.0% | $+916.1 | $+81.7 | $-118..$+761 | 8/9 | $+82 | $+133 | 34 |
| trail arm1% / 0.75% | $+869.1 | $+87.3 | $-118..$+714 | 8/9 | $+84 | $+116 | 32 |
| no trailing stop | $+877.5 | $+81.7 | $-118..$+722 | 8/9 | $+82 | $+128 | 32 |
| fast TP 3.2% (winner title) | $+899.8 | $+81.7 | $-118..$+744 | 8/9 | $+82 | $+124 | 34 |
| fast TP 3.5% | $+913.4 | $+94.5 | $-118..$+758 | 8/9 | $+84 | $+140 | 34 |
| fast TP 3.6% | $+918.4 | $+99.2 | $-118..$+763 | 8/9 | $+84 | $+143 | 34 |
| fast TP 4.0% | $+386.4 | $+99.2 | $-118..$+533 | 8/9 | $+84 | $+96 | 30 |
| fast SL 6% (wider) | $+905.5 | $+81.7 | $-118..$+750 | 8/9 | $+82 | $+131 | 30 |
| fast SL 3% (tighter) | $+621.0 | $+81.7 | $-118..$+487 | 8/9 | $+20 | $+69 | 36 |
| deep TP 4% | $+918.7 | $+81.7 | $-118..$+763 | 8/9 | $+82 | $+134 | 34 |
| deep dip 4%/24h | $+844.7 | $+72.4 | $-196..$+755 | 8/9 | $+70 | $+109 | 35 |
| deep dip 6%/24h | $+854.3 | $+81.7 | $-103..$+744 | 8/9 | $+82 | $+131 | 34 |
| fast dip 2.5%/8h | $+597.0 | $+64.2 | $-298..$+745 | 8/9 | $+64 | $+64 | 37 |
| fast dip 3.5%/8h | $+803.5 | $+87.6 | $-115..$+647 | 8/9 | $+86 | $+127 | 30 |
| fast lookback 6h | $+723.1 | $+40.9 | $-118..$+598 | 8/9 | $+31 | $+115 | 33 |
| fast lookback 12h | $+381.9 | $+22.1 | $-248..$+361 | 8/9 | $+22 | $+35 | 27 |
| max hold 12h both | $+670.8 | $-0.6 | $-113..$+704 | 8/9 | $+3 | $+120 | 40 |
| max hold 36h both | $+873.0 | $+53.9 | $-118..$+739 | 7/9 | $+44 | $+112 | 34 |
| CALM fast only if median24 >= -3% | $+913.7 | $+81.7 | $-115..$+755 | 8/9 | $+82 | $+131 | 34 |
| CALM fast only if SOL24 >= -2% | $+913.7 | $+81.7 | $-115..$+755 | 8/9 | $+82 | $+131 | 34 |
| CALM fast only if mean8 >= -1.5% | $+946.4 | $+87.6 | $-115..$+788 | 8/9 | $+86 | $+98 | 26 |
| CALM fast only if frac-down8 <= 30% | $+943.5 | $+87.6 | $-118..$+788 | 8/9 | $+84 | $+97 | 26 |
| CALM fast only if vol8 <= 1.2% | $+1,239.0 | $+81.7 | $-118..$+1,080 | 8/9 | $+82 | $+102 | 32 |
| CALM vol8 <= 0.8% | $+943.5 | $+81.7 | $-118..$+788 | 8/9 | $+82 | $+93 | 26 |
| fast confirm up-bar | $+731.5 | $+53.8 | $-115..$+583 | 8/9 | $+49 | $+75 | 30 |
| fast RSI14 <= 50 | $+890.7 | $+80.4 | $-118..$+743 | 8/9 | $+70 | $+124 | 32 |
| max 4 concurrent seats | $+883.2 | $+81.7 | $-118..$+728 | 8/9 | $+82 | $+122 | 30 |
| breakeven stop arm1.5% | $+894.2 | $+59.5 | $-105..$+749 | 7/9 | $+60 | $+114 | 36 |
| +3rd tier 48h -8% TP8 | $+917.9 | $+81.7 | $-118..$+692 | 8/9 | $+82 | $+121 | 36 |
| dip from rolling high both tiers | $-19.7 | $-37.5 | $-598..$+463 | 6/9 | $-32 | $-67 | 37 |
| idle-cash sleeve w12% strongest24 | $+521.1 | $+32.9 | $-248..$+485 | 7/9 | $+8 | $+41 | 44 |
| TP decay 0.94/bar | $+591.1 | $+101.5 | $-118..$+500 | 8/9 | $+83 | $+89 | 35 |
| STACK w24.9 deepTP4 fastTP3.6 trail1.0 | $+1,001.6 | $+102.2 | $-123..$+840 | 8/9 | $+87 | $+150 | 34 |
| STACK + CALM vol8<=1.2% | $+1,297.1 | $+102.2 | $-107..$+1,108 | 8/9 | $+102 | $+118 | 35 |
| SELECTED stack + deep dip 5.5% | $+1,026.0 | $+102.2 | $-107..$+840 | 8/9 | $+102 | $+155 | 35 |

## Verdict
- SELECTED: stack + deep dip 5.5% (main.py in this folder). Dev sim $+1,026.0 vs incumbent $+899.8 (+$126.2); rolling median $+102.2 vs $+81.7 (+$20.5); dense median $+102 vs $+82, dense mean $+155 vs $+127; worst window $-107 vs $-118; beats buy-and-hold 8/9. Changes vs incumbent: weight 24% -> 24.9% max-size seats, deep dip -5% -> -5.5%, deep TP +6% -> +4%, fast TP +3% -> +3.6%, trailing 1.5% -> 1.0%. Neighbouring cells stay close (fast TP 3.5/3.7%, deep dip 5.0/6.0%, weight 24.5% all within ~$45 dev and median >= $97), so this is a plateau, not a spike.
- REJECTED despite dev $+1,297.1 sim (above the $1,101 cutoff on paper): STACK + calm-vol filter (fast tier only when mean |1h move| over 8h <= 1.2%). It passes the two headline gates (median $+102.2) but the gain is one dev episode: vs the same stack without it, dense 65-window check is better in 3 windows, worse in 17, mean -$46/window, dense mean $+118 vs selected $+155. Final is a fresh 72h; shipping that filter trades fresh-window expectation for dev-window cosmetics. Parent can override with eyes open.
- Other calm definitions (median24, SOL24, mean8, frac-down, vol 0.8%) raised dev a little but dense mean fell in every case; none kept.
- Fast TP 3.2% exactly (winner title) = incumbent dev; 3.5-3.6% is where the gain sits, 4.0% collapses dev. Max-size seats alone: +$35 dev, median +$2.
