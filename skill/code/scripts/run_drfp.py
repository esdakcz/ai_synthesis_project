"""Generate DRFP fingerprints for the selected route without interpreting them as yield."""
import json
from pathlib import Path
from drfp import DrfpEncoder

root = Path(__file__).resolve().parents[1]
result = root / "results" / "propranolol"
raw = json.loads((result / "route_reactions.json").read_text(encoding="utf-8"))
reactions = [step["mapped_reaction_smiles"] for step in raw["steps"]]
encoded = DrfpEncoder.encode(reactions, n_folded_length=2048)
out = {
    "model": "DRFP",
    "status": "success",
    "route_file": "route_reactions.json",
    "fingerprint_length": 2048,
    "steps": [
        {
            "step": step["step"],
            "reaction_smiles": rxn,
            "fingerprint_bits": list(map(int, fp)),
            "number_of_active_bits": int(sum(fp)),
            "applicable_as_yield_prediction": False,
            "interpretation": "Fingerprint only; no validated yield regression model was applied."
        }
        for step, rxn, fp in zip(raw["steps"], reactions, encoded)
    ]
}
(result / "raw" / "drfp_route_fingerprints.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(result / "raw" / "drfp_route_fingerprints.json")
