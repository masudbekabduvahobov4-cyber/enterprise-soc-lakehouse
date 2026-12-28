import hashlib
import json
from collections import Counter
from pathlib import Path
from pipeline.normalize import normalize_lines


def run(sample_dir: Path, out_path: Path) -> list[dict]:
    auth_lines = (sample_dir / "auth.txt").read_text(encoding="utf-8").splitlines()
    events = normalize_lines("auth", auth_lines)
    counts = Counter(e.entity for e in events)

    alerts = []
    for entity, cnt in counts.items():
        if cnt >= 2:
            digest = hashlib.sha256(entity.encode()).hexdigest()[:12]
            alerts.append({
                "id": f"AL-{digest}",
                "category": "Authentication Anomaly",
                "severity": "HIGH",
                "confidence": 0.8,
            })

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(alerts, indent=2), encoding="utf-8")
    return alerts


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent
    run(base / "samples", base / "output/alerts.json")
