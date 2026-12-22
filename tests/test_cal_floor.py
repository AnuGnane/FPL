"""The calibration floor's measurement script (``scripts/cal_floor.py``).

The two arms must differ in the floor and nothing else, and the head verdict
must be the rule the spec wrote down before the run.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import cal_floor

from gaffer.models import calibrate


def _holdout(forwards):
    rng = np.random.default_rng(3)
    pos = pd.Series(["MID"] * 800 + ["FWD"] * forwards)
    ep = pd.Series(rng.uniform(1, 6, len(pos)))
    return ep, ep + rng.normal(1.0, 0.5, len(pos)), pos


def test_the_arms_differ_only_in_the_position_between_the_two_floors():
    seen = cal_floor.corrections(*_holdout(forwards=179))
    assert "FWD" not in seen["main"]
    assert "FWD" in seen["branch"]
    assert seen["main"]["MID"] == seen["branch"]["MID"]
    assert seen["rows"] == {"MID": 800, "FWD": 179}


def test_reading_both_arms_puts_the_shipped_floor_back():
    shipped = calibrate.MIN_ROWS
    cal_floor.corrections(*_holdout(forwards=179))
    assert shipped == calibrate.MIN_ROWS


def test_the_head_half_passes_on_less_bias_at_no_more_error():
    actual = [2.0, 6.0]
    got = cal_floor.head_reading(pd.DataFrame(
        {"actual": actual, "ep_main": [3.0, 3.0], "ep_branch": [4.0, 4.0]}))
    assert got["main"]["bias"] == 1.0
    assert got["branch"]["bias"] == 0.0
    assert got["pass"]


def test_the_head_half_fails_when_the_correction_overshoots():
    got = cal_floor.head_reading(pd.DataFrame(
        {"actual": [3.0, 3.0], "ep_main": [2.5, 2.5], "ep_branch": [4.0, 4.0]}))
    assert not got["pass"]
