"""PPE compliance and danger-zone logic for SafeWork AI.

Detections are plain dictionaries so this module stays independent of the
model framework and is easy to unit test:

    {"label": "NO-Hardhat", "confidence": 0.91, "box": [x1, y1, x2, y2]}
"""

from __future__ import annotations

VIOLATION_LABELS = {
    "NO-Hardhat": "missing_hardhat",
    "NO-Safety Vest": "missing_safety_vest",
    "NO-Mask": "missing_mask",
}


def find_violations(detections, conf_threshold: float = 0.35):
    """Return one violation dict per PPE violation above the threshold."""
    violations = []
    for detection in detections:
        label = detection.get("label")
        confidence = float(detection.get("confidence", 0.0))
        if label in VIOLATION_LABELS and confidence >= conf_threshold:
            violations.append(
                {
                    "type": VIOLATION_LABELS[label],
                    "label": label,
                    "confidence": confidence,
                    "box": detection.get("box"),
                }
            )
    return violations


def box_center(box):
    x1, y1, x2, y2 = box
    return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)


def point_in_polygon(point, polygon) -> bool:
    """Ray-casting point-in-polygon test. Polygon is a list of (x, y)."""
    x, y = point
    inside = False
    count = len(polygon)
    for i in range(count):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % count]
        if (y1 > y) != (y2 > y):
            x_at_y = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < x_at_y:
                inside = not inside
    return inside


def persons_in_danger_zone(detections, polygon, conf_threshold: float = 0.35):
    """Return Person detections whose centre falls inside the danger zone."""
    people = []
    for detection in detections:
        if detection.get("label") != "Person":
            continue
        if float(detection.get("confidence", 0.0)) < conf_threshold:
            continue
        box = detection.get("box")
        if box and point_in_polygon(box_center(box), polygon):
            people.append(detection)
    return people
