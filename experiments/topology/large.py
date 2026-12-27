"""Check the 59 reference maps and construct a bounded K15 subcatalog."""

import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path

HERE = Path(__file__).parent
ALPHABET = "0123456789abcde"


def unpack(line):
    return [tuple(ALPHABET.index(c) for c in tri) for tri in line.split()]


def spell(triangles):
    return " ".join(
        "".join(ALPHABET[i] for i in sorted(t)) for t in sorted(map(sorted, triangles))
    )


def arcs(t):
    a, b, c = t
    return ((a, b), (b, c), (c, a))


def catalog_key(n, triangles):
    """Check links, orientability and cyclic renumbering at every flag."""
    items = defaultdict(list)
    for i, t in enumerate(triangles):
        if len(set(t)) != 3 or not set(t) <= set(range(n)):
            raise ValueError("Invalid vertex triple")
        for a, b in arcs(t):
            items[tuple(sorted((a, b)))].append((i, a < b))
    if len(items) != comb(n, 2) or any(len(row) != 2 for row in items.values()):
        raise ValueError("Incorrect pair multiplicity")
    adjacent = defaultdict(list)
    for (i, u), (j, v) in items.values():
        for a, b in ((i, j), (j, i)):
            adjacent[a].append((b, u == v))
    stack, flip = [0], {0: False}
    while stack:
        i = stack.pop()
        for j, change in adjacent[i]:
            bit = flip[i] ^ change
            if j not in flip:
                flip[j] = bit
                stack.append(j)
            elif flip[j] != bit:
                raise ValueError("Nonorientable map")
    if len(flip) != len(triangles):
        raise ValueError("Disconnected map")
    links = [{} for _ in range(n)]
    for i, t in enumerate(triangles):
        a, b, c = t[::-1] if flip[i] else t
        for u, v, w in ((a, b, c), (b, c, a), (c, a, b)):
            links[u][v] = w
    words = []
    rotations = []
    for u in range(n):
        start = min(links[u])
        row = [start]
        while links[u][row[-1]] != start:
            row.append(links[u][row[-1]])
        if len(row) != n - 1:
            raise ValueError("Disconnected vertex link")
        rotations.append("".join(ALPHABET[j] for j in row))
        for order in (row, row[::-1]):
            for offset in range(n - 1):
                p = {v: i for i, v in enumerate([u] + order[offset:] + order[:offset])}
                words.append(spell(tuple(p[x] for x in t) for t in triangles))
    key = min(words)
    return key, words.count(key), rotations


def shift(i, k):
    return 5 * (i // 5) + (i + k) % 5


def orbit(t):
    return [tuple(shift(i, k) for i in t) for k in range(5)]


def arc_id(a, b):
    return 15 * (a // 5) + shift(b, -a % 5)


def cyclic15():
    """Enumerate a restricted collection only. All three 5-cycles are free."""
    choices = defaultdict(list)
    seen = set()
    for a, b, c in combinations(range(15), 3):
        for t in ((a, b, c), (a, c, b)):
            key = tuple(sorted(arc_id(i, j) for i, j in arcs(t)))
            if len(set(key)) != 3 or key in seen:
                continue
            seen.add(key)
            mask = sum(1 << k for k in key)
            rows = orbit(t)
            transitions = []
            # Only the links at 0, 5 and 10 need checking by symmetry.
            for row in rows:
                for k, v in enumerate(row):
                    if v % 5 == 0:
                        transitions.append((v // 5, row[(k + 1) % 3], row[(k + 2) % 3]))
            for k in key:
                choices[k].append((mask, rows, transitions))
    successor = [{} for _ in range(3)]

    def visit(used, triangles):
        if len(triangles) == 70:
            yield triangles
            return
        free = [k for k in choices if not used & (1 << k)]
        valid = min(
            ([choice for choice in choices[k] if not choice[0] & used] for k in free),
            key=len,
        )
        for mask, rows, changes in valid:
            for i, a, b in changes:
                successor[i][a] = b
            for i, a, b in changes:
                length = 1
                end = b
                while end != a and end in successor[i]:
                    end = successor[i][end]
                    length += 1
                if end == a and length < 14:
                    break
            else:
                yield from visit(used | mask, triangles + rows)
            for i, a, b in changes:
                del successor[i][a]

    yield from visit(0, [])


def run():
    words = set()
    automorphisms = Counter()
    for line in (HERE / "maps12.txt").read_text("ascii").splitlines():
        key, order, rotations = catalog_key(12, unpack(line))
        if not words:
            example = dict(
                originalCycles=rotations, automorphisms=order, canonicalTriples=key
            )
        words.add(key)
        automorphisms[str(order)] += 1
    if len(words) != 59 or sum(automorphisms.values()) != 59:
        raise ValueError("Changed K12 corpus")
    restricted = {}
    found = 0
    for tris in cyclic15():
        key, order, _ = catalog_key(15, tris)
        restricted[key] = order
        found += 1
        if found == 60:
            break
    return dict(
        maps12=dict(count=len(words), map1=example, automorphisms=automorphisms),
        sample15=dict(
            labelled=found,
            classes=len(restricted),
            maps=restricted,
            unrestrictedUpper=comb(comb(14, 3), 56),
        ),
    )


if __name__ == "__main__":
    data = run()
    print(data["maps12"])
    print({k: v for k, v in data["sample15"].items() if k != "maps"})
    path = HERE / "large.json"
    raw = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--write"]:
        path.write_text(raw, encoding="utf8")
    elif data != json.loads(path.read_text("utf8")):
        raise SystemExit("Results differ")
