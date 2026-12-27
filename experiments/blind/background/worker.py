"""Wait until the parent has assigned this process to its Windows job."""

if __name__ == "__main__":
    import sys

    if sys.stdin.buffer.read(1) != b"1":
        raise SystemExit(4)
    from experiments.blind.queue import main

    main()
