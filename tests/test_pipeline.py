import tempfile
import unittest
from pathlib import Path
from pipeline.correlate import run


class PipelineTests(unittest.TestCase):
    def test_correlation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            samples = root / "samples"
            samples.mkdir()
            (samples / "auth.txt").write_text("10.0.0.5 fail\n10.0.0.5 fail\n", encoding="utf-8")
            alerts = run(samples, root / "alerts.json")
            self.assertEqual(len(alerts), 1)
            self.assertEqual(alerts[0]["category"], "Authentication Anomaly")


if __name__ == "__main__":
    unittest.main()
