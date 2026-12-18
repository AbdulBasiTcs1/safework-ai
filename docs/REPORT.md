# SafeWork AI: Project Report Material

Introduction to Computer Vision (AIC341), COMSATS University Islamabad,
Attock Campus. Author: Abdul Basit (CIIT/SP24-BCS-033/ATK).

## Abstract

SafeWork AI is a real-time construction worker safety monitoring system. It
fine-tunes a pretrained YOLO11s object detector on the Construction Site
Safety dataset to detect workers and personal protective equipment (PPE),
flags missing hard hats, safety vests and masks, tracks workers across video
frames, monitors danger zones, records violations with evidence screenshots,
and presents everything in a dashboard. On a leakage-free test split of 414
images the model reached precision 0.8999, recall 0.7275, mAP@50 0.8007 and
mAP@50-95 0.5679.

## 1. Introduction

Construction and factory safety rules require PPE, but manual monitoring does
not scale: one supervisor cannot watch every worker and camera continuously.
Computer Vision can automate the first level of compliance checking and alert
a safety officer within seconds of a violation.

## 2. Problem statement

Given images or video from a site camera, detect each worker and PPE item,
decide whether PPE rules are violated, and record violations for review,
with accuracy high enough that alerts are trusted.

## 3. Dataset

Construction Site Safety (Roboflow Universe, CC BY 4.0): 2,801 annotated
images, 10 classes (Hardhat, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest,
Person, Safety Cone, Safety Vest, machinery, vehicle).

Inspection found the original split leaks augmented copies of the same
original photos across train and test. We therefore built a grouped split:
700 original photos divided 70/15/15 (489/106/105 originals;
1,974/413/414 images), with no original photo in two splits. See
`docs/DATASET.md`.

## 4. Method

1. Start from pretrained YOLO11s (COCO weights), a single-stage detector
   suited to real-time use.
2. Fine-tune for 60 epochs at 640x640, batch 16, early stopping patience 15,
   seed 42, on a Tesla T4 GPU.
3. Apply compliance rules to detections: NO-Hardhat, NO-Safety Vest and
   NO-Mask above the confidence threshold are violations.
4. Track workers in video with ByteTrack so each person keeps an ID.
5. Test person centres against danger-zone polygons for higher-severity
   alerts.
6. Store violations with evidence screenshots in SQLite and serve a FastAPI
   dashboard with history and counts by type.

## 5. Results

Measured on the untouched test split (414 images):

| Metric | Value |
| --- | ---: |
| Precision | 0.8999 |
| Recall | 0.7275 |
| mAP@50 | 0.8007 |
| mAP@50-95 | 0.5679 |

Precision near 0.90 keeps false alerts low. Recall of 0.73 shows roughly a
quarter of annotated objects are missed, expected mainly for small or
occluded items. Full notes in `results/RESULTS.md`.

## 6. Limitations and failure cases

- About 700 original photos is small for 10 classes; rare classes (Mask,
  vehicle) and small objects at distance are the weakest.
- Training scenes are mostly daytime construction sites; night, rain and
  indoor performance is unproven.
- PPE state classes (for example NO-Mask) depend on annotation quality in
  the source dataset.
- A detection system supports, and does not replace, a human safety officer.

## 7. Future work

- More original photos, especially night and indoor scenes.
- Per-worker PPE association: bind each helmet and vest to a tracked person.
- Edge deployment (ONNX/TensorRT) on site cameras.
- Alert delivery through WhatsApp or email, and weekly safety reports.

## 8. Conclusion

SafeWork AI shows a complete Computer Vision pipeline, from dataset audit and
leakage-free evaluation to fine-tuning, tracking, rules, storage and a
dashboard, reaching mAP@50 0.8007 on a clean test split. The same system can
be adapted to factories, warehouses and other PPE-controlled workplaces.

## References

- Construction Site Safety dataset, Roboflow Universe Projects, CC BY 4.0.
- Ultralytics YOLO11 documentation and models (AGPL-3.0).
- ByteTrack: multi-object tracking by associating every detection box.
