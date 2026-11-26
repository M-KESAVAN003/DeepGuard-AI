"""Verify Python version, required packages, config loading, and folder structure.

Usage:  python scripts/verify_environment.py
Exit code 0 = everything OK, 1 = something missing/failed.
"""
from __future__ import annotations

import importlib
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# (display name, import name, required?)
PACKAGES = [
    ("tensorflow", "tensorflow", True),
    ("keras", "keras", True),
    ("numpy", "numpy", True),
    ("opencv (cv2)", "cv2", True),
    ("mediapipe", "mediapipe", True),
    ("pillow", "PIL", True),
    ("pandas", "pandas", True),
    ("scikit-learn", "sklearn", True),
    ("PyYAML", "yaml", True),
    ("tqdm", "tqdm", True),
    ("matplotlib", "matplotlib", True),
    ("plotly", "plotly", True),
    ("streamlit", "streamlit", True),
    ("reportlab", "reportlab", True),
    ("pytest", "pytest", True),
]

REQUIRED_DIRS = [
    "application/pages", "preprocessing", "models/saved", "training", "utils", "tests",
    "dataset/real", "dataset/fake", "dataset/processed",
    "outputs/graphs", "outputs/reports", "outputs/training_history", "outputs/history",
]


def check_python() -> bool:
    v = sys.version_info
    ok = (3, 10) <= (v.major, v.minor) <= (3, 12)
    print(f"[{'OK' if ok else 'WARN'}] Python {platform.python_version()} "
          f"(supported: 3.10-3.12, recommended 3.11)")
    return ok


def check_packages() -> bool:
    all_ok = True
    for name, module, required in PACKAGES:
        try:
            mod = importlib.import_module(module)
            print(f"[OK]   {name:<14} {getattr(mod, '__version__', 'n/a')}")
        except Exception as exc:  # noqa: BLE001 - report any import failure
            tag = "MISSING" if required else "optional"
            print(f"[{tag}] {name:<14} -> {type(exc).__name__}: {exc}")
            all_ok &= not required
    return all_ok


def check_compat() -> bool:
    ok = True
    try:
        import numpy as np
        if int(np.__version__.split(".")[0]) >= 2:
            try:
                import tensorflow as tf
                if tuple(int(x) for x in tf.__version__.split(".")[:2]) < (2, 18):
                    print("[WARN] NumPy 2.x with TensorFlow < 2.18 is unsupported. "
                          "Use the versions pinned in requirements.txt.")
                    ok = False
            except ImportError:
                pass
    except ImportError:
        pass
    try:
        import tensorflow as tf
        gpus = tf.config.list_physical_devices("GPU")
        print(f"[INFO] TensorFlow GPUs visible: {len(gpus)} (CPU-only is fully supported)")
    except Exception:  # noqa: BLE001
        pass
    return ok


def check_structure_and_config() -> bool:
    ok = True
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            print(f"[MISSING] directory {d}")
            ok = False
    print(f"[{'OK' if ok else 'FAIL'}] project folder structure")
    try:
        from utils.config import load_config
        for prof in (None, "dev", "full"):
            cfg = load_config(profile=prof)
            print(f"[OK]   config profile={cfg['active_profile']:<8} "
                  f"seq_len={cfg['model']['sequence_length']} "
                  f"max_frames={cfg['frames']['max_frames']}")
    except Exception as exc:  # noqa: BLE001
        print(f"[FAIL] config: {type(exc).__name__}: {exc}")
        ok = False
    return ok


def main() -> int:
    print("=== DeepGuard AI - environment verification ===")
    results = [check_python(), check_packages(), check_compat(), check_structure_and_config()]
    model = ROOT / "models/saved/deepfake_cnn_lstm.keras"
    print(f"[INFO] Model status: {'TRAINED' if model.is_file() else 'NOT TRAINED'}")
    ok = all(results)
    print("RESULT:", "ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
