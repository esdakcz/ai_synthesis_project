"""Run a non-destructive preflight for the synthesis project models."""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


MODELS = {
    "aizynthfinder": "aizynthfinder",
    "synthex": "synthex",
    "askcos": "askcos",
    "parrot": "parrot",
    "rxn_yields": "rxn_yields",
    "drfp": "drfp",
}


def probe_import(module: str) -> dict[str, object]:
    spec = importlib.util.find_spec(module)
    return {"module": module, "importable": spec is not None}


def probe_cli(command: str) -> dict[str, object]:
    path = shutil.which(command)
    if not path:
        return {"command": command, "found": False, "help_exit_code": None}
    try:
        result = subprocess.run(
            [path, "--help"], capture_output=True, text=True, timeout=20, check=False
        )
        return {"command": command, "found": True, "help_exit_code": result.returncode}
    except (OSError, subprocess.SubprocessError) as exc:
        return {"command": command, "found": True, "help_exit_code": None, "error": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("results/propranolol/raw/model_preflight.json"))
    args = parser.parse_args()

    output = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version,
        "platform": platform.platform(),
        "models": {name: probe_import(module) for name, module in MODELS.items()},
        "cli": {
            "aizynthcli": probe_cli("aizynthcli"),
            "synthex": probe_cli("synthex"),
        },
        "policy": {
            "drfp_is_not_a_yield_model": True,
            "failed_models_are_not_replaced_with_fabricated_results": True,
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
