"""The calibration floor's two arms, measured on one set of fitted models.

Spec: ``docs/superpowers/specs/2026-12-22-calibration-floor-design.md``. The
arms differ only in ``calibrate.MIN_ROWS`` (200 for ``main``, 100 for
``branch``), which touches nothing but ``models["calibration"]``. So each
gameweek is refitted once, both corrections are read off that one fit, and
the replays load the pickles instead of refitting. The seed bases then cost a
solve each rather than a season of refits, and the two sides cannot differ in
anything else.

Three stages, each safe to run as several processes over disjoint work::

    .venv/bin/python scripts/cal_floor.py fit 5 6 7 8
    .venv/bin/python scripts/cal_floor.py head
    .venv/bin/python scripts/cal_floor.py replay branch --arm heur \\
        --tag cal-floor-branch-s20260901 --seed-base 20260901

``fit`` skips a gameweek already on disk. Everything after the arm's name in
``replay`` goes to ``scripts/v7b_replay.py`` untouched.
"""

from __future__ import annotations

import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gaffer.backtest as bt
import gaffer.models.calibrate as calibrate
import gaffer.models.train as tr

SEASON = "2025-26"
START_GW = 5
LAST_GW = 38
FLOORS = {"main": 200, "branch": 100}
CACHE = Path("logs/cal_floor")


def corrections(ep: pd.Series, actual: pd.Series, position: pd.Series,
                fit=calibrate.CalibrationModel.fit) -> dict[str, dict]:
    """Both arms' ``by_pos`` off one holdout, plus its rows per position."""
    out: dict[str, dict] = {"rows": position.value_counts().to_dict()}
    shipped = calibrate.MIN_ROWS
    try:
        for arm, floor in FLOORS.items():
            calibrate.MIN_ROWS = floor
            out[arm] = dict(fit(calibrate.CalibrationModel(), ep, actual,
                                position).by_pos)
    finally:
        calibrate.MIN_ROWS = shipped
    return out


def fit_week(gw: int, season_idx: int) -> None:
    """Refit as the backtest does at ``gw`` and bank the models."""
    path = CACHE / f"gw{gw}.joblib"
    if path.exists():
        return
    seen: dict[str, dict] = {}
    shipped = calibrate.CalibrationModel.fit

    def spy(self, ep, actual, position):
        seen.update(corrections(ep, actual, position, fit=shipped))
        return shipped(self, ep, actual, position)

    calibrate.CalibrationModel.fit = spy
    try:
        df, tg, _ = tr.load_training_frame(max_season_idx=season_idx, max_gw=gw)
        models = tr.train_all(df, tg, save=False)
    finally:
        calibrate.CalibrationModel.fit = shipped
    CACHE.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(f".{gw}.part")
    joblib.dump({"models": models, "seen": seen}, part)
    part.rename(path)
    print("CAL_FLOOR_FIT", gw, seen, flush=True)


def load_week(gw: int, arm: str) -> dict:
    """The banked models for ``gw`` with ``arm``'s correction in place."""
    banked = joblib.load(CACHE / f"gw{gw}.joblib")
    models = banked["models"]
    models["calibration"].by_pos = dict(banked["seen"][arm])
    return models


def replay(arm: str, argv: list[str]) -> None:
    """``v7b_replay.main`` with the weekly refit replaced by the banked one."""
    import v7b_replay

    asked: list[int] = []
    real_frame = bt.load_training_frame

    def frame(max_season_idx=None, max_gw=None, **kw):
        if max_gw is None:  # the season's own rows, read once at the start
            return real_frame(max_season_idx=max_season_idx, **kw)
        asked.append(int(max_gw))
        return None, None, None

    bt.load_training_frame = frame
    bt.train_all = lambda df, tg, save=False: load_week(asked[-1], arm)
    v7b_replay.main(argv)
    print("CAL_FLOOR_REFITS", arm, len(asked), flush=True)


def head_reading(frame: pd.DataFrame) -> dict:
    """Bias and RMSE per arm over ``ep_main``, ``ep_branch`` and ``actual``,
    with the spec's head verdict. RMSE because the solver maximises a mean."""
    out: dict = {"n": len(frame)}
    for arm in FLOORS:
        miss = frame["actual"] - frame[f"ep_{arm}"]
        out[arm] = {"bias": round(float(miss.mean()), 3),
                    "rmse": round(float(np.sqrt((miss ** 2).mean())), 3)}
    out["pass"] = bool(
        abs(out["branch"]["bias"]) < abs(out["main"]["bias"])
        and out["branch"]["rmse"] <= out["main"]["rmse"])
    return out


def head() -> dict:
    """The head half: sixty-minute forwards in the weeks ``main`` drops them."""
    season_idx = bt.load_config().train_seasons.index(SEASON)
    full, _, _ = tr.load_training_frame()
    season = full[full["season_idx"] == season_idx]
    scoring = bt.scoring_table(bt.load_bootstrap_sample())
    kept, thin, differ = [], [], []
    for gw in range(START_GW, LAST_GW + 1):
        seen = joblib.load(CACHE / f"gw{gw}.joblib")["seen"]
        if seen["main"] != seen["branch"]:
            differ.append(gw)
        if "FWD" in seen["main"]:
            continue
        thin.append(gw)
        rows = season[season["gw"] == gw].reset_index(drop=True)
        part = pd.DataFrame({"gw": gw, "actual": rows["total_points"]})
        for arm in FLOORS:
            models = load_week(gw, arm)
            raw = bt.assemble_ep(bt.predict_components_simple(models, rows),
                                 scoring)
            part[f"ep_{arm}"] = bt.apply_calibration(
                raw, models["calibration"])["ep"].to_numpy()
        kept.append(part[((rows["position"] == "FWD")
                          & (rows["minutes"] >= tr.CALIBRATION_MIN_MINUTES))])
    out = {"weeks_differ": differ, "weeks_forwards_dropped": thin,
           **head_reading(pd.concat(kept))}
    print("CAL_FLOOR_HEAD", out, flush=True)
    return out


def main(argv: list[str]) -> None:
    """Run one stage; see the module docstring."""
    stage, rest = argv[0], argv[1:]
    if stage == "fit":
        season_idx = bt.load_config().train_seasons.index(SEASON)
        for gw in rest:
            fit_week(int(gw), season_idx)
    elif stage == "head":
        head()
    elif stage == "replay":
        replay(rest[0], rest[1:])
    else:
        raise SystemExit(f"unknown stage {stage!r}: fit, head or replay")


if __name__ == "__main__":
    main(sys.argv[1:])
