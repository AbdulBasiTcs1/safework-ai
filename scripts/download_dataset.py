"""Download the Construction Site Safety dataset from Roboflow Universe.

Requires a free Roboflow account and API key:
    export ROBOFLOW_API_KEY="your_key_here"
    python scripts/download_dataset.py

Dataset: Roboflow Universe Projects, Construction Site Safety (CC BY 4.0).
The raw dataset is intentionally not committed to this repository.
"""

import argparse
import os
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", type=int, default=27)
    parser.add_argument("--location", default="data/construction-site-safety")
    args = parser.parse_args()

    api_key = os.environ.get("ROBOFLOW_API_KEY")
    if not api_key:
        print("ROBOFLOW_API_KEY is not set. Create a free key at roboflow.com,")
        print("then run: export ROBOFLOW_API_KEY='your_key_here'")
        return 1

    from roboflow import Roboflow

    location = Path(args.location)
    location.parent.mkdir(parents=True, exist_ok=True)

    rf = Roboflow(api_key=api_key)
    project = rf.workspace("roboflow-universe-projects").project(
        "construction-site-safety"
    )
    dataset = project.version(args.version).download(
        "yolov8", location=str(location)
    )
    print(f"Dataset downloaded to: {dataset.location}")
    print(f"data.yaml: {Path(dataset.location) / 'data.yaml'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
