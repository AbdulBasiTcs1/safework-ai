"""YOLO detector wrapper for SafeWork AI.

Ultralytics is imported lazily so the compliance logic, storage and tests run
without the heavy model stack installed.
"""

from __future__ import annotations

from .compliance import find_violations


class SafeWorkDetector:
    def __init__(self, weights: str, conf_threshold: float = 0.35):
        from ultralytics import YOLO

        self.model = YOLO(weights)
        self.conf_threshold = conf_threshold

    def detect(self, source) -> dict:
        """Detect on an image path, video path, frame array or webcam index.

        Returns detections, PPE violations and the annotated frame (when the
        source is a single image or frame).
        """
        results = self.model.predict(
            source=source, conf=self.conf_threshold, verbose=False
        )
        result = results[0]
        detections = []
        for box in result.boxes:
            detections.append(
                {
                    "label": result.names[int(box.cls)],
                    "confidence": float(box.conf),
                    "box": [float(value) for value in box.xyxy[0]],
                }
            )
        return {
            "detections": detections,
            "violations": find_violations(detections, self.conf_threshold),
            "annotated": result.plot(),
        }

    def track_video(self, source, danger_zone=None):
        """Yield per-frame tracking results for a video or webcam source.

        Uses ByteTrack through Ultralytics so each worker keeps an ID across
        frames. When a danger-zone polygon is given, people inside it are
        flagged in the yielded dict.
        """
        from .compliance import persons_in_danger_zone

        stream = self.model.track(
            source=source, conf=self.conf_threshold, persist=True,
            tracker="bytetrack.yaml", stream=True, verbose=False,
        )
        for result in stream:
            detections = []
            for box in result.boxes:
                detections.append(
                    {
                        "label": result.names[int(box.cls)],
                        "confidence": float(box.conf),
                        "box": [float(value) for value in box.xyxy[0]],
                        "track_id": int(box.id) if box.id is not None else None,
                    }
                )
            frame_result = {
                "detections": detections,
                "violations": find_violations(detections, self.conf_threshold),
                "annotated": result.plot(),
            }
            if danger_zone:
                frame_result["in_danger_zone"] = persons_in_danger_zone(
                    detections, danger_zone, self.conf_threshold
                )
            yield frame_result
