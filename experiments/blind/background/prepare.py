"""Create an isolated snapshot of the eight-plane continuation. No search is started."""

import argparse
import datetime as dt
import hashlib
import json
import shutil
import sqlite3
import zlib
from contextlib import closing
from pathlib import Path

from .display import render

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ARCHIVE_SHA = "a7e0c7508c2f410dd258766d60ca07c9d6f61ea4ddf0e75bfb20db9f87ceaba5"
SOURCES = (
    "blind/identify.py",
    "blind/verify.py",
    "blind/queue.py",
    "blind/pipeline.py",
    "blind/stream.py",
    "surfaces/verify.py",
    "surfaces/models/mizhaev.json",
    "surfaces/models/rost-vigh.json",
)


def prefix(db_path=None):
    """The first 200 reports have no models, so only the degenerate counts vary."""
    archive = json.loads((HERE / "archive.json").read_bytes())
    counts = archive.pop("degenerateByBlock")
    expected = {
        "algorithm": "blind-planes-v1",
        "seed": 2026122718,
        "faces": 8,
        "first": 10001,
        "trials": 10000000,
        "blockSize": 50000,
        "bound": 64,
        "genus": -1,
        "hits": 0,
        "reportsSha256": ARCHIVE_SHA,
    }
    if (
        archive != expected
        or len(counts) != 200
        or any(type(n) is not int or not 0 <= n <= 50000 for n in counts)
    ):
        raise ValueError("Invalid archive")
    rows = []
    digest = hashlib.sha256()
    for block, n in enumerate(counts):
        start = 10001 + block * 50000
        report = {
            "algorithm": archive["algorithm"],
            "seed": archive["seed"],
            "faces": 8,
            "bound": 64,
            "start": start,
            "trials": 50000,
            "genus": -1,
            "counts": {"degenerate": n, "empty": 50000 - n, "found": 0},
            "hits": [],
        }
        raw = (json.dumps(report, separators=(",", ":")) + "\n").encode()
        digest.update(raw)
        rows.append((start, raw))
    if digest.hexdigest() != ARCHIVE_SHA:
        raise ValueError("Historical report checksum mismatch")
    if db_path is not None:
        with closing(sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            cursor = db.execute("SELECT first,report FROM blocks WHERE f=8 ORDER BY first")
            for start, raw in rows:
                row = cursor.fetchone()
                if not row or row[0] != start or zlib.decompress(row[1]) != raw:
                    raise ValueError(f"Different or absent historical report at {start}")
            if cursor.fetchone() is not None:
                raise ValueError("Unexpected additional eight-plane blocks")
    return {
        "seed": archive["seed"],
        "first": archive["first"],
        "faces": 8,
        "done": 10000000,
        "hits": 0,
        "found": 0,
        "degenerate": sum(counts),
        "empty": 10000000 - sum(counts),
        "byGenus": {},
        "blocks": len(rows),
        "device": "OpenCL",
        "wall": 0,
        "elapsed": 0,
        "reportsSha256": ARCHIVE_SHA,
    }


def write_json(path, data):
    path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


def prepare(exe, out, db_path=None):
    history = prefix(db_path)
    if not exe.is_file():
        raise FileNotFoundError(exe)
    out.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(exe, out / "blind-gpu.exe")
    for name in ("run.py", "job.py", "worker.py", "display.py"):
        shutil.copyfile(HERE / name, out / name)
    for name in SOURCES:
        rel = Path("experiments") / name
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / rel, out / rel)
    write_json(out / "prefix.json", history)
    manifest = {
        f.relative_to(out).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
        for f in sorted(out.rglob("*"))
        if f.is_file()
    }
    initial = dict(
        history,
        byType={},
        phase="paused",
        updated=dt.datetime.now().astimezone().isoformat(),
        goal=1000000000,
        detail="Архив проверен. Для старта запустите python -B run.py.",
    )
    write_json(out / "progress.json", initial)
    (out / "progress.html").write_bytes(render(initial).encode())
    (out / "history.log").write_bytes(b"")
    # Write the required manifest last. An interrupted preparation cannot run.
    write_json(out / "frozen.json", manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, required=True, help="Local build of cmd/blind")
    parser.add_argument(
        "--out", type=Path, required=True, help="New directory for all runtime files"
    )
    parser.add_argument(
        "--prefix-db", type=Path, help="Optionally compare a fresh ten-million trial run"
    )
    options = parser.parse_args()
    prepare(options.exe, options.out, options.prefix_db)
    print(options.out / "progress.html")
