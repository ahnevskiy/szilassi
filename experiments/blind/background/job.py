"""The supervisor owns the job. Its children cannot outlive a failure or timeout."""

import ctypes as c
import subprocess as sp
import sys
from contextlib import contextmanager
from ctypes import wintypes as w
from pathlib import Path

api = c.WinDLL("kernel32", use_last_error=True)
api.CreateJobObjectW.restype = w.HANDLE
api.CreateJobObjectW.argtypes = [c.c_void_p, w.LPCWSTR]
api.SetInformationJobObject.argtypes = [w.HANDLE, c.c_int, c.c_void_p, w.DWORD]
api.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
api.CloseHandle.argtypes = [w.HANDLE]
api.SetThreadExecutionState.argtypes = [w.DWORD]
api.SetThreadExecutionState.restype = w.DWORD
PY = Path(sys.executable).with_name("python.exe")


class Limits(c.Structure):
    _fields_ = [
        ("time", c.c_longlong * 2),
        ("flags", w.DWORD),
        ("working_set", c.c_size_t * 2),
        ("process_limit", w.DWORD),
        ("affinity", c.c_size_t),
        ("priority", w.DWORD),
        ("scheduling", w.DWORD),
        ("io_counters", c.c_ulonglong * 6),
        ("memory", c.c_size_t * 4),
    ]


@contextmanager
def worker(args):
    job = api.CreateJobObjectW(None, None)
    if not job:
        raise c.WinError(c.get_last_error())
    p = None
    try:
        limits = Limits()
        limits.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not api.SetInformationJobObject(job, 9, c.byref(limits), c.sizeof(limits)):
            raise c.WinError(c.get_last_error())
        with open("worker.log", "ab", buffering=0) as output:
            p = sp.Popen(
                [str(PY), "-u", "-X", "utf8", "-B", "worker.py", *args],
                stdin=sp.PIPE,
                stdout=output,
                stderr=sp.STDOUT,
                creationflags=sp.CREATE_NO_WINDOW | sp.BELOW_NORMAL_PRIORITY_CLASS,
            )
            if not api.AssignProcessToJobObject(job, int(p._handle)):
                raise c.WinError(c.get_last_error())
            p.stdin.write(b"1")
            p.stdin.close()
            yield p
    finally:
        if p is not None and not p.stdin.closed:
            p.stdin.close()
        api.CloseHandle(job)
        if p is not None:
            p.wait(timeout=20)
