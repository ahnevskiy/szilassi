# One billion sets of eight planes in the background

**English** · [Русский](README.md) · [All notes](../../../README.md)

A standalone version of the controller for the [eight-plane series](../../../docs/en/blind.md) on Windows x64 with Python 3.11+ and OpenCL. It uses the [verified queue](../../../docs/en/blind-pipeline.md), runs without external services and stores everything in a separate directory. Windows Task Scheduler registration and submission of events to the lab notebook are disabled here.

## Setup and viewing progress

Run the following in PowerShell from the repository root.

~~~powershell
go build -o blind.exe ./cmd/blind
$dir = 'experiments/blind/replay/eight-billion'
python -B -m experiments.blind.background.prepare --exe .\blind.exe --out $dir
Start-Process "$dir/progress.html"
~~~

The new directory will contain a program snapshot, checksums and a page showing the initial state. Setup leaves the computation stopped. The directory must be new. Run the setup and pause test without a GPU using `python -B -m unittest experiments.blind.background.test_prepare`.

## Starting and controlling the run

From the same terminal, start the controller in the background.

~~~powershell
$python = (Get-Command python.exe).Source
Start-Process -FilePath $python -WorkingDirectory $dir -WindowStyle Hidden -ArgumentList '-B -X utf8 run.py'
~~~

The `progress.html` file refreshes every 15 seconds and shows only confirmed blocks. You may close the browser. To request a pause, run `python -B "$dir/run.py" --pause`. Once the page shows “Paused”, resume with the following command.

~~~powershell
Start-Process -FilePath $python -WorkingDirectory $dir -WindowStyle Hidden -ArgumentList '-B -X utf8 run.py --resume'
~~~

“Verified results” shows genus and gluing type. Percentages use the number of models as the denominator. One trial can yield multiple models. After a block is saved, the [face matching code](../identify.py) checks all relabellings using the vertices and edges of every face. The reference models play no role in selecting planes or searching.

The files `progress.json` and `complete.json` include `byGenus` alongside `byType`. The keys `mizhaev` and `rost-vigh` indicate matches to the two references. The `other` group (“No match”) needs separate analysis. Comparison failures appear in `unclassified` and the run log. An absent key means zero. On resumption the counters are reconstructed from the saved SQLite reports.

After rebooting, repeat the launch from the same directory with the same Python interpreter. The `--resume` option clears an explicit pause. A normal launch suffices after a failure. Locks prevent simultaneous writers. If no new blocks appear for five minutes, the controller terminates child processes via a Windows Job Object and restarts the run. After six unsuccessful retries or an integrity failure, inspect `history.log`, `worker.log` and `blocked.json`. The controller never automatically replaces the database with a backup.

## What the result includes

- Seed 2026122718, trials 10 001–1 000 010 000. The first 10 000 pilot numbers are excluded. The range 10 001–10 010 000 already contains 200 blocks of 50 000 with no hits. The [archive](archive.json) only needs the degenerate count for each block. The other fields of the original JSON can be reconstructed uniquely. Setup checks the SHA-256 digest of all 200 concatenated reports with LF endings. The new copy measures time only for the continuation.
- To recompute the first 10 million independently, run the command below **before setup**. Then add `--prefix-db experiments/blind/replay/first-10m.db` to the setup command for a byte-for-byte comparison. Omitting this flag uses the archived counters.
- The continuation processes 990 million trials starting at 10 010 001 without a genus restriction. Only new blocks go into `results.sqlite3`. The first hit is saved in `first8.json`, full reports containing models in `hits-*.json`, and the final summary in `complete.json`. The controller creates `backup.sqlite3` on pauses, on hits and periodically during the run.

~~~powershell
python -B -m experiments.blind.queue --exe .\blind.exe --db experiments/blind/replay/first-10m.db --faces 8 --seed 2026122718 --start 10001 --trials 10000000 --block-size 50000
~~~
