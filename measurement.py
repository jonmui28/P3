import json
import math
import sys
from pathlib import Path


def read_coordinate(inputs: dict, name: str) -> float:
    value = inputs.get(name)
    if type(value) not in (int, float) or not 0 <= value <= 1:
        raise ValueError(f"inputs.{name} must be a finite number in [0, 1]")
    return float(value)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(f"Usage: {sys.argv[0]} REQUEST_JSON RESPONSE_JSON")

    request_path = Path(sys.argv[1])
    response_path = Path(sys.argv[2])
    request = json.loads(request_path.read_text(encoding="utf-8"))
    if not isinstance(request, dict):
        raise ValueError("The request must be a JSON object")

    version = request.get("schema_version")
    if type(version) is not int or version != 1:
        raise ValueError("schema_version must be the integer 1")
    if "measurement_id" not in request:
        raise ValueError("measurement_id is required")
    inputs = request.get("inputs")
    if not isinstance(inputs, dict):
        raise ValueError("inputs must be a JSON object")

    u = read_coordinate(inputs, "u")
    v = read_coordinate(inputs, "v")
    broad = 0.78 * math.exp(-0.5 * (((u - 0.22) / 0.18) ** 2 + ((v - 0.28) / 0.18) ** 2))
    second = math.exp(-0.5 * (((u - 0.73) / 0.24) ** 2 + ((v - 0.66) / 0.035) ** 2))
    response = {"measurement_id": request["measurement_id"], "observations": {"y": max(broad, second)}}
    response_path.write_text(json.dumps(response, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
