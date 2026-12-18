# SafeWork AI

**Real-time construction worker safety monitoring using Computer Vision.**

SafeWork AI detects workers and personal protective equipment (PPE) in images,
video and webcam streams. It flags missing hard hats, safety vests and masks,
supports danger-zone monitoring, and records violations for a safety dashboard.

Built for Introduction to Computer Vision (AIC341) at COMSATS University
Islamabad, Attock Campus, and designed as a portfolio-grade, FYP-style system.

## Demo

[![SafeWork AI dashboard showing 12 detections and 6 PPE violations](docs/demo/dashboard-result.jpg)](https://github.com/AbdulBasiTcs1/safework-ai/blob/main/docs/demo/safework-ai-demo.mp4)

**Watch the demo video:** https://github.com/AbdulBasiTcs1/safework-ai/blob/main/docs/demo/safework-ai-demo.mp4

The 83 second demo includes voiceover and captions. It uploads a real site
photo to the live dashboard and shows 12 detections with 6 violations:
3 missing safety vests and 3 missing masks. A matching subtitle file is
available at [safework-ai-demo.srt](docs/demo/safework-ai-demo.srt).

Repository: https://github.com/AbdulBasiTcs1/safework-ai

## Screenshots

### Detection result and compliance dashboard

![SafeWork AI detection result, compliance score and live alerts](docs/demo/dashboard-result.jpg)

### Violation history and live alerts

![SafeWork AI violation history with 6 open violations and live alerts](docs/demo/violation-history.jpg)

### Annotated model outputs

| Demo output 1 | Demo output 2 |
| --- | --- |
| ![Annotated PPE detection demo output 1](results/demo/demo-1.jpg) | ![Annotated PPE detection demo output 2](results/demo/demo-2.jpg) |

## Problem

Manual safety monitoring on construction sites and in factories is slow and
inconsistent. A supervisor cannot watch every worker and every camera at the
same time. SafeWork AI automates the first level of PPE compliance checking so
that safety officers can respond to violations faster.

## Approach

1. Start from a pretrained Ultralytics YOLO11 model.
2. Fine-tune it on the Construction Site Safety dataset (Roboflow Universe,
   CC BY 4.0): 2,801 annotated images, 10 classes.
3. Add tracking, danger-zone rules and violation logic on top of detections.
4. Serve the system through an API and dashboard with violation history and
   analytics.
5. Evaluate honestly: precision, recall, mAP@50, mAP@50-95, per-class
   results, false alerts and inference speed, with failure cases documented.

### Classes

`Hardhat`, `NO-Hardhat`, `Safety Vest`, `NO-Safety Vest`, `Mask`, `NO-Mask`,
`Person`, `Safety Cone`, `machinery`, `vehicle`

## Repository structure

```text
safework-ai/
├── docs/            Project plan, dataset card and evaluation notes
├── notebooks/       Training notebook for Google Colab
├── results/         Metrics and result summaries (no raw dataset)
├── app/             FastAPI dashboard and API
├── scripts/         Dataset download, inspection, training, evaluation, prediction
├── src/safework/    Compliance and danger-zone logic
└── tests/           Unit tests for the compliance logic
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Download the dataset (public Kaggle mirror, no account needed)
python scripts/download_dataset.py

# 2. Build the leakage-free grouped split (see docs/DATASET.md)
python scripts/prepare_dataset.py
python scripts/inspect_dataset.py --data data/safework-clean/data.yaml

# 3. Fine-tune the pretrained model
python scripts/train.py --data data/safework-clean/data.yaml

# 4. Evaluate the trained model
python scripts/evaluate.py --weights runs/detect/safework-yolo11s/weights/best.pt \
    --data data/safework-clean/data.yaml

# 5. Run prediction on an image, video or webcam
python scripts/predict.py --weights runs/detect/safework-yolo11s/weights/best.pt \
    --source path/to/video.mp4
```

## Dataset and licences

- Dataset: Construction Site Safety, Roboflow Universe Projects,
  https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety
  (CC BY 4.0, attribution required). The raw dataset is not committed to this
  repository; `scripts/download_dataset.py` fetches it.
- Model framework: Ultralytics YOLO11. Ultralytics is AGPL-3.0 licensed;
  commercial deployment requires reviewing that licence.

## Results

Fine-tuned YOLO11s, evaluated on the untouched leakage-free test split
(414 images): **precision 0.8999, recall 0.7275, mAP@50 0.8007,
mAP@50-95 0.5679**. Full details in `results/RESULTS.md`. Trained weights: [GitHub Release v1.0.0](https://github.com/AbdulBasiTcs1/safework-ai/releases/tag/v1.0.0) (`best.pt`). Annotated demo outputs are in `results/demo/`.

## Roadmap

- [x] Phase 1: Project scaffold, dataset pipeline, training and evaluation code
- [x] Phase 2: Dataset download, inspection and clean train/val/test split
- [x] Phase 3: Fine-tune YOLO11s and record baseline results
- [x] Phase 4: Image, video and webcam inference with violation logic
- [x] Phase 5: Tracking and danger-zone monitoring
- [x] Phase 6: API, dashboard, violation history and analytics
- [x] Phase 7: Final evaluation, failure analysis, report and demo

## Author

Abdul Basit, BS Computer Science, COMSATS University Islamabad, Attock Campus.
GitHub: https://github.com/AbdulBasiTcs1
