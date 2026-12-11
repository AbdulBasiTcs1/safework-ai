"""Inspect a YOLO-format dataset: split sizes and class distribution.

Usage:
    python scripts/inspect_dataset.py --data data/construction-site-safety/data.yaml
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def resolve_split(base: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else (base / path).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, help="Path to data.yaml")
    args = parser.parse_args()

    data_yaml = Path(args.data).resolve()
    config = yaml.safe_load(data_yaml.read_text(encoding="utf-8"))
    names = config.get("names", {})
    if isinstance(names, dict):
        names = [names[key] for key in sorted(names, key=lambda k: int(k))]
    base = Path(config.get("path", data_yaml.parent))
    if not base.is_absolute():
        base = (data_yaml.parent / base).resolve()

    print(f"Classes ({len(names)}): {names}")
    for split in ("train", "val", "test"):
        if split not in config:
            continue
        images_dir = resolve_split(base, config[split])
        labels_dir = Path(str(images_dir).replace("images", "labels"))
        images = [p for p in images_dir.rglob("*") if p.suffix.lower() in IMAGE_EXTENSIONS]
        counts: Counter = Counter()
        labelled = 0
        for label_file in labels_dir.rglob("*.txt"):
            lines = [line for line in label_file.read_text(encoding="utf-8").splitlines() if line.strip()]
            if lines:
                labelled += 1
            for line in lines:
                counts[int(line.split()[0])] += 1
        print(f"\n{split}: {len(images)} images, {labelled} labelled files")
        for class_id, name in enumerate(names):
            print(f"  {class_id:>2} {name:<15} {counts.get(class_id, 0)} instances")
    return 0


if __name__ == "__main__":
    sys.exit(main())
