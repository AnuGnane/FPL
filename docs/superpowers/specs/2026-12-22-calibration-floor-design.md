# The calibration floor: design

**Status:** gate written 2026-12-22, before any arm ran. Outcome in §5.

## 1. The defect

`CalibrationModel.fit` leaves a position out when the ten-gameweek holdout has
fewer than `MIN_ROWS = 200` sixty-minute rows for it. Left out means a
correction of zero, not a cautious one. The other positions keep theirs, about
+0.9 points for a nailed starter, so the left-out position drops down every
ranking that compares across positions, the captain's first.

Two positions sit on the line rather than above it. Twenty clubs start one
goalkeeper each, so ten gameweeks hold at most about 200 of them, and forwards
have run at 179 to 220 this season. Counted over every ten-gameweek window of
the training frame, forwards were under 200 in 45% of windows in 2024-25, 53%
in 2025-26 and 56% in 2026-27. v19g closed the goalkeepers' gap "by accrual";
it reopened.

On 2026-12-22 the retrain for GW17 found 179 forward rows. Their mean residual
was +2.00 (standard error 0.29), the largest of the four, and it was dropped.
Haaland was served at 5.56 and Gabriel, a defender, was advised as captain.

## 2. The change

`MIN_ROWS` goes from 200 to 100. A hundred rows is about half of what a
forward or goalkeeper group holds in a normal window, so neither is left out
by the count drifting, and a group that thin still means something is wrong
with the frame. The residual's standard deviation is about 3.9 points, so the
standard error at 100 rows is about 0.4, against a correction near 1.

## 3. The arms

`main` is a floor of 200 and `branch` a floor of 100. Everything else is held
equal: each gameweek's component models are fitted once and both arms read the
same pickles, with only `models["calibration"]` differing
(`scripts/cal_floor.py`). Season 2025-26, GW5 to GW38, a refit every week.

## 4. The gate, pre-registered

**Lever check.** The arms' corrections must differ in at least five weeks, or
the run is no reading (CONVENTIONS §10).

**Head half.** Sixty-minute forwards, predicted out of sample, in the weeks
where `main` leaves forwards out. The branch passes when both hold:

- the absolute mean bias is lower than `main`'s, and
- the RMSE is no higher than `main`'s.

RMSE and not MAE: the solver maximises expected points, which squared error
scores, and points are right-skewed, so MAE rewards a prediction below the mean.

**Replay half.** `--arm heur`, chips on, n = 40, K = 5 paired seed bases
(20260901 to 20260905), plus one `--arm raw` pair as the ungated line. The
branch fails when its paired mean is below zero **and** at least four of the
five seeds are negative. This is a no-harm test, because `main` already serves
the correction in about half of all weeks; the branch only stops it switching
off.

**Verdict.** Both halves pass: ships on. Either fails: `MIN_ROWS` stays 200
and the result is recorded here.
