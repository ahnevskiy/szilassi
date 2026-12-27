"""Independent check for F=6 on a torus, using only the standard library.

Run: python -B experiments/topology/audit.py

This implementation neither imports nor reads small.py or charts.py.
It fixes the complementary pairs of the four-valent vertices, orients
polygon boundaries directly, and uses circuit signs in a rank-two Gale
configuration. See the accompanying argument for the geometric hypotheses.
"""

from collections import Counter
from itertools import combinations, permutations, product

F = tuple(range(6))
PAIRS = tuple(combinations(F, 2))
TRIPLES = tuple(combinations(F, 3))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def parts(v):
    return tuple(i for i in F if i not in v)


def pairings(row):
    """Match two or four different occurrences of a common line."""
    if len(row) == 2:
        return [(tuple(row),)]
    require(len(row) == 4, "bad pair multiplicity")
    return [
        ((row[0], row[i]), tuple(x for x in row[1:] if x != row[i]))
        for i in range(1, 4)
    ]


def possible_degrees(d):
    # The excess over degree 3 is 3-d. At most one degree exceeds 4,
    # so a repeated triple would
    # have a full-rank occurrence at one of its two vertices.
    V = 9 + d
    for high in product(range(4), repeat=3):
        q, r, s = high  # counts of degrees 4,5,6
        if q + 2 * r + 3 * s != 3 - d:
            continue
        low = V - q - r - s
        if low + 4 * q + 10 * r + 20 * s > 20:
            continue
        # A trivalent vertex outside a given five-face link must use
        # the remaining face, which has at most 5+d sides.
        if r and low > 5 + d:
            continue
        yield high


def orientable(vertices, edges):
    """Every face must trace one simple polygon. Reverse entire cycles as needed."""
    signs = {}
    for f in F:
        around = {i: [] for i, v in enumerate(vertices) if f in v}
        for u, v in edges:
            if u in around and v in around:
                around[u].append(v)
                around[v].append(u)
        require(all(len(a) == 2 for a in around.values()), "face degree")
        first = min(around)
        prev, cur = first, around[first][0]
        walked = set()
        while prev not in walked:
            walked.add(prev)
            k = min(prev, cur), max(prev, cur)
            signs.setdefault(k, []).append((f, prev < cur))
            prev, cur = cur, next(z for z in around[cur] if z != prev)
        if prev != first or len(walked) != len(around):
            return False
    require(all(len(s) == 2 for s in signs.values()), "two incident faces")
    constraints = [(i, j, a == b) for ((i, a), (j, b)) in signs.values()]
    return any(
        all((flip[i] != flip[j]) == opposed for i, j, opposed in constraints)
        for flip in product((False, True), repeat=6)
        if not flip[0]
    )


def generate(d, high):
    """Fixed high vertices. The missing diagonal pairs encode the 4-cycles."""
    allowed = [t for t in TRIPLES if not any(set(t) <= set(v) for v in high)]
    masks = {v: set(combinations(v, 2)) for v in high + tuple(allowed)}
    for low in combinations(allowed, 6 + 2 * d):
        vertices = high + low
        occ = {e: [] for e in PAIRS}
        for i, v in enumerate(vertices):
            for e in masks[v]:
                occ[e].append(i)
        if any(len(row) < 2 or len(row) > 4 for row in occ.values()):
            continue
        for diagonals in product(*(pairings(v) for v in high)):
            slots = {e: row.copy() for e, row in occ.items()}
            for i, pairs in enumerate(diagonals):
                for pair in pairs:
                    slots[pair].remove(i)
            if any(len(row) not in (2, 4) for row in slots.values()):
                continue
            for choices in product(*(pairings(row) for row in slots.values())):
                edges = sorted((u, v) for pairs in choices for u, v in pairs)
                require(len(set(edges)) == 15 + d, "repeated endpoints")
                if orientable(vertices, edges):
                    yield vertices, edges


def representatives(d):
    """Use only the stabilizer of the chosen high-vertex set."""
    require(list(possible_degrees(d)) == [(3 - d, 0, 0)], "degree search")
    high = tuple(parts((2 * i, 2 * i + 1)) for i in range(3 - d))
    seen = set()
    for vertices, edges in generate(d, high):

        def key(p):
            codes = [sum(1 << p[f] for f in v) for v in vertices]
            return tuple(
                sorted(
                    (min(codes[u], codes[v]), max(codes[u], codes[v])) for u, v in edges
                )
            )

        if key(F) in seen:
            continue
        yield vertices, edges
        for p in permutations(F):
            if all(tuple(sorted(p[f] for f in t)) in high for t in high):
                seen.add(key(p))


def orders():
    """Circular weak orders of unoriented directions. Fix label 0 and reflection."""
    for size in range(2, 7):
        for rest in product(range(size), repeat=5):
            slope = (0,) + rest
            if len(set(slope)) == size and slope <= tuple(-i % size for i in slope):
                yield slope


