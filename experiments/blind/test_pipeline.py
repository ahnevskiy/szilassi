"""Exercise ordered delivery and durable checkpoints without a search device."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
from threading import Event
import unittest
from unittest.mock import patch
import zlib

from . import pipeline
from .pipeline import Pipeline, commit_block, open_db
from .verify import arrangement, draw_planes


CONFIG = dict(faces=7, seed=2026122717)


class Archive:
    """Slice the pilot around its first success, at trial 285."""

    args = ["blind", "-faces", "7", "-seed", str(CONFIG["seed"]), "-backend", "gpu", "-stream"]
    sha256, device, driver = "a"*64, "replay", "offline"

    def __init__(self):
        self.report = json.loads(Path(__file__).with_name("seven.json").read_bytes())
        self.requests = []
        self.raw = {}
        self.failed = self.corrupt = self.pause_at = None
        self.paused = Event()

    def block(self, *, start, trials):
        self.requests.append((start, trials))
        if start == self.failed:
            raise RuntimeError("device disconnected")
        if start == self.pause_at:
            self.paused.set()
        end = start + trials
        hits = [h for h in self.report["hits"] if start <= h["trial"] < end]
        found = len({h["trial"] for h in hits})
        bad = sum(arrangement(draw_planes(CONFIG["seed"], t, 7, 64)) is None
                  for t in range(start, end))
        counts = dict(found=found, empty=trials-found-bad, degenerate=bad)
        report = dict(self.report, start=start, trials=trials, hits=hits, counts=counts)
        if start == self.corrupt:
            report["hits"] = [dict(hits[0], planes=[])]
        raw = json.dumps(report).encode() + b"\n"
        self.raw[start] = raw
        return raw, "elapsed=790µs dispatch=300µs"


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.stream = Archive()

    def test_spawn_and_reuse(self):
        params = dict(CONFIG, start=282, trials=7, block_size=3)
        with Pipeline(processes=2, window=3) as pipe:
            for _ in range(2):
                rows = list(pipe.run(self.stream, **params))
                self.assertEqual([(m["start"], m["trials"]) for m, _ in rows],
                                 [(282, 3), (285, 3), (288, 1)])
                self.assertEqual([m["byGenus"] for m, _ in rows], [{}, {"1": 1}, {}])
                for meta, payload in rows:
                    raw = self.stream.raw[meta["start"]]
                    self.assertEqual(zlib.decompress(payload), raw)
                    self.assertEqual(meta["sha256"], hashlib.sha256(raw).hexdigest())
                    self.assertAlmostEqual(meta["elapsed"], 0.00079)
                    self.assertEqual(meta["args"], self.stream.args[:-1] + [
                        "-start", str(meta["start"]), "-trials", str(meta["trials"])])

    def test_window_counts_queued_requests_too(self):
        with Pipeline(processes=0, window=2) as pipe:
            with patch.object(pipe._producer, "submit", wraps=pipe._producer.submit) as submit:
                rows = pipe.run(self.stream, **CONFIG, start=283, trials=5, block_size=1)
                for consumed, _ in enumerate(rows):
                    self.assertEqual(submit.call_count, min(5, consumed+2))
                self.assertEqual(len(self.stream.requests), 5)

    def test_pause_drains_issued_blocks_only(self):
        params = dict(CONFIG, start=283, trials=10, block_size=2, stop=self.stream.paused.is_set)
        self.stream.pause_at = 285
        with Pipeline(processes=0, window=4) as pipe:
            rows = list(pipe.run(self.stream, **params))
            self.assertEqual([m["start"] for m, _ in rows], [283, 285])
            self.assertEqual(list(pipe.run(self.stream, **params)), [])
            self.assertEqual(self.stream.requests, [(283, 2), (285, 2)])
            self.stream.paused.clear()
            rows = list(pipe.run(self.stream, **dict(params, start=287, trials=6)))
            self.assertEqual([m["start"] for m, _ in rows], [287, 289, 291])

    def unordered_workers(self):
        # A barrier makes 286 finish before 285 without relying on process
        # scheduling or sleeps. Keep the actual geometry and compression.
        completed = Event()
        validate = pipeline._validate

        def delayed(raw, expected, validation_only):
            if expected["start"] == 285:
                self.assertTrue(completed.wait(5), "trial 286 did not run in parallel")
            result = validate(raw, expected, validation_only)
            if expected["start"] == 286:
                completed.set()
            return result

        self.enterContext(patch.object(pipeline, "_validate", delayed))
        self.enterContext(patch.object(pipeline, "ProcessPoolExecutor",
                                       lambda max_workers, **kw: ThreadPoolExecutor(max_workers)))
        return self.enterContext(Pipeline(processes=2, window=3))

    def test_out_of_order_validation(self):
        pipe = self.unordered_workers()
        rows = pipe.run(self.stream, **CONFIG, start=284, trials=3, block_size=1)
        self.assertEqual([meta["start"] for meta, _ in rows], [284, 285, 286])

    def test_failed_validation_preserves_prefix_and_resume(self):
        pipe = self.unordered_workers()
        path = Path(self.enterContext(tempfile.TemporaryDirectory())) / "test.sqlite3"
        errors = []
        self.stream.corrupt = 285
        with closing(open_db(path)) as db:
            with self.assertRaisesRegex(ValueError, "285.*planes disagree"):
                for meta, payload in pipe.run(self.stream, **CONFIG, start=284, trials=3,
                                              block_size=1, on_failure=lambda *a: errors.append(a)):
                    commit_block(db, 7, meta, payload)
        self.assertEqual(errors, [(285, self.stream.raw[285])])
        self.stream.corrupt = None
        with closing(open_db(path)) as db:
            records = db.execute("SELECT first, meta FROM blocks").fetchall()
            self.assertEqual([first for first, _ in records], [284])
            first, data = records[0]
            cursor = first + json.loads(data)["trials"]
            for meta, payload in pipe.run(self.stream, **CONFIG, start=cursor, trials=287-cursor,
                                          block_size=1):
                commit_block(db, 7, meta, payload)
            self.assertEqual(self.stream.requests[-2:], [(285, 1), (286, 1)])
            self.assertEqual(db.execute("SELECT first FROM blocks ORDER BY first").fetchall(),
                             [(284,), (285,), (286,)])

    def test_device_failure(self):
        self.stream.failed = 285
        with Pipeline(processes=0, window=3) as pipe:
            rows = pipe.run(self.stream, **CONFIG, start=284, trials=3, block_size=1)
            self.assertEqual(next(rows)[0]["start"], 284)
            with self.assertRaisesRegex(RuntimeError, "device disconnected"):
                next(rows)
            self.assertEqual(list(rows), [])
            self.assertEqual(self.stream.requests, [(284, 1), (285, 1)])
            rows = pipe.run(Archive(), **CONFIG, start=285, trials=2, block_size=1)
            self.assertEqual([m["start"] for m, _ in rows], [285, 286])

    def test_duplicate_commit_cannot_overwrite(self):
        with closing(open_db(":memory:")) as db, Pipeline(processes=0, window=1) as pipe:
            (meta, data), = pipe.run(self.stream, **CONFIG, start=285, trials=1, block_size=1)
            commit_block(db, 7, meta, data)
            with self.assertRaises(sqlite3.IntegrityError):
                commit_block(db, 7, dict(meta, hits=0), b"replacement")
            (stored, blob), = db.execute("SELECT meta, report FROM blocks")
            self.assertEqual((json.loads(stored), blob), (meta, data))


if __name__ == "__main__":
    unittest.main()
