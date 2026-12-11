"""Generate annotated demo outputs from test images.

Usage:
    python scripts/demo.py --weights models/best.pt --count 8

Saves annotated images and a violations summary under results/demo/.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", default="models/best.pt")
    parser.add_argument("--images", default="data/safework-clean/test/images")
    parser.add_argument("--count", type=int, default=8)
    parser.add_argument("--out", default="results/demo")
    args = parser.parse_args()

    if not Path(args.weights).exists():
        print(f"Weights not found at {args.weights}. Download best.pt from the")
        print("GitHub Release or train with notebooks/train_safework_colab.ipynb.")
        return 1

    import cv2

    from safework.detector import SafeWorkDetector

    detector = SafeWorkDetector(args.weights)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = []
    for image_path in sorted(Path(args.images).iterdir())[: args.count]:
        result = detector.detect(str(image_path))
        cv2.imwrite(str(out_dir / image_path.name), result["annotated"])
        summary.append(
            {
                "image": image_path.name,
                "detections": len(result["detections"]),
                "violations": result["violations"],
            }
        )
        print(image_path.name, len(result["detections"]), "detections,",
              len(result["violations"]), "violations")
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2),
                                         encoding="utf-8")
    print(f"Demo outputs written to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