def circuits(vertices, slope):
    # Reorient and rescale rows so all Gale columns have the form (1,s).
    # At a vertex, the six plane evaluations give a dependence among
    # the columns outside the vertex. It is unique up to nonzero scale.
    values = []
    supports = set()
    for v in vertices:
        row = [0] * 6
        rest = parts(v)
        if len(rest) == 2:
            i, j = rest
            if slope[i] != slope[j]:
                return None
            row[i], row[j] = 1, -1
        else:
            i, j, k = rest
            row[i], row[j], row[k] = (
                slope[j] - slope[k],
                slope[k] - slope[i],
                slope[i] - slope[j],
            )
        support = tuple(f for f in F if row[f])
        # Every incident triple must be independent. With a 4-link,
        # no third label may have the same direction as its complement.
        if not support or support in supports:
            return None
        if len(v) == 4 and any(slope[f] == slope[rest[0]] for f in v):
            return None
        supports.add(support)
        require(sum(row) == sum(x * t for x, t in zip(row, slope)) == 0, "dependence")
        values.append(row)
    return values


def possibilities(vertices, edges, values, count):
    """Scalar checks only. Each vertex receives either sign for its evaluation row."""
    incidence = [set(v) for v in vertices]
    on = {
        e: [i for i, v in enumerate(values) if not v[e[0]] and not v[e[1]]]
        for e in PAIRS
    }
    line = {(u, v): tuple(sorted(incidence[u] & incidence[v])) for u, v in edges}

    def split(i, j, f):
        # The two entries have opposite signs exactly for this relative flip.
        require(values[i][f] * values[j][f], "non-transversal comparison")
        return i, j, values[i][f] * values[j][f] > 0

    def middle(i, j, k):
        # Test j between i and k. Any plane through j transverse to the
        # common line will do. Three independent normals ensure one exists.
        f = next(f for f in vertices[j] if values[i][f] and values[k][f])
        return split(i, k, f)

    forbidden = set()
    endpoint_tests = []
    for u, v in edges:
        for t in on[line[u, v]]:
            if t not in (u, v):
                forbidden.add(middle(u, t, v))
                endpoint_tests.append((middle(t, u, v), middle(t, v, u)))
    crossings = []
    for uv, ab in combinations(edges, 2):
        u, v = uv
        a, b = ab
        if len({u, v, a, b}) < 4:
            continue
        left, right = set(line[uv]), set(line[ab])
        if len(left & right) != 1:
            continue
        (f,) = right - left
        (g,) = left - right
        if values[u][f] * values[v][f] * values[a][g] * values[b][g]:
            crossings.append((split(u, v, f), split(a, b, g)))
    checks = [
        (middle(i, j, k), middle(j, k, i), middle(k, i, j))
        for row in on.values()
        for i, j, k in combinations(row, 3)
    ]
    for bits in product((0, 1), repeat=len(vertices) - 1):
        signs = (0,) + bits
        count["charts"] += 1
        # Two independent necessary tests. They agree on real collinear
        # points but can disagree for a purely formal sign assignment.
        direct = not any(signs[i] ^ signs[j] == x for i, j, x in forbidden)
        endpoints = all(
            signs[i] ^ signs[j] == x or signs[k] ^ signs[l] == y
            for (i, j, x), (k, l, y) in endpoint_tests
        )
        count["direct"] += direct
        count["no_overlap"] += endpoints
        if not (direct or endpoints):
            continue
        if any(
            signs[i] ^ signs[j] == x and signs[k] ^ signs[l] == y
            for (i, j, x), (k, l, y) in crossings
        ):
            continue
        count["direct_simple"] += direct
        if not endpoints:
            continue
        count["simple"] += 1
        if all(
            sum(signs[i] ^ signs[j] == x for i, j, x in tests) == 1 for tests in checks
        ):
            count["ordered"] += 1


def scan(d, slopes):
    count = Counter(ordered=0, direct_simple=0, extra_orders=0, extra_charts=0)
    for vertices, edges in representatives(d):
        count["types"] += 1
        for slope in slopes:
            values = circuits(vertices, slope)
            if values is not None:
                count["directions"] += 1
                if any(
                    row[f] == 0 for row, v in zip(values, vertices) for f in parts(v)
                ):
                    count["extra_orders"] += 1
                    count["extra_charts"] += 1 << (len(vertices) - 1)
                possibilities(vertices, edges, values, count)
    return count


if __name__ == "__main__":
    slopes = list(orders())
    # S(6,k) ordered blocks up to cyclic shift and reversal. For k=2 the
    # reflection acts trivially. For k>=3 each partition has (k-1)!/2 orders.
    require(len(set(slopes)) == 31 + 90 + 65 * 3 + 15 * 12 + 60, "circular orders")
    for d in range(4):
        values = scan(d, slopes)
        print(d, dict(values), flush=True)
        require(
            values["types"] > 0
            and values["ordered"] == 0
            and values["direct_simple"] == 0,
            "check surviving cases",
        )
