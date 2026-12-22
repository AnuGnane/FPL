# The calibration floor: design

**Status:** gate written 2026-12-22, before any arm ran (commit `b7409546`).
Both halves passed the same day; shipped on. Outcome in §5.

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

## 5. Outcome (2026-12-22): both halves pass, ships on

**Correction to §3.** `run_backtest` refits every fourth gameweek
(`retrain_every=4`), not every week. The head half read all 34 weekly fits;
the replays used the nine at GW5, 9, 13, ... 37, in both arms alike.

**Lever check: held.** The corrections differ in 28 of 34 weeks, and in eight
of the nine fits the replays used.

**Head half: pass.** `main` left forwards out in 17 weeks, GW5 to GW21, which
hold 329 sixty-minute forwards.

| Arm | Mean bias (actual − predicted) | RMSE |
|---|---|---|
| `main`, floor 200 | +0.954 | 3.643 |
| `branch`, floor 100 | +0.464 | 3.576 |

The correction removes about half the shortfall, not all of it.

**Replay half: pass, as no harm.** It is not evidence of a gain: the mean is
smaller than one standard error.

| Arm | Seeds 01 to 05 | Mean | Spread | Hits |
|---|---|---|---|---|
| `main` | 1821, 1914, 1820, 1850, 1820 | 1845.0 | 94 | 18, 15, 18, 18, 18 |
| `branch` | 1887, 1899, 1850, 1881, 1791 | 1861.6 | 108 | 12, 15, 14, 18, 20 |
| paired | +66, −15, +30, +31, −29 | +16.6 | SE 17.2 | |

The ungated `raw` pair, one draw each: 1844 against 1888.

**The pinned set.** Code at `4820882d` plus this branch, `run_backtest(season=
"2025-26", start_gw=5, horizon=3)`, data as refreshed on 2026-12-22. Both arms
ran under this machine's `config.local.toml`, whose `max_hits` is 15 (no cap),
so the totals do not compare with v20a's, which ran at 2.

Raw lines:

```
CAL_FLOOR_HEAD {'weeks_differ': [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 32, 33, 35, 36, 37, 38], 'weeks_forwards_dropped': [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], 'n': 329, 'main': {'bias': 0.954, 'rmse': 3.643}, 'branch': {'bias': 0.464, 'rmse': 3.576}, 'pass': True}
V7B_ARM_DONE cal-floor-branch-s20260901 {"total": 1887, "hits": 12, "transfers": 62, "gated_weeks": 33, "held_weeks": 7, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "13": "wildcard", "18": "freehit", "19": "3xc", "29": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 109, "bboost": 173, "freehit": 95, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-branch-s20260901", "seed_base": 20260901, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-branch-s20260902 {"total": 1899, "hits": 15, "transfers": 65, "gated_weeks": 33, "held_weeks": 4, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "13": "wildcard", "18": "freehit", "19": "3xc", "33": "freehit", "34": "wildcard", "35": "bboost", "38": "3xc"}, "chip_points": {"3xc": 102, "bboost": 133, "freehit": 118, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-branch-s20260902", "seed_base": 20260902, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-branch-s20260903 {"total": 1850, "hits": 14, "transfers": 63, "gated_weeks": 33, "held_weeks": 3, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "29": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 124, "bboost": 177, "freehit": 95, "wildcard": 81}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-branch-s20260903", "seed_base": 20260903, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-branch-s20260904 {"total": 1881, "hits": 18, "transfers": 67, "gated_weeks": 33, "held_weeks": 8, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "13": "wildcard", "18": "freehit", "19": "3xc", "29": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 113, "bboost": 182, "freehit": 95, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-branch-s20260904", "seed_base": 20260904, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-branch-s20260905 {"total": 1791, "hits": 20, "transfers": 71, "gated_weeks": 33, "held_weeks": 9, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "18": "wildcard", "19": "3xc", "24": "wildcard", "29": "freehit", "30": "bboost", "36": "3xc"}, "chip_points": {"3xc": 126, "bboost": 151, "freehit": 69, "wildcard": 94}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-branch-s20260905", "seed_base": 20260905, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-branch-raw {"total": 1888, "hits": 16, "transfers": 69, "gated_weeks": 0, "held_weeks": 0, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "13": "wildcard", "18": "freehit", "19": "3xc", "31": "freehit", "33": "bboost", "36": "3xc", "38": "wildcard"}, "chip_points": {"3xc": 114, "bboost": 155, "freehit": 88, "wildcard": 100}, "composite_floor": null, "config": {"arm": "raw", "tag": "cal-floor-branch-raw", "seed_base": 20260827, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-s20260901 {"total": 1821, "hits": 18, "transfers": 67, "gated_weeks": 33, "held_weeks": 5, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "24": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 116, "bboost": 158, "freehit": 91, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-main-s20260901", "seed_base": 20260901, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-s20260902 {"total": 1914, "hits": 15, "transfers": 66, "gated_weeks": 33, "held_weeks": 7, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "29": "freehit", "33": "bboost", "34": "wildcard", "36": "3xc"}, "chip_points": {"3xc": 116, "bboost": 176, "freehit": 95, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-main-s20260902", "seed_base": 20260902, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-s20260903 {"total": 1820, "hits": 18, "transfers": 67, "gated_weeks": 33, "held_weeks": 5, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "24": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 116, "bboost": 158, "freehit": 91, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-main-s20260903", "seed_base": 20260903, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-s20260904 {"total": 1850, "hits": 18, "transfers": 67, "gated_weeks": 33, "held_weeks": 6, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "24": "freehit", "33": "bboost", "36": "3xc", "38": "wildcard"}, "chip_points": {"3xc": 142, "bboost": 152, "freehit": 91, "wildcard": 85}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-main-s20260904", "seed_base": 20260904, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-s20260905 {"total": 1820, "hits": 18, "transfers": 67, "gated_weeks": 33, "held_weeks": 5, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "24": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 116, "bboost": 161, "freehit": 91, "wildcard": 96}, "composite_floor": null, "config": {"arm": "heur", "tag": "cal-floor-main-s20260905", "seed_base": 20260905, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
V7B_ARM_DONE cal-floor-main-raw {"total": 1844, "hits": 15, "transfers": 65, "gated_weeks": 0, "held_weeks": 0, "steps_taken": 0, "steps_refused": 0, "caps": {"max_hits": 15, "max_transfers": 15}, "chips_played": {"6": "bboost", "9": "wildcard", "18": "freehit", "19": "3xc", "29": "freehit", "33": "bboost", "34": "wildcard", "38": "3xc"}, "chip_points": {"3xc": 121, "bboost": 164, "freehit": 95, "wildcard": 81}, "composite_floor": null, "config": {"arm": "raw", "tag": "cal-floor-main-raw", "seed_base": 20260827, "n": 40, "chips": true, "priors": "current", "minutes": "current", "frame": "current", "noise_asset": null, "hit_bar": 0.6, "ladder_draws": 2000}}
```
