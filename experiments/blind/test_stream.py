"""Transport tests, including subprocess errors without GPU hardware."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from .stream import SearchStream


ROOT = Path(__file__).resolve().parents[2]
STATS = "elapsed=1ms degenerate=0 empty=1 found=0 hits=0"


class StreamTests(unittest.TestCase):
    def stub(self, script):
        # Exercise real pipes and shutdown on both Windows and POSIX.
        popen = subprocess.Popen

        def launch(args, *, executable, **options):
            self.child = popen([sys.executable, "-B", "-u", "-c", script], **options)
            return self.child

        self.enterContext(patch("experiments.blind.stream.subprocess.Popen", side_effect=launch))

    def test_digest_before_launch(self):
        with patch("experiments.blind.stream.subprocess.Popen") as launch:
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                SearchStream(__file__, faces=7, seed=3, expected_sha256="0"*64)
            launch.assert_not_called()

    def test_drain_compiler_errors(self):
        self.stub("import sys; sys.stderr.write('build failed\\n' + 'x'*200000); sys.exit(1)")
        with self.assertRaisesRegex(RuntimeError, "build failed"):
            SearchStream(__file__, faces=8, seed=3)
        self.assertEqual(self.child.poll(), 1)

    def test_invalid_diagnostic(self):
        self.stub("import sys; input(); print('bad range', file=sys.stderr); input()")
        with SearchStream(__file__, faces=7, seed=3, backend="cpu") as stream:
            with self.assertRaisesRegex(RuntimeError, "search at 12: bad range"):
                stream.block(12, 1)
            with self.assertRaisesRegex(RuntimeError, "closed"):
                stream.block(13, 1)
        self.assertIsNotNone(self.child.poll())

    def test_partial_report(self):
        self.stub(f"import sys; input(); print({STATS!r},file=sys.stderr); sys.stdout.write('{{}}')")
        with SearchStream(__file__, faces=7, seed=3, backend="cpu") as stream:
            with self.assertRaisesRegex(RuntimeError, "incomplete search report at 12"):
                stream.block(12, 1)
        self.assertEqual(self.child.poll(), 0)

    def test_gpu_framing_and_close(self):
        init = 'gpu="Test Device" driver="0.1" init=1ms'
        log = STATS + " dispatch=700µs candidates=0 unknown=0 overflow=0"
        script = f"""import sys
sys.stderr.reconfigure(encoding='utf-8')
print({init!r}, file=sys.stderr)
for line in sys.stdin.buffer:
    print({log!r}, file=sys.stderr)
    sys.stdout.buffer.write(line)
"""
        self.stub(script)
        with SearchStream(__file__, faces=7, seed=3) as stream:
            self.assertEqual(stream.init, init)
            self.assertEqual((stream.device, stream.driver), ("Test Device", "0.1"))
            self.assertEqual(stream.block(5, 6), (b'{"start":5,"trials":6}\n', log))
        stream.close()
        self.assertEqual(self.child.poll(), 0)

    def test_failed_exit_and_caller_exception(self):
        self.stub("import sys; sys.stdin.read(); sys.exit(3)")
        with self.assertRaisesRegex(RuntimeError, "exit 3"):
            with SearchStream(__file__, faces=7, seed=1, backend="cpu"):
                pass
        with self.assertRaisesRegex(ValueError, "invalid geometry"):
            with SearchStream(__file__, faces=7, seed=1, backend="cpu"):
                raise ValueError("invalid geometry")
        self.assertEqual(self.child.poll(), 3)


class CPUIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if os.environ.get("BLIND_EXE"):
            cls.exe = Path(os.environ["BLIND_EXE"]).resolve()
        else:
            if not shutil.which("go"):
                raise unittest.SkipTest("requires Go or BLIND_EXE")
            directory = cls.enterClassContext(tempfile.TemporaryDirectory())
            cls.exe = Path(directory) / ("blind.exe" if os.name == "nt" else "blind")
            subprocess.run(["go", "build", "-o", cls.exe, "./cmd/blind"], check=True, cwd=ROOT)

    def test_reuse_matches_standalone(self):
        digest = hashlib.sha256(self.exe.read_bytes()).hexdigest()
        with SearchStream(self.exe, faces=7, seed=2026122717, workers=2, trace=True,
                          backend="cpu", expected_sha256=digest) as stream:
            self.assertEqual(stream.sha256, digest)
            self.assertEqual((stream.init, stream.device, stream.driver), ("", "", ""))
            self.assertEqual(stream.args[0], self.exe.name)
            self.assertEqual(stream.args[-1], "-stream")
            pid = stream.pid
            for start, n in [(284, 3), (2**48, 1), (284, 3)]:
                cmd = [self.exe, *stream.args[1:-1], "-start", str(start), "-trials", str(n)]
                reference = subprocess.run(cmd, check=True, capture_output=True)
                raw, log = stream.block(start, n)
                self.assertEqual(stream.pid, pid)
                self.assertEqual(raw, reference.stdout)
                self.assertEqual(len(json.loads(raw)["trace"]), n)
                self.assertTrue(log.startswith("elapsed="))

    def test_fatal_range_error(self):
        with SearchStream(self.exe, faces=7, seed=1, backend="cpu") as stream:
            with self.assertRaisesRegex(RuntimeError, "trial range"):
                stream.block(2**48, 2)
            with self.assertRaisesRegex(RuntimeError, "closed"):
                stream.block(1, 1)


if __name__ == "__main__":
    unittest.main()
