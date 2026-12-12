from collections import Counter
from pathlib import Path
from types import SimpleNamespace
import runpy

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
u = SimpleNamespace(**runpy.run_path(str(ROOT / "src/utils.py")))
raw = yaml.safe_load((ROOT / "config/config.yaml").read_text(encoding="utf8"))
settings = SimpleNamespace(**raw["task"])


def test_schedule():
    plan = u.generate_trial_specs(settings, 121)
    assert plan == u.generate_trial_specs(settings, 121)
    assert plan != u.generate_trial_specs(settings, 122)
    assert Counter(r.condition_id for r in plan) == dict.fromkeys(u.CONDITIONS, 10)
    assert sorted(Counter(r.layout_id for r in plan).values()) == [10] * 4
    conflict = [r for r in plan if r.condition_id == "conflict"]
    assert Counter(r.conflict_rotation_deg for r in conflict) == {-15: 5, 15: 5}
    assert len({(r.layout_id, r.conflict_rotation_deg) for r in conflict}) == 8


def test_profiles():
    u.validate_protocol(raw, "human")
    for f in (ROOT / "config").glob("config_*.yaml"):
        profile = yaml.safe_load(f.read_text(encoding="utf8"))
        u.validate_protocol(profile, "qa" if "qa" in profile else "sim")
        with pytest.raises(ValueError):
            u.validate_protocol(profile, "human")


def test_cells():
    for c in range(14):
        for r in range(18):
            cell = u.grid_cell_id(c, r)
            assert u.nearest_cell_id(u.decode_cell_id(cell, settings), settings) == cell
    for bad in ["cell_c14_r00", "cell_c00_r18", "other_c01_r01"]:
        with pytest.raises(ValueError):
            u.decode_cell_id(bad, settings)


def test_missing():
    rows = [dict(endpoint_error_m=2, heading_error_deg=-10), dict(endpoint_error_m=None, timed_out=True),
            dict(endpoint_error_m=float("nan")), dict(endpoint_error_m=0, outbound_timeouts=1)]
    summary = u.summarize_trials(rows)
    assert summary["valid_endpoints"] == 1
    assert summary["mean_endpoint_error_m"] == 2
    assert summary["mean_absolute_heading_error_deg"] == 10
