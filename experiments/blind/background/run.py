"""Local custodian of one bounded, versioned search. Never writes research rows."""

import datetime as dt
import hashlib
import json
import os
import sqlite3
import sys
import time
import traceback
import zlib
from collections import Counter, deque
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not (ROOT / "frozen.json").is_file():
    raise SystemExit("Use prepare.py to create a detached run directory first.")
import display
import job

from experiments.blind.queue import _fingerprint, _lock, saved_prefix

DB = ROOT / "results.sqlite3"
PAUSE = ROOT / "pause.flag"
STOP = ROOT / "results.sqlite3.pause"
GOAL = 1_000_000_000
START = 10_010_001
SIZE = 50_000
SHA = json.loads((ROOT / "frozen.json").read_bytes())["blind-gpu.exe"]
PLAN = {
    "backend": "gpu",
    "faces": 8,
    "seed": 2026122718,
    "bound": 64,
    "genus": -1,
    "start": START,
    "trials": 990000000,
    "block_size": SIZE,
    "workers": 12,
    "processes": 3,
    "window": 4,
    "validation_only": True,
}
ARGS = ["--exe", "blind-gpu.exe", "--db", DB.name]
for key, value in PLAN.items():
    if key != "validation_only":
        ARGS.extend(["--" + key.replace("_", "-"), str(value)])


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def log(message):
    with open("history.log", "a", encoding="utf-8") as out:
        print(now(), message, file=out)


def replace(tmp, dest):
    for _ in range(10):
        try:
            os.replace(tmp, dest)
            return
        except PermissionError:
            time.sleep(0.12)
    os.replace(tmp, dest)


def save(name, value):
    body = (
        value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    )
    tmp = Path(name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        f.write(body)
        f.flush()
        os.fsync(f.fileno())
    replace(tmp, name)


def read(name):
    return json.loads(Path(name).read_bytes())


def verify_files():
    for path, digest in read("frozen.json").items():
        if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"source mismatch: {path}")
    if list(ROOT.glob(DB.name + ".*.failure.json")):
        raise ValueError("На диске сохранён блок с ошибкой независимой проверки.")


def reader():
    return sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True, timeout=10)


def backup():
    tmp = ROOT / "backup-next.sqlite3"
    with closing(reader()) as src, closing(sqlite3.connect(tmp)) as dest:
        src.backup(dest)
        if dest.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ValueError("bad backup")
    replace(tmp, ROOT / "backup.sqlite3")


