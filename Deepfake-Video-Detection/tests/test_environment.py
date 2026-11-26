"""Phase 1 tests: folder structure and configuration."""
from pathlib import Path

import pytest

from utils.config import PROJECT_ROOT, load_config

REQUIRED = ["application", "preprocessing", "models/saved", "training", "utils",
            "dataset/real", "dataset/fake", "outputs/graphs", "outputs/reports"]


@pytest.mark.parametrize("rel", REQUIRED)
def test_directories_exist(rel):
    assert (PROJECT_ROOT / rel).is_dir()


def test_default_config_loads():
    cfg = load_config()
    assert cfg["face_detection"]["image_size"] == 224
    assert cfg["model"]["label_map"] == {"real": 0, "fake": 1}
    assert Path(cfg["paths"]["model_path"]).name == "deepfake_cnn_lstm.keras"


def test_dev_profile_overrides_but_keeps_other_values():
    cfg = load_config(profile="dev")
    assert cfg["model"]["sequence_length"] == 10
    assert cfg["model"]["dropout"] == 0.4          # untouched base value
    assert cfg["active_profile"] == "dev"


def test_unknown_profile_raises():
    with pytest.raises(ValueError):
        load_config(profile="nope")


def test_split_ratios_sum_to_one():
    s = load_config()["training"]["split"]
    assert abs(s["train"] + s["val"] + s["test"] - 1.0) < 1e-9
