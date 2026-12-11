"""Create a leakage-free grouped split of the Construction Site Safety data.

The Roboflow export contains many augmented copies of each original photo
(2,605 train images come from about 514 originals) and a few originals appear
in more than one original split. Training and testing on that split would
inflate the metrics. This script pools every image, groups augmented copies by
their original photo, and splits the groups 70/15/15 so no original photo
appears in two splits.

Usage:
    python scripts/prepare_dataset.py
"""

import random
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

CLASSES = [
    "Hardhat", "Mask", "NO-Hardhat", "NO-Mask", "NO-Safety Vest",
    "Person", "Safety Cone", "Safety Vest", "machinery", "vehicle",
]
SOURCE = Path("data/construction-site-safety")
TARGET = Path("data/safework-clean")
SEED = 42


def base_name(filename: str) -> str:
    return re.split(r"\.rf\.", filename)[0]


def main() -> int:
    groups = defaultdict(list)
    for split in ("train", "valid", "test"):
        images = SOURCE / split / "images"
        labels = SOURCE / split / "labels"
        for image in sorted(images.iterdir()):
            label = labels / (image.stem + ".txt")
            if label.exists():
                groups[base_name(image.name)].append((image, label))

    bases = sorted(groups)
    random.Random(SEED).shuffle(bases)
    n = len(bases)
    split_bases = {
        "train": bases[: int(n * 0.70)],
        "val": bases[int(n * 0.70): int(n * 0.85)],
        "test": bases[int(n * 0.85):],
    }

    if TARGET.exists():
        shutil.rmtree(TARGET)
    for split, split_group in split_bases.items():
        (TARGET / split / "images").mkdir(parents=True)
        (TARGET / split / "labels").mkdir(parents=True)
        counts = Counter()
        image_count = 0
        for base in split_group:
            for image, label in groups[base]:
                shutil.copy(image, TARGET / split / "images" / image.name)
                shutil.copy(label, TARGET / split / "labels" / label.name)
                image_count += 1
                for line in label.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        counts[int(line.split()[0])] += 1
        print(f"{split}: {len(split_group)} original photos, {image_count} images")
        for class_id, name in enumerate(CLASSES):
            print(f"  {class_id} {name:<15} {counts.get(class_id, 0)}")

    (TARGET / "data.yaml").write_text(
        f"path: {TARGET.resolve()}\n"
        "train: train/images\nval: val/images\ntest: test/images\n"
        f"nc: {len(CLASSES)}\nnames: {CLASSES}\n",
        encoding="utf-8",
    )
    print(f"\nWrote {TARGET / 'data.yaml'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
