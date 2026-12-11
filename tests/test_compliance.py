import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from safework.compliance import (
    find_violations,
    persons_in_danger_zone,
    point_in_polygon,
)


def test_find_violations_filters_by_label_and_confidence():
    detections = [
        {"label": "Hardhat", "confidence": 0.95, "box": [0, 0, 10, 10]},
        {"label": "NO-Hardhat", "confidence": 0.91, "box": [20, 0, 30, 10]},
        {"label": "NO-Safety Vest", "confidence": 0.20, "box": [40, 0, 50, 10]},
    ]
    violations = find_violations(detections, conf_threshold=0.35)
    assert [v["type"] for v in violations] == ["missing_hardhat"]


def test_point_in_polygon():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    assert point_in_polygon((50, 50), square)
    assert not point_in_polygon((150, 50), square)


def test_persons_in_danger_zone():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    detections = [
        {"label": "Person", "confidence": 0.9, "box": [40, 40, 60, 90]},
        {"label": "Person", "confidence": 0.9, "box": [200, 40, 220, 90]},
    ]
    inside = persons_in_danger_zone(detections, square)
    assert len(inside) == 1
