"""Run with python -m unittest discover -s tests from the repository root."""
import base64
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1] / "skills" / "music-critique"


class ListeningTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "음악 ' Viyella’s 音楽.wav"

    def run_helper(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts/listen.py"), str(self.path), *map(str, args)],
            capture_output=True,
        )

    def test_order_downmix_and_eof(self):
        for rate in (44100, 48000):
            with self.subTest(rate=rate):
                left = np.repeat([0.6, -0.4, 0.2], rate)
                sf.write(self.path, np.column_stack((left, np.zeros_like(left))), rate)
                before = self.path.read_bytes()
                p = self.run_helper(1, 1, 0, 2.5)
                self.assertEqual(p.returncode, 0, p.stderr)
                data = base64.b64decode(p.stdout.strip(), validate=True)
                y, sr = sf.read(io.BytesIO(data))
                self.assertEqual((sr, y.shape), (16000, (40000,)))
                np.testing.assert_allclose(y[[8000, 24000, 36000]], [-.2, .3, .1], atol=.001)
                self.assertEqual(before, self.path.read_bytes())

    def test_limits(self):
        sf.write(self.path, np.zeros(16000), 16000)
        for args in [(-1, 1), (1, 1), (0, 0), (0, 12, 0), (0, 1, 2)]:
            with self.subTest(args=args):
                result = self.run_helper(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(result.stdout)
        self.assertEqual(self.run_helper(0, 23).returncode, 0)

    def test_editions_and_blind_reading(self):
        for lang in ("ko", "en"):
            s = (ROOT / f"references/origin.{lang}.md").read_text(encoding="utf-8")
            parts = re.split(r"(?m)(?=^\*\*\d\d · )", s)
            self.assertEqual([p[2:4] for p in parts[1:]], [f"{i:02}" for i in range(1, 25)])
            blind = "".join(p for p in parts if p[2:4] not in {"09", "12", "15", "23"})
            self.assertNotIn("★★★★★", blind)
            self.assertIn("**24 · ", blind)
            self.assertIn("**21 · ", blind)
            self.assertNotIn("\ufffd", s)
