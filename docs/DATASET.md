# Dataset Card: Construction Site Safety

## Source

- Construction Site Safety, Roboflow Universe Projects:
  https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety
- Licence: CC BY 4.0 (attribution required).
- Downloaded through the public Kaggle mirror of the same Roboflow export
  (`scripts/download_dataset.py`), so no account or API key is needed.
- The raw dataset is not committed to this repository.

## Original export

2,801 annotated images, 10 classes, original split 2,605 train / 114 valid /
82 test.

Classes, in label order: Hardhat, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest,
Person, Safety Cone, Safety Vest, machinery, vehicle.

## What inspection found

- The 2,605 train images come from only about 514 original photos. The rest
  are augmented copies produced by Roboflow (filenames carry a `.rf.` hash).
- A few original photos appear in more than one original split: 6 shared
  between train and valid, 2 shared between train and test.
- Evaluating on the original split would therefore leak augmented copies of
  training photos into the test set and inflate every metric.

## Clean grouped split used by SafeWork AI

`scripts/prepare_dataset.py` pools all 2,801 images, groups augmented copies
by original photo (700 originals), and splits the groups 70/15/15 with seed
42, so no original photo appears in two splits.

| Split | Original photos | Images |
| --- | ---: | ---: |
| Train | 489 | 1,974 |
| Validation | 106 | 413 |
| Test | 105 | 414 |

Class instances are reasonably balanced for PPE work. Person is the largest
class (6,966 train instances); Mask (1,193) and vehicle (1,102) are the
smallest. Full per-class counts are printed by the preparation script and
recorded with the training results.

## Known limitations

- About 700 original photos is small for 10 classes, so expect weaker results
  on rare and small objects, especially Mask and NO-Mask at distance.
- Scenes are mostly daytime construction sites; night, rain and indoor
  factory performance is unproven until tested.
- Augmented copies help training but do not add new scenes.
