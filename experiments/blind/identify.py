"""Identify seven- and eight-face arrangements after a run. Never imported by the search."""
import argparse
from itertools import permutations
import json
from pathlib import Path

from experiments.blind.verify import check
from experiments.surfaces.verify import MODELS, load, verify


def edges(cycle):
    return frozenset(tuple(sorted(e)) for e in zip(cycle, cycle[1:] + cycle[:1]))


def rename(p, vertex):
    return ''.join(sorted(p[int(j)] for j in vertex))


def eight_matches(faces, reference):
    """A face bijection fixes the vertex bijection via incident triples."""
    target = {f: edges(cycle) for f, cycle in reference["faces"].items()}
    vertices = {frozenset(triple): v for v, triple in reference["incidence"].items()}
    triples = {v: tuple(map(int, v)) for cycle in faces.values() for v in cycle}
    if len(vertices) != len(triples) or len(vertices) != reference["V"]:
        return []
    matches = []
    for p in permutations(sorted(target)):
        names = {}
        for v, (i, j, k) in triples.items():
            mapped = vertices.get(frozenset((p[i], p[j], p[k])))
            if mapped is None:
                break
            names[v] = mapped
        else:
            if all(edges([names[v] for v in cycle]) == target[p[int(f)]]
                   for f, cycle in faces.items()):
                matches.append(p)
    return matches


def identify(report):
    """Match vertex incidences and each undirected face cycle."""
    check(report)
    if report['faces'] == 8:
        refs = {model: verify(load(MODELS / (model + '.json')))
                for model in ('mizhaev', 'rost-vigh')}
        cases = [dict(trial=h['trial'], hitToReference={
            name: eight_matches(h['faces'], ref) for name, ref in refs.items()
        }) for h in report['hits']]
        return dict(hits=len(cases), cases=cases)
    if report['faces'] != 7:
        raise ValueError('expected a seven- or eight-plane report')
    reference = load(MODELS / 'szilassi.json')
    target = {f: edges(c) for f, c in reference['faces'].items()}
    permutations_by_set = {}
    for p in permutations('0123456'):
        key = tuple(sorted(rename(p, v) for v in reference['vertices']))
        permutations_by_set.setdefault(key, []).append(p)
    cases = []
    labelled = set()
    for hit in report['hits']:
        faces = hit['faces']
        key = tuple(sorted(set().union(*faces.values())))
        labelled.add(key)
        match = None
        for p in permutations_by_set.get(key, ()):
            if all(edges(faces[p[int(f)]]) ==
                   frozenset(tuple(sorted((rename(p, v), rename(p, w)))) for v, w in pairs)
                   for f, pairs in target.items()):
                match = ''.join(p)
                break
        cases.append(dict(trial=hit['trial'], referenceToHit=match))
    return dict(hits=len(cases), labelled=len(labelled),
                matches=sum(r['referenceToHit'] is not None for r in cases), cases=cases)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    args = parser.parse_args()
    print(json.dumps(identify(load(args.report)), indent=2))
