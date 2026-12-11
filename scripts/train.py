"""Fine-tune a pretrained YOLO11 model on the SafeWork AI dataset.

Usage:
    python scripts/train.py --data data/construction-site-safety/data.yaml
"""

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, help="Path to data.yaml")
    parser.add_argument("--model", default="yolo11s.pt",
                        help="Pretrained checkpoint to fine-tune")
    parser.add_argument("--epochs", type=int, default=60)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--patience", type=int, default=15)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--name", default="safework-yolo11s")
    args = parser.parse_args()

    from ultralytics import YOLO

    model = YOLO(args.model)
    model.train(
        data=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        patience=args.patience,
        seed=args.seed,
        name=args.name,
    )
    print(f"Training finished. Best weights: runs/detect/{args.name}/weights/best.pt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
