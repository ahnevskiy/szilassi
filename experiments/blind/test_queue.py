"""Exercise the resumable CLI against a real, small CPU search and disposable SQLite."""

from contextlib import closing, redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zlib

from . import queue
from .verify import check


ROOT = Path(__file__).resolve().parents[2]
PLAN = ["--backend", "cpu", "--faces", "7", "--seed", "2026122717", "--start", "285",
        "--trials", "8", "--block-size", "3", "--workers", "2", "--window", "1"]


class QueueTests(unittest.TestCase):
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

    def setUp(self):
        self.path = Path(self.enterContext(tempfile.TemporaryDirectory())) / "series 7.db"
        self.args = ["--db", str(self.path), "--exe", str(self.exe)]

    def invoke(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            queue.main([*self.args, *args])
        return [json.loads(line) for line in output.getvalue().splitlines()]

    def reject(self, *args, reason):
        error = StringIO()
        with redirect_stderr(error), self.assertRaises(SystemExit) as exc:
            self.invoke(*args)
        self.assertEqual(exc.exception.code, 2)
        self.assertIn(reason, error.getvalue())

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "experiments.blind.queue",
                               *self.args, *args], cwd=ROOT, capture_output=True, timeout=30)

    def rows(self):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT first, meta, report FROM blocks ORDER BY first").fetchall()

    def partial(self):
        # With one in flight the pause is observed before requesting block two.
        commit = queue.commit_block

        def pause_after_commit(*args):
            commit(*args)
            queue.main(["--db", str(self.path), "--pause"])

        with patch.object(queue, "commit_block", pause_after_commit):
            log = self.invoke(*PLAN, "--processes", "0")
        self.assertEqual(log[-1], dict(phase="paused", done=3, hits=1))
        self.assertEqual([first for first, _, _ in self.rows()], [285])

    def test_cpu_cli_short_tail_and_finished_resume(self):
        result = self.cli(*PLAN, "--processes", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        log = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual([(m["start"], m["trials"], m["done"]) for m in log[:-1]],
                         [(285, 3, 3), (288, 3, 6), (291, 2, 8)])
        self.assertEqual(log[-1], dict(phase="complete", done=8, hits=1))
        entries = self.rows()
        self.assertEqual(len(entries), 3)
        for first, meta, blob in entries:
            self.assertEqual(json.loads(meta)["backend"], "cpu")
            report = check(json.loads(zlib.decompress(blob)), check_degenerate=True)
            self.assertEqual((report["start"], report["verifiedHits"]), (first, int(first == 285)))
        with patch.object(queue, "SearchStream") as stream:
            self.assertEqual(self.invoke("--resume"), [log[-1]])
            stream.assert_not_called()
        self.assertEqual(self.rows(), entries)

    def test_resume_without_repeating_committed_block(self):
        self.partial()
        before = self.rows()
        block = queue.SearchStream.block
        requests = []

        def record(stream, start, trials):
            requests.append((start, trials))
            return block(stream, start, trials)

        with patch.object(queue.SearchStream, "block", record):
            log = self.invoke("--resume")
        self.assertEqual(requests, [(288, 3), (291, 2)])
        self.assertEqual(log[-1], dict(phase="complete", done=8, hits=1))
        self.assertEqual(self.rows()[:1], before)
        self.assertFalse(self.path.with_name(self.path.name + ".pause").exists())

    def test_plan_and_executable_pinned_on_resume(self):
        self.partial()
        before = self.rows()
        with patch.object(queue, "SearchStream") as stream:
            self.reject(*PLAN, reason="already exists")
            for args in (["--seed", "0"], ["--start", "286"], ["--block-size", "4"],
                         ["--faces", "8"], ["--trials", "9"], ["--full"]):
                with self.subTest(args=args):
                    self.reject("--resume", *args, reason="cannot change")
            stream.assert_not_called()
        other = self.path.with_name("different.exe")
        other.write_bytes(b"not the recorded executable")
        self.reject("--resume", "--exe", str(other), reason="SHA-256")
        self.assertEqual(self.rows(), before)

    def test_hole_and_corrupted_report(self):
        self.invoke(*PLAN, "--processes", "0")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DELETE FROM blocks WHERE first=288")
        with patch.object(queue, "SearchStream") as stream:
            self.reject("--resume", reason="288")
            with closing(sqlite3.connect(self.path)) as db, db:
                # Valid zlib and JSON, different bytes. Must still fail the digest.
                raw = zlib.decompress(self.rows()[0][2]) + b" "
                db.execute("UPDATE blocks SET report=? WHERE first=285", (zlib.compress(raw),))
            self.reject("--resume", reason="285")
            stream.assert_not_called()

    def test_foreign_database_is_untouched(self):
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("CREATE TABLE unrelated(name TEXT)")
        before = self.path.read_bytes()
        self.reject("--resume", reason="blind_plan")
        self.reject(*PLAN, reason="already exists")
        self.assertEqual(self.path.read_bytes(), before)

    def test_bad_checkpoint_and_modified_plan(self):
        self.partial()
        blob = self.rows()[0][2]
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE blocks SET report=?", (blob + b"trailing",))
        self.reject("--resume", reason="285")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE blocks SET report=?", (blob,))
            db.execute("UPDATE blind_plan SET config='{}'")
        self.reject("--resume", reason="search plan")

    def test_second_writer_refused(self):
        self.partial()
        before = self.rows()
        with queue._lock(self.path.with_name(self.path.name + ".lock")):
            other = self.cli("--resume")
            self.assertEqual(other.returncode, 2, other.stderr)
            self.assertFalse(other.stdout)
        self.assertEqual(self.rows(), before)
        self.assertEqual(self.invoke("--resume")[-1]["phase"], "complete")


if __name__ == "__main__":
    unittest.main()
