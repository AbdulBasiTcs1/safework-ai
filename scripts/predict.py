"""Run SafeWork AI prediction on an image, video or webcam.

Usage:
    python scripts/predict.py --weights best.pt --source video.mp4
    python scripts/predict.py --weights best.pt --source 0   # webcam
"""

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--source", required=True,
                        help="Image path, video path, or 0 for webcam")
    parser.add_argument("--conf", type=float, default=0.35)
    parser.add_argument("--save", action="store_true",
                        help="Save annotated output under runs/detect/")
    args = parser.parse_args()

    from ultralytics import YOLO

    source = int(args.source) if args.source.isdigit() else args.source
    model = YOLO(args.weights)
    model.predict(source=source, conf=args.conf, save=args.save, show=source == 0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
