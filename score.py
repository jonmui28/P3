"""Score completed P3 measurements without querying the simulator."""

import csv
import json
import math
import sys
from pathlib import Path
from time import time

from mlflow.entities import Metric
from research_factory import generic_campaign as campaign
from research_factory.tracking import recorded_client


def main():
    root = Path(__file__).resolve().parent
    charter_path = Path(sys.argv[1]) if len(sys.argv) == 2 else root / "campaigns" / "charter.json"
    charter = campaign.load_charter(charter_path, root)
    status = campaign.campaign_status(charter_path, root)
    if status["status"] != "complete" or status["total_measurements"] != 20:
        raise ValueError("Scoring requires the completed 20-measurement P3 baseline.")
    state = campaign._state(root, charter)
    events = campaign._events(root, charter)
    rows = campaign._history(root, charter, events)
    completed = [event for event in events if event["type"] == "completed"]
    reference = 1.0
    trajectory = []
    best = None
    for i, row in enumerate(rows, 1):
        observed = {"measurement": i, **row["inputs"], "y": row["observations"]["y"]}
        if best is None or observed["y"] > best["y"]:
            best = observed
        diagnostics = row.get("gp_diagnostics", {})
        trajectory.append({**observed, "best_so_far": best["y"], "gap": reference - best["y"],
                           "length_scale": diagnostics.get("length_scale", ""),
                           "prediction_error": diagnostics.get("prediction_error", "")})
    result_dir = state / "summary"
    result_dir.mkdir(exist_ok=True)
    with (result_dir / "measurements.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(trajectory[0]))
        writer.writeheader()
        writer.writerows(trajectory)
    errors = [row["prediction_error"] for row in trajectory if row["prediction_error"] != ""]
    gp = campaign.fit_campaign_gp([[row["u"], row["v"]] for row in trajectory],
                                   [row["y"] for row in trajectory], charter["policy"])
    gp_summary = {
        "charter_id": charter["charter_id"], "measurements": len(rows),
        "final_length_scale": float(gp.kernel_.k1.length_scale),
        "mean_absolute_error": sum(map(abs, errors)) / len(errors),
        "root_mean_squared_error": math.sqrt(sum(error**2 for error in errors) / len(errors)),
    }
    (result_dir / "gp-summary.json").write_text(json.dumps(gp_summary, indent=2) + "\n", encoding="utf-8")
    last = completed[-1]
    uri = last["mlflow_tracking_uri"]
    client = recorded_client(root, uri)
    run = client.get_run(last["mlflow_run_id"])
    summary = {
        "charter_id": charter["charter_id"], "measurements": len(rows), "best": best,
        "reference_y": reference, "reference_inputs": {"u": 0.73, "v": 0.66},
        "final_gap": reference - best["y"], "gp_summary": gp_summary,
        **({"mlflow_summary_run": f"{uri}/#/experiments/{run.info.experiment_id}/runs/{run.info.run_id}"}
           if uri else {"worker_mlflow_run_id": run.info.run_id}),
    }
    (result_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    timestamp = int(time() * 1000)
    metrics = [Metric("campaign.best_so_far", row["best_so_far"], timestamp, row["measurement"])
               for row in trajectory]
    metrics.append(Metric("campaign.final_gap", summary["final_gap"], timestamp, len(rows)))
    metrics.extend(Metric(f"gp.final.{key}", gp_summary[key], timestamp, len(rows))
                   for key in ("final_length_scale", "mean_absolute_error", "root_mean_squared_error"))
    client.log_batch(run.info.run_id, metrics=metrics, synchronous=True)
    client.log_artifacts(run.info.run_id, str(result_dir), artifact_path="campaign_summary")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
