"""Record the ten seeded initial measurements for P3."""

import csv
import json
import math
import random
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    charter_path = Path(sys.argv[1]) if len(sys.argv) == 2 else root / "campaigns" / "charter.json"
    charter = json.loads(charter_path.read_text(encoding="utf-8"))
    start_points = charter["budget"]["max_total_measurements"] - charter["budget"]["max_new_measurements"]
    if start_points != 10:
        raise ValueError("P3 initialization requires exactly ten approved starting points.")
    charter_id = charter["charter_id"]
    dataset = root / charter["initial_dataset"]
    if dataset.exists():
        raise FileExistsError("P3 starting measurements already exist.")
    dataset.parent.mkdir(exist_ok=True)
    rng = random.Random(3107)
    strata = [[i for i in range(10)] for _ in range(2)]
    for axis in strata:
        rng.shuffle(axis)
    points = [[(axis[i] + rng.random()) / 10 for axis in strata] for i in range(10)]
    rows = []
    for step, (u, v) in enumerate(points, 1):
        state = root / "runs" / "_initialization" / charter_id / str(step)
        state.mkdir(parents=True, exist_ok=True)
        request = state / "request.json"
        response = state / "response.json"
        measurement_id = f"{charter_id}:initial:{step}"
        if not response.is_file():
            if request.exists():
                raise RuntimeError(f"Review incomplete measurement request {request} before retrying.")
            payload = {"schema_version": 1, "measurement_id": measurement_id, "inputs": {"u": u, "v": v}}
            request.write_text(json.dumps(payload) + "\n", encoding="utf-8")
            subprocess.run([sys.executable, str(root / "measurement.py"), str(request), str(response)],
                           cwd=root, check=True, timeout=60)
        result = json.loads(response.read_text(encoding="utf-8"))
        if result["measurement_id"] != measurement_id or set(result["observations"]) != {"y"}:
            raise ValueError(f"Invalid initial response {response}")
        y = result["observations"]["y"]
        if not math.isfinite(y) or not 0 <= y <= 1:
            raise ValueError(f"Out-of-range initial response in {response}")
        rows.append({"u": u, "v": v, "y": y})
    temporary = dataset.with_suffix(".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("u", "v", "y"))
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(dataset)
    print(f"Saved {len(rows)} initial measurements in {dataset}")


if __name__ == "__main__":
    main()
