# Candidates

Selected from a tournament of 41 variants of the two-tier dip-reversion
strategy (deep 24-bar and fast 8-bar triggers, trailing exit, 4-bar
cooldown, bar-60 min-trades probe). The winning variant is the one in
`main.py`; its parameters were locked from the tournament and not
retuned afterwards.

| Measure | This variant (e2) | Incumbent |
| --- | ---: | ---: |
| Grade-local net PnL | +$928.21 | +$851.04 |
| Rolling median net PnL | +$102 | +$82 |

Paid cutoff reference: $1,101. Gap to cutoff: -$173. The variant beats
the incumbent on both the dev window and the rolling median, but it is
still $173 short of the cutoff number, so it is not yet a paid-place
entry on those figures.
