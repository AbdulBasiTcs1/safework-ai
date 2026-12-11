import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from safework.storage import ViolationStore


def test_violation_store_roundtrip(tmp_path=None):
    import tempfile

    directory = tmp_path or Path(tempfile.mkdtemp())
    store = ViolationStore(str(Path(directory) / "test.db"))
    store.add(
        {"type": "missing_hardhat", "label": "NO-Hardhat", "confidence": 0.91},
        source="site-photo.jpg",
        evidence="evidence.jpg",
    )
    recent = store.recent()
    assert len(recent) == 1
    assert recent[0]["type"] == "missing_hardhat"
    assert store.counts_by_type() == {"missing_hardhat": 1}
