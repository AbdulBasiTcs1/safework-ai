"""Download the Construction Site Safety dataset from Roboflow Universe.

Default source is the public Kaggle mirror of the same Roboflow export,
which needs no account:
    python scripts/download_dataset.py

With --source roboflow it downloads from Roboflow Universe instead and
requires a free Roboflow API key:
    export ROBOFLOW_API_KEY="your_key_here"
    python scripts/download_dataset.py --source roboflow

Dataset: Roboflow Universe Projects, Construction Site Safety (CC BY 4.0).
The raw dataset is intentionally not committed to this repository.
"""

import argparse
import os
import sys
from pathlib import Path


KAGGLE_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "snehilsanyal/construction-site-safety-image-dataset-roboflow"
)


def download_kaggle_mirror(location: Path) -> int:
    import io
    import urllib.request
    import zipfile

    print(f"Downloading public Kaggle mirror from {KAGGLE_URL}")
    with urllib.request.urlopen(KAGGLE_URL) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    extracted = 0
    for name in archive.namelist():
        if name.startswith("css-data/") and not name.endswith("/"):
            target = location / name[len("css-data/"):]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(name))
            extracted += 1
    print(f"Extracted {extracted} files to {location}")
    print("Next: python scripts/prepare_dataset.py")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=["kaggle", "roboflow"],
                        default="kaggle")
    parser.add_argument("--version", type=int, default=27)
    parser.add_argument("--location", default="data/construction-site-safety")
    args = parser.parse_args()

    if args.source == "kaggle":
        return download_kaggle_mirror(Path(args.location))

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
