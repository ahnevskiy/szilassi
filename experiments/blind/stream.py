"""Single-owner transport for the Go blind search, one JSON line per block."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


_INIT = re.compile(r'gpu=("(?:[^"\\]|\\.)*") driver=("(?:[^"\\]|\\.)*") init=\S+')
_STATS = r"elapsed=\S+ degenerate=\d+ empty=\d+ found=\d+ hits=\d+"
_GPU_STATS = r" dispatch=\S+ candidates=\d+ unknown=\d+ overflow=\d+"


class SearchStream:
    """Keep the CLI alive across requests. Only the producer owns these pipes.

    block() preserves the Go report bytes for hashing and verification by a
    separate worker. An interrupted or malformed exchange closes the stream.
    """

    def __init__(self, exe, *, faces, seed, bound=64, genus=-1, workers=12,
                 backend="gpu", trace=False, expected_sha256=None):
        path = Path(exe).resolve(strict=True)
        with path.open("rb") as fp:
            self.sha256 = hashlib.file_digest(fp, "sha256").hexdigest()
        if expected_sha256 is not None and self.sha256 != expected_sha256.lower():
            raise ValueError(f"{path.name}: unexpected executable SHA-256 {self.sha256}")
        if backend not in ("cpu", "gpu"):
            raise ValueError(f"unknown search backend {backend!r}")
        self.args = [path.name, "-faces", str(faces), "-seed", str(seed),
                     "-bound", str(bound), "-genus", str(genus),
                     "-workers", str(workers), "-backend", backend]
        if trace:
            self.args.append("-trace")
        self.args.append("-stream")
        self.init = self.device = self.driver = ""
        self._stats = re.compile(_STATS + (_GPU_STATS if backend == "gpu" else ""))
        flags = 0
        if os.name == "nt":
            flags = subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS
        self._proc = subprocess.Popen(
            self.args, executable=str(path), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, creationflags=flags)
        self.pid = self._proc.pid
        if backend == "gpu":
            try:
                self.init = self._line()
                match = _INIT.fullmatch(self.init)
                if not match:
                    raise RuntimeError(f"GPU initialization failed: {self.init}")
                self.device, self.driver = map(json.loads, match.groups())
            except BaseException:
                self._shutdown()
                raise

    def _line(self):
        return self._proc.stderr.readline().decode("utf-8", "replace").rstrip("\r\n")

    def block(self, start, trials):
        """Return (raw JSON including LF, diagnostic line without LF)."""
        proc = self._proc
        if proc is None:
            raise RuntimeError("search stream is closed")
        request = json.dumps(dict(start=start, trials=trials), separators=(",", ":"))
        try:
            proc.stdin.write(request.encode("ascii") + b"\n")
            proc.stdin.flush()
            # The CLI writes a short status line before the potentially
            # large report. Reading stdout first can hang on a CLI error.
            log = self._line()
            if not self._stats.fullmatch(log):
                raise RuntimeError(f"search at {start}: {log or 'missing diagnostic'}")
            raw = proc.stdout.readline()
            if not raw.startswith(b"{") or not raw.endswith(b"}\n"):
                raise RuntimeError(f"incomplete search report at {start}")
            return raw, log
        except BaseException:
            self._shutdown()
            raise

    def _shutdown(self):
        proc, self._proc = self._proc, None
        if proc is None:
            return 0, b"", b""
        # Close stdin and drain both pipes before waiting. A failed OpenCL
        # build can leave multiple pipe buffers of compiler output on stderr.
        try:
            out, err = proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate()
        return proc.returncode, out, err

    def close(self):
        status, out, err = self._shutdown()
        if status or out or err:
            detail = err.decode("utf-8", "replace").strip()
            raise RuntimeError(f"unexpected end of search stream (exit {status}): {detail}")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            self.close()
        else:
            self._shutdown()
