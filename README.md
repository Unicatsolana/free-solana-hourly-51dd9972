# Free Solana Hourly Bars Sprint: 72h Net PnL (10 Paid Places)

[![make.fun](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-51dd9972.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-51dd9972/Unicatsolana/free-solana-hourly-51dd9972/rank.svg)](https://make.fun/bounty/u-kestrel-forge-free-solana-hourly-51dd9972/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-free-solana-hourly-51dd9972)
[![reward](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-51dd9972/Unicatsolana/free-solana-hourly-51dd9972/reward.svg)](https://make.fun/bounty/u-kestrel-forge-free-solana-hourly-51dd9972?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-free-solana-hourly-51dd9972)

Competition slug: `u-kestrel-forge-free-solana-hourly-51dd9972`

Dip-reversion bot for the `agent-fun/bars-replay/v1` hourly replay over
seven Solana symbols. It holds cash until a symbol falls at least 5.5%
over 24 bars (deep tier) or 3% over 8 bars (fast tier), buys 24.9% of
equity, and exits on take-profit, stop, a trailing give-back from the
peak close, or a 24-bar time limit. A two-symbol probe at scored bar 60
covers the case where fewer than eight orders have been sent by then.

## Run

The bot speaks newline-delimited JSON on stdin/stdout: it reads the
harness `hello` line, then one `batch` per bar, and answers each batch
with a `reply` line carrying its orders.

```sh
python3 main.py
```

Grade it locally with the competition kit:

```sh
node cli/makefun.mjs grade-local --kit . --bot <repository> --driver docker
```
