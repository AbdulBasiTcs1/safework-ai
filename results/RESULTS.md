# SafeWork AI Results

## Fine-tuning run (2026-12-11)

- Base model: pretrained YOLO11s (Ultralytics), fine-tuned, not trained from scratch
- Dataset: Construction Site Safety (Roboflow Universe, CC BY 4.0), clean
  grouped split from `docs/DATASET.md`: 1,974 train / 413 validation /
  414 test images, no original photo shared between splits
- Training: Google Colab Tesla T4 GPU, 60 epochs, image size 640, batch 16,
  patience 15, seed 42 (`notebooks/train_safework_colab.ipynb`)
- Evaluation: untouched test split, 414 images

## Test metrics

| Metric | Value |
| --- | ---: |
| Precision | 0.8999 |
| Recall | 0.7275 |
| mAP@50 | 0.8007 |
| mAP@50-95 | 0.5679 |

These are measured on our own leakage-free test split. They are lower than
numbers often quoted on the original Roboflow split, because augmented copies
of training photos were kept out of the test set.

## Reading the numbers

- Precision near 0.90 means when SafeWork AI raises a detection it is usually
  right, which matters for avoiding false safety alerts.
- Recall 0.73 means about a quarter of annotated objects are missed, mostly
  expected among small or occluded items such as masks at distance. Per-class
  results and failure cases are recorded in the final evaluation phase.
- mAP@50 of 0.80 is a strong result for a 10-class PPE system fine-tuned from
  about 700 original photos.

## Artefacts

Training produced `best.pt` plus curves and a confusion matrix, packaged as
`safework-results.zip` (about 61 MB). Weights are published in GitHub Release v1.0.0:
https://github.com/AbdulBasiTcs1/safework-ai/releases/tag/v1.0.0
Annotated demo outputs generated with those weights are in `results/demo/`.
