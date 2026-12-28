"""Check whether any change of the affine chart can remove all self-crossings.

Each edge has two possible arcs in the projective line. If two sides of
one face both include the same non-designated triple, the face is not
simple. Relax the choice of affine chart to choosing the arcs independently.
A two-way implication from one choice to its complement and back is a
certificate of obstruction even in the relaxation. No assertion of
feasibility is made in the absence of such a certificate.
"""
from collections import deque
from itertools import combinations

from experiments.strict15 import coordinates


def edge_ends(record):
    _, labels = coordinates.topology(record["scheme"])
    endpoints = {e: [] for e in combinations(range(len(record["planes"])), 2)}
    for t in labels:
        for e in combinations(t, 2):
            endpoints[e].append(t)
    return endpoints, labels


def complement(lit):
    return lit[0], lit[1], 1-lit[2]


def paths(graph, start):
    prev = {start: None}
    queue = deque([start])
    while queue:
        begin = queue.popleft()
        for end in graph[begin]:
            if end not in prev:
                prev[end] = begin
                queue.append(end)
    return prev


def path(prev, end):
    ans = []
    while end is not None:
        ans.append(end)
        end = prev[end]
    return ans[::-1]


def implications(record):
    planes = record["planes"]
    ends, labels = edge_ends(record)
    pts, general, _ = coordinates.vertices(planes, labels)
    if not general:
        raise ValueError("general position required for this test")
    graph = {(*e, x): [] for e in ends for x in (0, 1)}
    original = 0
    for triple in combinations(range(len(planes)), 3):
        if triple in labels:
            continue
        selected = []
        for e in combinations(triple, 2):
            k, = set(triple)-set(e)
            a, b = [pts[labels[v]] for v in ends[e]]
            i, j, l, d = planes[k]
            def side(p):
                return i*p[0]+j*p[1]+l*p[2]-d*p[3]
            # Flag 0 retains the original bounded segment. Flag 1 is
            # its complementary arc through the original point at infinity.
            selected.append((*e, int(side(a)*side(b) > 0)))
        for u, v in combinations(selected, 2):
            graph[u].append(complement(v))
            graph[v].append(complement(u))
            original += int(u[-1] == v[-1] == 0)
    return graph, original


def certificate(record):
    graph, original = implications(record)
    return dict(crossings=original, proof=contradiction(graph))


def contradiction(graph):
    both = []
    for u in graph:
        if u[-1]:
            continue
        v = complement(u)
        f = paths(graph, u)
        if v not in f:
            continue
        b = paths(graph, v)
        if u in b:
            both.append([path(f, v), path(b, u)])
    return min(both, key=lambda a: sum(map(len, a)), default=None)


def face_obstruction(record):
    """A closed facial walk must switch sides of infinity an even number of times."""
    graph, _ = implications(record)
    return odd_face(graph, len(record["planes"]))


def odd_face(graph, n):
    forced = {}
    for u in graph:
        v = complement(u)
        p = paths(graph, u)
        if v in p:
            forced[u[:2]] = path(p, v)
    for i in range(n):
        chains = [w for e, w in forced.items() if i in e]
        if len(chains) == n-1 and sum(w[-1][2] for w in chains) % 2:
            return dict(face=i, chains=chains)
    return None
