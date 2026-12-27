"""Bounded blind search and exact validation. Only the consumer writes SQLite."""

from collections import deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import ExitStack
from datetime import datetime
import hashlib
import json
import multiprocessing
import re
import sqlite3
from threading import Event
from time import perf_counter
import zlib

from .verify import LAST_TRIAL, check, unique


def open_db(path):
    db = sqlite3.connect(path, timeout=30)
    try:
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=FULL")
        db.execute("""CREATE TABLE IF NOT EXISTS blocks(
                   f INTEGER, first INTEGER, meta TEXT NOT NULL, report BLOB NOT NULL,
                   PRIMARY KEY(f, first))""")
    except BaseException:
        db.close()
        raise
    return db


def commit_block(db, faces, meta, zipped):
    """The first writer wins. Never replace an already committed range."""
    with db:
        db.execute("INSERT INTO blocks(f,first,meta,report) VALUES(?,?,?,?)",
                   (faces, meta["start"], json.dumps(meta, separators=(",", ":")), zipped))


def _elapsed(line):
    value = line.split()[0].removeprefix("elapsed=")
    units = {"h": 3600, "m": 60, "s": 1, "ms": 1e-3, "µs": 1e-6, "ns": 1e-9}
    parts = re.findall(r"(\d+(?:\.\d+)?)([a-zµ]+)", value)
    if not parts or "".join(n+u for n, u in parts) != value:
        raise ValueError(f"invalid search time {line!r}")
    return sum(float(n) * units[u] for n, u in parts)


def _validate(raw, expected, validation_only):
    # A whole trial, including every embedding and duplicate check, always
    # belongs to one worker. Workers never open the database or the GPU.
    started = perf_counter()
    report = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(report, dict) or any(report.get(k) != v for k, v in expected.items()):
        raise ValueError("unexpected configuration or trial range")
    verified = check(report, validation_only=validation_only)
    meta = dict(counts=report["counts"], hits=verified["verifiedHits"],
                byGenus=verified["byGenus"], sha256=hashlib.sha256(raw).hexdigest(),
                verifySeconds=perf_counter()-started)
    return meta, zlib.compress(raw, 3)


class Pipeline:
    """One sequential search stream, independent validators, ordered output.

    window includes every requested block not yet returned to the consumer.
    The inline path (processes=0, window=1) is also the sequential control.
    The caller owns the stream and must keep it open until the pipeline exits.
    """

    def __init__(self, *, processes=3, window=4, validation_only=True):
        if processes < 0 or window < 1:
            raise ValueError("expected nonnegative processes and a positive window")
        self.processes = processes
        self.window = window
        self.validation_only = validation_only
        self._active = False
        self._stack = None

    def __enter__(self):
        if self._stack is not None:
            raise RuntimeError("pipeline already open")
        with ExitStack() as stack:
            # Spawn even on Unix: children must not inherit SQLite/WAL or device handles.
            self._pool = stack.enter_context(ProcessPoolExecutor(
                max_workers=self.processes, mp_context=multiprocessing.get_context("spawn")
            )) if self.processes else None
            self._producer = stack.enter_context(ThreadPoolExecutor(max_workers=1))
            self._stack = stack.pop_all()
        return self

    def __exit__(self, *exc):
        stack, self._stack = self._stack, None
        stack.close()

    def run(self, stream, *, faces, seed, start, trials, block_size, bound=64,
            genus=-1, stop=None, on_failure=None):
        """Yield checked (metadata, compressed JSON) in input order.

        A pause prevents new requests and drains the already issued prefix.
        On failure, on_failure(first, raw) can save the offending bytes.
        No later block is yielded, even if its verifier has already finished.
        """
        if self._stack is None or self._active:
            raise RuntimeError("use a single run at a time in a Pipeline context")
        end = start + trials
        if not (1 <= start < end <= LAST_TRIAL+1 and block_size > 0):
            raise ValueError("invalid trial range or block size")
        pending = deque()
        stopped = Event()
        settings = dict(faces=faces, seed=seed, bound=bound, genus=genus)
        args = stream.args
        backend = args[args.index("-backend")+1] if "-backend" in args else "gpu"

        def acquire(request):
            # This is the only thread allowed to call the stream. Check the
            # pause flag just before dispatch, including already queued tasks.
            if stopped.is_set() or (stop and stop()):
                stopped.set()
                return None
            try:
                raw, line = stream.block(**request)
                expected = {**settings, **request}
                future = (self._pool.submit(_validate, raw, expected, self.validation_only)
                          if self._pool else None)
            except BaseException:
                stopped.set()
                raise
            return raw, line, expected, future

        self._active = True
        previous = perf_counter()
        try:
            while start < end or pending:
                while start < end and len(pending) < self.window and not stopped.is_set():
                    req = dict(start=start, trials=min(block_size, end-start))
                    pending.append((req, self._producer.submit(acquire, req)))
                    start += req["trials"]
                if not pending:
                    break
                request, ticket = pending.popleft()
                result = ticket.result()
                if result is None:
                    break
                raw, line, expected, future = result
                try:
                    meta, payload = (future.result() if future is not None
                                     else _validate(raw, expected, self.validation_only))
                    elapsed = _elapsed(line)
                except Exception as exc:
                    if on_failure is not None:
                        on_failure(request["start"], raw)
                    raise ValueError(f"trial block {request['start']}: {exc}") from exc
                now = perf_counter()
                # Inter-delivery time, not the latency of this individual job.
                # Summing the latter would count overlapping work multiple times.
                replay = [a for a in args if a != "-stream"]
                replay += ["-start", str(request["start"]), "-trials", str(request["trials"])]
                meta.update(**request, elapsed=elapsed, wall=now-previous,
                            finished=datetime.now().astimezone().isoformat(timespec="seconds"),
                            args=replay, streamArgs=args, request=request, diagnostics=line,
                            backend=backend, exeSha256=stream.sha256, device=stream.device,
                            driver=stream.driver, pipeline=dict(processes=self.processes,
                            window=self.window, validationOnly=self.validation_only))
                previous = now
                yield meta, payload
        finally:
            stopped.set()
            for _, ticket in pending:
                if not ticket.cancel() and ticket.exception() is None:
                    result = ticket.result()
                    if result is not None and result[3] is not None:
                        result[3].cancel()
            self._active = False
