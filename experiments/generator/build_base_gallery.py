"""Refresh the embedded data of docs/base-shapes.html from the base catalogue."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[1] / "docs" / "base-shapes.html"
START = '<script id="catalog" type="application/json">'
END = "</script>"


def gallery(catalog):
    # The exact geometric audit is separate. Here only identical ordered
    # coordinates are collapsed, retaining every source and tilt resolution.
    seen = {}
    controls = []
    for group in catalog:
        for index, flat, _ in group["rows"]:
            if len(flat) != 12 or not all(type(v) is int for v in flat):
                raise ValueError("expected six integer points")
            source = group["source"]
            if source == "tiny":
                controls.append([flat, [["tiny", None, group["grid"], group["levels"], index]]])
            else:
                seen.setdefault(tuple(flat), []).append(
                    [source, group["seed"], group["grid"], group["levels"], index]
                )
    if len(controls) != 1:
        raise ValueError("expected one small-grid control")
    controls.insert(0, [[1, 3, 0, 3, -1, 2, -1, -3, 0, -3, 1, -2],
                        [["fixed", None, None, 25, None]]])
    return list(seen.items()) + controls


def main():
    rows = gallery(json.loads((HERE / "base-catalog.json").read_text(encoding="utf-8")))
    page = PAGE.read_text(encoding="utf-8")
    if page.count(START) != 1:
        raise ValueError("expected one catalogue marker")
    head, tail = page.split(START)
    _, foot = tail.split(END, 1)
    payload = ",\n".join(json.dumps(row, separators=(",", ":")) for row in rows)
    payload = payload.replace("<", r"\u003c")
    PAGE.write_text(head + START + "[\n" + payload + "\n]" + END + foot,
                    encoding="utf-8", newline="\n")
    print(f"{len(rows) - 2} distinct contours and two controls in {PAGE.name}")


if __name__ == "__main__":
    main()
