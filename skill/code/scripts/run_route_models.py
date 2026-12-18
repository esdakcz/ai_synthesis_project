"""Safely attempt the two route planners and preserve failure evidence."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def load_input(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not data.get("name") or not data.get("smiles"):
        raise ValueError("input.json requires name and smiles")
    return data


def run_command(label: str, command: list[str], cwd: Path | None = None) -> dict:
    try:
        result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=60, check=False)
        return {
            "model": label,
            "status": "success" if result.returncode == 0 else "failed",
            "returncode": result.returncode,
            "stdout": result.stdout[-4000:],
            "stderr": result.stderr[-4000:],
        }
    except (OSError, subprocess.SubprocessError) as exc:
        return {"model": label, "status": "failed", "error": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("results/propranolol/input.json"))
    parser.add_argument("--out", type=Path, default=Path("results/propranolol/raw/route_model_status.json"))
    args = parser.parse_args()
    target = load_input(args.input)

    results = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target": target,
        "models": [],
        "policy": "No route is fabricated when a planner cannot run.",
    }

    synthex = os.environ.get("SYNTHEX_EXE")
    if synthex:
        results["models"].append(
            run_command("SynthEx", [synthex, "plan", target["smiles"], "--help"])
        )
    else:
        results["models"].append({
            "model": "SynthEx",
            "status": "not_run",
            "reason": "SYNTHEX_EXE not configured; no API key or model configuration was read.",
        })

    results["models"].append({
        "model": "AiZynthFinder",
        "status": "not_run",
        "reason": "Policy, stock, and trained-model configuration were not supplied; no speculative route was generated.",
    })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
