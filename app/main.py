"""SafeWork AI dashboard API.

Run:
    SAFEWORK_WEIGHTS=models/best.pt uvicorn app.main:app --reload

Endpoints:
    GET  /              Dashboard page
    GET  /api/health    Service and model status
    POST /api/detect    Upload an image, get detections and violations
    GET  /api/violations  Recent violation history
    GET  /api/stats     Violation counts by type
"""

from __future__ import annotations

import os
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse

from safework.storage import ViolationStore

WEIGHTS = os.environ.get("SAFEWORK_WEIGHTS", "models/best.pt")
UPLOAD_DIR = Path("data/uploads")
EVIDENCE_DIR = Path("data/evidence")

app = FastAPI(title="SafeWork AI")
store = ViolationStore()
_detector = None


def get_detector():
    global _detector
    if _detector is None:
        if not Path(WEIGHTS).exists():
            raise HTTPException(
                status_code=503,
                detail=f"Model weights not found at {WEIGHTS}. Train the model "
                "with notebooks/train_safework_colab.ipynb and place best.pt "
                "there, or set SAFEWORK_WEIGHTS.",
            )
        from safework.detector import SafeWorkDetector

        _detector = SafeWorkDetector(WEIGHTS)
    return _detector


@app.get("/", response_class=HTMLResponse)
def dashboard():
    return (Path(__file__).parent / "static" / "index.html").read_text(
        encoding="utf-8"
    )


@app.get("/api/health")
def health():
    return {"status": "ok", "weights": WEIGHTS,
            "weights_ready": Path(WEIGHTS).exists()}


@app.post("/api/detect")
async def detect(file: UploadFile = File(...)):
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(file.filename or "image.jpg").suffix or ".jpg"
    upload_path = UPLOAD_DIR / f"{uuid.uuid4().hex}{suffix}"
    upload_path.write_bytes(await file.read())

    result = get_detector().detect(str(upload_path))

    evidence_name = None
    if result["violations"]:
        import cv2

        evidence_name = f"{upload_path.stem}.jpg"
        cv2.imwrite(str(EVIDENCE_DIR / evidence_name), result["annotated"])
        for violation in result["violations"]:
            store.add(violation, source=file.filename or "upload",
                      evidence=evidence_name)

    return {
        "detections": result["detections"],
        "violations": result["violations"],
        "evidence": evidence_name,
    }


@app.get("/api/violations")
def violations(limit: int = 50):
    return {"violations": store.recent(limit)}


@app.get("/api/stats")
def stats():
    return {"counts_by_type": store.counts_by_type()}


@app.get("/api/evidence/{name}")
def evidence(name: str):
    path = EVIDENCE_DIR / Path(name).name
    if not path.exists():
        raise HTTPException(status_code=404, detail="Evidence not found")
    return FileResponse(path)
