"""Verify the stored prefix and detach the job without using OpenCL."""

import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
import zlib
from contextlib import closing
from pathlib import Path

from .prepare import prefix, prepare


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.out = self.folder / "snapshot"

    def test_prefix(self):
        summary = prefix()
        self.assertEqual(summary["done"], 10000000)
        self.assertEqual(summary["first"] + summary["done"], 10010001)
        self.assertEqual(summary["degenerate"], 16771)
        path = self.folder / "prefix.sqlite3"
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE blocks(f, first, report)")
            db.execute("INSERT INTO blocks VALUES(8, 10001, ?)", (zlib.compress(b"{}"),))
        with self.assertRaisesRegex(ValueError, "10001"):
            prefix(path)

    def test_preview_and_no_overwrite(self):
        prepare(Path(__file__), self.out)
        self.assertIn("Типы склейки", (self.out / "progress.html").read_text(encoding="utf-8"))
        self.assertEqual(json.loads((self.out / "progress.json").read_bytes())["byType"], {})
        manifest = json.loads((self.out / "frozen.json").read_bytes())
        for name in ("blind/identify.py", "surfaces/models/mizhaev.json", "surfaces/models/rost-vigh.json"):
            self.assertIn("experiments/" + name, manifest)
        self.assertFalse((self.out / "results.sqlite3").exists())
        with self.assertRaises(FileExistsError):
            prepare(Path(__file__), self.out)

    @unittest.skipUnless(os.name == "nt", "Windows Job Objects")
    def test_paused_controller_never_starts_search(self):
        prepare(Path(__file__), self.out)
        for args in (["--pause"], []):
            subprocess.run(
                [sys.executable, "-B", str(self.out / "run.py"), *args], check=True, timeout=15
            )
            self.assertTrue((self.out / "pause.flag").exists())
        self.assertFalse((self.out / "results.sqlite3").exists())
        self.assertFalse((self.out / "worker.log").exists())
        p = json.loads((self.out / "progress.json").read_bytes())
        self.assertEqual((p["phase"], p["done"]), ("paused", 10000000))
