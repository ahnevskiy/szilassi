"""Exhaust the possible vertex links of pairwise adjacent toroidal faces."""

from collections import Counter, defaultdict
from itertools import combinations as choose
from itertools import permutations, product


def edge(x, y):
    return min(x, y), max(x, y)


def cycle(row):
    return list(zip(row, row[1:] + row[:1]))


def links(row):
    return {edge(x, y) for x, y in cycle(row)}


def high_vertices(n, excess, start=()):
    if not excess:
        yield start
        return
    least = len(start[-1]) if start else 4
    for degree in range(least, min(n, excess + 3) + 1):
        for faces in choose(range(n), degree):
            if any(len(set(faces).intersection(v)) >= 3 for v in start):
                continue
            for tail in permutations(faces[1:]):
                row = (faces[0],) + tail
                if (
                    row[1] > row[-1]
                    or start
                    and (degree, row) <= (len(start[-1]), start[-1])
                ):
                    continue
                yield from high_vertices(n, excess - degree + 3, start + (row,))


def triples(left, possible):
    if not any(left.values()):
        yield ()
        return
    valid = [v for v in possible if all(left[e] for e in links(v))]
    # Fix one unsatisfied pair, and choose ALL its remaining endpoints.
    groups = {e: [] for e in left if left[e]}
    for v in valid:
        for e in links(v):
            groups[e].append(v)
    e = min(groups, key=lambda x: len(groups[x]) - left[x])
    for rows in choose(groups[e], left[e]):
        rest = left.copy()
        for v in rows:
            rest.subtract(links(v))
        if min(rest.values()) >= 0:
            for tail in triples(rest, [v for v in valid if v not in rows]):
                yield rows + tail


def matchings(ends):
    if len(ends) == 2:
        return [[tuple(ends)]]
    a, b, c, d = ends
    return [[(a, b), (c, d)], [(a, c), (b, d)], [(a, d), (b, c)]]


def surfaces(n, vertices):
    ends = defaultdict(list)
    for i, v in enumerate(vertices):
        for e in sorted(links(v)):
            ends[e].append(i)
    for parts in product(*(matchings(xs) for xs in ends.values())):
        edges = [(e, u, v) for e, part in zip(ends, parts) for u, v in part]
        if len({(u, v) for _, u, v in edges}) < len(edges):
            continue
        # The link of each dual vertex must be a single polygon.
        for f in range(n):
            graph = defaultdict(list)
            for e, u, v in edges:
                if f in e:
                    graph[u].append(v)
                    graph[v].append(u)
            seen, todo = set(), [next(iter(graph))]
            while todo:
                u = todo.pop()
                if u not in seen:
                    seen.add(u)
                    todo.extend(graph[u])
            if len(seen) != len(graph):
                break
        else:
            # Choose orientations of cyclic vertex links so induced directions
            # on either side of every dual edge are opposite.
            signs = {0: 1}
            for _ in vertices:
                for e, u, v in edges:
                    factor = (
                        -1
                        if (e in cycle(vertices[u])) == (e in cycle(vertices[v]))
                        else 1
                    )
                    if u in signs:
                        signs.setdefault(v, signs[u] * factor)
                    if v in signs:
                        signs.setdefault(u, signs[v] * factor)
            if len(signs) != len(vertices):
                continue
            good = all(
                (signs[u] == signs[v])
                != ((e in cycle(vertices[u])) == (e in cycle(vertices[v])))
                for e, u, v in edges
            )
            yield edges, good


def doubled_patterns(n, d):
    seen = set()
    for pairs in choose(choose(range(n), 2), d):
        if pairs not in seen:
            yield pairs
            for p in permutations(range(n)):
                seen.add(tuple(sorted(edge(p[x], p[y]) for x, y in pairs)))


def scan(n, d):
    counts = Counter()
    samples = []
    for doubled in doubled_patterns(n, d):
        counts["pair_patterns"] += 1
        total = Counter({e: 2 + 2 * (e in doubled) for e in choose(range(n), 2)})
        excess = 3 * n - sum(total.values()) // 2
        for high in high_vertices(n, excess):
            # A triple cannot occur at two vertices. For a trivalent or
            # 4-valent link it contains three consecutive faces.
            counts["high"] += 1
            rest = total.copy()
            for v in high:
                rest.subtract(links(v))
            if min(rest.values()) < 0:
                continue
            possible = [
                t
                for t in choose(range(n), 3)
                if not any(set(t) <= set(v) for v in high)
            ]
            for low in triples(rest, possible):
                counts["links"] += 1
                vertices = high + low
                for edges, oriented in surfaces(n, vertices):
                    counts["disks"] += 1
                    if oriented:
                        counts["orientable"] += 1
                        samples.append((vertices, edges, doubled))
    return counts, samples
