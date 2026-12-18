# SafeWork AI: Frequently Asked Questions

Owner: Ahmed

**What is SafeWork AI?**
A system that watches construction site images and video, detects workers and
their safety equipment, and alerts when a hard hat, safety vest or mask is
missing.

**Why YOLO11?**
It is a pretrained object detector that is fast enough for real time and
accurate. We fine-tuned it instead of training from zero, because our dataset
is small and time was limited. Transfer learning gives a strong start.

**What is fine-tuning?**
Taking a model already trained on a large dataset (COCO) and training it
further on our smaller safety dataset so it learns our 10 classes.

**What dataset did you use?**
Construction Site Safety from Roboflow Universe, 2,801 images, 10 classes,
CC BY 4.0 licence.

**What was wrong with the original split?**
Many images are augmented copies of the same original photo, and copies of
some photos were in both train and test. That leaks and inflates results. We
grouped copies by original photo and split the groups 70/15/15, so the test
set contains only photos the model never saw.

**What are precision and recall here?**
Precision 0.90: when the model reports something, it is right about 90% of
the time. Recall 0.73: it finds about 73% of the annotated objects.

**What is mAP@50?**
Mean average precision when a predicted box must overlap the true box by at
least 50% (IoU 0.5), averaged over all 10 classes. Ours is 0.8007.

**How does a violation get created?**
If the model detects NO-Hardhat, NO-Safety Vest or NO-Mask above the
confidence threshold, the compliance logic creates a violation, saves an
evidence screenshot and stores it in the database for the dashboard.

**What is tracking for?**
ByteTrack gives each worker an ID across video frames, so the same person is
not counted again in every frame and danger-zone checks follow individuals.

**What is a danger zone?**
A polygon drawn on the camera view. If a person's centre falls inside it,
the system flags them, which matters near machinery or edges.

**What are the limitations?**
Only about 700 original photos, mostly daytime scenes, and small items like
masks at distance are missed more often. Recall is the number to improve.

**How would you improve it?**
More original data, per-worker PPE association, a larger model or higher
resolution, and testing at night and indoors.
