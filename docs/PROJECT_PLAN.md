# SafeWork AI: Project Plan

## Objective

Build a complete Computer Vision system that monitors PPE compliance in real
time and presents violations through a dashboard, to a professional
client handover standard, within a limited timeframe.

## Constraints

- Pretrained model with code already available (Ultralytics YOLO11).
- Labelled dataset already available in YOLO format (Construction Site Safety,
  Roboflow Universe, CC BY 4.0).
- Work is fine-tuning plus system building, not training from scratch and not
  collecting a new dataset.
- Every phase is committed step by step so the build history stays clear.

## Phases

### Phase 1: Scaffold (done first)
Repository structure, README, dataset download script, inspection script,
training script, evaluation script, prediction script, compliance logic and
unit tests.

### Phase 2: Dataset
Download the dataset, inspect class balance and split sizes, check for
duplicate or augmented copies leaking across splits, and create a clean
70/15/15 train/validation/test split if the original split is too small.

### Phase 3: Fine-tuning
Fine-tune YOLO11s (pretrained on COCO) at 640px. Compare against the
pretrained baseline on the same test set. Record precision, recall, mAP@50
and mAP@50-95 overall and per class. Try YOLO11n as a speed comparison if
time allows.

### Phase 4: Inference and compliance logic
Image, video and webcam inference. A violation is raised for NO-Hardhat,
NO-Safety Vest and NO-Mask detections above the confidence threshold, with
repeated-frame confirmation in video to reduce false alerts.

### Phase 5: Tracking and danger zones
ByteTrack tracking so each worker keeps an ID. Polygon danger zones drawn on
the frame; a person inside a zone without full PPE raises a higher-severity
alert.

### Phase 6: Application
FastAPI backend, dashboard with live annotated stream, violation history with
screenshots, counts by type and time, and exportable reports.

### Phase 7: Evaluation and presentation
Final metrics, confusion analysis, failure cases (small helmets, occlusion,
poor light), limitations, report and client handover documentation.

## Evaluation rules

- Report only measured numbers from our own test split.
- Never quote another project's metrics as ours.
- Keep the test set untouched until final evaluation.
- Document failure cases honestly.