class Progress:
    def __init__(self):
        prefix = read("prefix.json")
        self.p = {
            k: prefix[k]
            for k in (
                "seed",
                "first",
                "done",
                "hits",
                "found",
                "degenerate",
                "empty",
                "byGenus",
                "blocks",
                "device",
                "faces",
                "wall",
                "elapsed",
            )
        }
        if (
            self.p["first"] + self.p["done"] != START
            or self.p["seed"] != PLAN["seed"]
            or self.p["done"] != 10000000
            or self.p["blocks"] != 200
            or self.p["hits"] != 0
        ):
            raise ValueError("bad historical prefix")
        self.p.update(
            goal=GOAL,
            byType={},
            pid=os.getpid(),
            workerPid=None,
            recentRate=0,
            firstHitTrial=None,
            retries=0,
            sessionStarted=now(),
            lastBlock=None,
        )
        if Path("progress.json").exists():
            try:
                self.p["retries"] = int(read("progress.json").get("retries", 0))
            except (OSError, ValueError, AttributeError, TypeError) as exc:
                log(f"Cannot load old retry counter: {exc}")
        self.times = deque(maxlen=50)

    def show(self, phase, detail=""):
        self.p.update(phase=phase, updated=now(), detail=detail)
        for name, body in (("progress.json", self.p), ("progress.html", display.render(self.p))):
            try:
                save(name, body)
            except OSError as exc:
                log(f"{name} {exc}")

    def check_db(self):
        with closing(reader()) as db:
            if db.execute("PRAGMA quick_check").fetchone()[0] != "ok":
                raise ValueError("SQLite quick_check")
            conf, exe, fp = db.execute(
                "SELECT config,exe_sha,fingerprint FROM blind_plan WHERE id=1"
            ).fetchone()
            if json.loads(conf) != PLAN or exe != SHA or fp != _fingerprint(PLAN, SHA):
                raise ValueError("plan or executable mismatch")
            return saved_prefix(db, PLAN, SHA)

    def sync(self, initial=False):
        if not DB.exists():
            return False
        p = self.p
        first = p["first"] + p["done"]
        with closing(reader()) as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='blind_plan'").fetchone():
                return False
            for i, txt, blob in db.execute(
                "SELECT first,meta,report FROM blocks WHERE f=8 AND first>=? ORDER BY first",
                (first,),
            ):
                m = json.loads(txt)
                raw = zlib.decompress(blob)
                r = json.loads(raw)
                if (
                    i != p["first"] + p["done"]
                    or i != m["start"]
                    or m["trials"] != SIZE
                    or p["done"] + SIZE > GOAL
                    or m["exeSha256"] != SHA
                    or m["backend"] != "gpu"
                    or hashlib.sha256(raw).hexdigest() != m["sha256"]
                    or r["start"] != i
                    or r["trials"] != SIZE
                    or r["algorithm"] != "blind-planes-v1"
                    or any(r[k] != PLAN[k] for k in ("faces", "seed", "genus", "bound"))
                    or m["counts"] != r["counts"]
                    or sum(m["counts"].values()) != SIZE
                    or m["hits"] != len(r["hits"])
                    or sum(m["byGenus"].values()) != m["hits"]
                ):
                    raise ValueError(f"invalid block {i}")
                for key in ("degenerate", "empty", "found"):
                    p[key] += m["counts"][key]
                for key in ("hits", "elapsed", "wall"):
                    p[key] += m[key]
                p["blocks"] += 1
                p["done"] += SIZE
                p["byGenus"] = dict(Counter(p["byGenus"]) + Counter(m["byGenus"]))
                p.update(device=m["device"], driver=m["driver"], lastBlock=m["finished"])
                self.times.append(m["wall"])
                p["recentRate"] = SIZE * len(self.times) / sum(self.times)
                if m["hits"]:
                    display.add_types(p["byType"], r, log)
                    if p["firstHitTrial"] is None:
                        p["firstHitTrial"] = r["hits"][0]["trial"]
                    path = ROOT / f"hits-{i}.json"
                    if not path.exists():
                        save(path.name, raw.decode("utf-8"))
                    if not initial:
                        log(f"New hits at {i}: {m['hits']}")
                if not initial and (m["hits"] or p["blocks"] % 100 == 0 or p["blocks"] == 201):
                    log(f"done={p['done']} hits={p['hits']} rate={p['recentRate']:.1f}")
        if p["first"] + p["done"] == first:
            return False
        if p["hits"] and not Path("first8.json").exists():
            save("first8.json", dict(p, phase="running", updated=now(), detail=""))
        if not initial and (p["blocks"] % 200 == 0 or p["blocks"] == 201 or m["hits"]):
            self.backup()
        return True

    def backup(self):
        try:
            backup()
            log(f"Backup after {self.p['done']}")
        except (OSError, sqlite3.Error, ValueError) as exc:
            log(f"Backup failed: {exc}")

    def finish(self):
        if self.check_db() != (self.p["first"] + GOAL, self.p["hits"]):
            raise ValueError("final database counts disagree")
        self.backup()
        self.p["workerPid"] = None
        self.show("complete")
        save("complete.json", self.p)
        log(f"Completed {self.p['done']} hits={self.p['hits']}")

    def attempt(self):
        p = self.p
        verify_files()
        if DB.exists():
            self.check_db()
            self.sync(initial=True)
        if p["done"] == GOAL:
            return
        if PAUSE.exists():
            return
        self.show("starting")
        self.times.clear()
        with job.worker(ARGS + (["--resume"] if DB.exists() else [])) as proc:
            p["workerPid"] = proc.pid
            log(f"Worker pid={proc.pid} next={p['first'] + p['done']}")
            last = time.monotonic()
            while True:
                if PAUSE.exists() and not STOP.exists():
                    STOP.touch()
                if self.sync():
                    last = time.monotonic()
                    self.show("running", "Завершаем выданные блоки." if PAUSE.exists() else "")
                if proc.poll() is not None:
                    self.sync()
                    if proc.returncode:
                        raise RuntimeError(f"worker exit={proc.returncode}, see worker.log")
                    if not PAUSE.exists() and p["done"] != GOAL:
                        raise RuntimeError("incomplete worker exit")
                    return
                if time.monotonic() - last > 300:
                    raise TimeoutError("no new saved blocks for 5 minutes")
                time.sleep(1)

    def run(self):
        failures = 0
        while True:
            before = self.p["done"]
            try:
                self.attempt()
                self.p["workerPid"] = None
                if self.p["done"] == GOAL:
                    self.finish()
                elif PAUSE.exists():
                    if DB.exists():
                        self.backup()
                    self.show("paused")
                    log(f"Paused done={self.p['done']}")
                return 0
            except Exception as exc:  # noqa: BLE001 - supervise any worker or transport error.
                log(traceback.format_exc())
                self.p["workerPid"] = None
                failures = 1 if self.p["done"] > before else failures + 1
                invalid = isinstance(exc, (ValueError, zlib.error)) or list(
                    ROOT.glob(DB.name + ".*.failure.json")
                )
                if invalid or failures > 6:
                    self.show("error", str(exc)[:300])
                    save("blocked.json", self.p)
                    return 2
                self.p["retries"] += 1
                delay = min(180, 10 * 2 ** (failures - 1))
                self.show("retry", f"Повтор через {delay} с. {str(exc)[:180]}")
                for _ in range(delay):
                    if PAUSE.exists():
                        break
                    time.sleep(1)


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--pause", action="store_true")
    action.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    os.chdir(ROOT)
    if Path("complete.json").exists():
        return 0
    if Path("blocked.json").exists():
        raise SystemExit("Blocked. Inspect history.log before taking any action.")
    if args.pause:
        PAUSE.touch()
        if DB.exists():
            STOP.touch()
        return 0
    with _lock(Path("supervisor.lock")):
        if args.resume:
            PAUSE.unlink(missing_ok=True)
        log(f"Supervisor pid={os.getpid()}")
        state = Progress()
        if not job.api.SetThreadExecutionState(0x80000001):
            log("No standby override, relying on OS power plan")
        try:
            return state.run()
        finally:
            job.api.SetThreadExecutionState(0x80000000)


if __name__ == "__main__":
    try:
        result = main()
    except Exception:
        log(traceback.format_exc())
        raise
    sys.exit(result)
