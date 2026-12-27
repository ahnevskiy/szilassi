# Examples with more faces

**English** · [Русский](README.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · [Surface verification](../../docs/en/08-surfaces.md) · [Question 04.2](../../docs/research-map.html#4.2)

**What we checked.** In the [kaoalllex/polyhedrons directory at a pinned commit](https://github.com/kaoalllex/polyhedrons/tree/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses) we found 31 JSON files with planes and boundary cycles, including files in subdirectories. This count excludes the `witnesses.json` index. The [source description](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses/README.md) credits four external examples to fransys-code. We checked the files from this specific snapshot.

All 31 files define embedded closed trivalent surfaces. In **11 realizations** every pair of faces shares at least one edge. All 11 have a tetrahedral convex hull. In all **48 cases** of a positive angular defect at a non-extreme vertex we found a witness for 04.2. The remaining 20 realizations show what happens without the complete adjacency condition.

## Results for the broad class

Here $H$ is the number of extreme points and $R$ the number of reflex face angles. Column $P$ gives the number of non-extreme vertices with positive curvature **per realization**. For trivalent models it equals $V-R-H$. Variant counts refer to files. Original and improved geometries of the same gluing count separately.

| $F$ | $g$ | $V$ | $E$ | $H$ | $R$ | $P$ | Files | Position of these $P$ vertices |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10 | 6 | 40 | 60 | 4 | 34 | 2 | 2 | Interior of hull edges |
| 11 | 8 | 50 | 75 | 4 | 44 | 2 | 2 | Strictly inside the hull |
| 12 | 10 | 60 | 90 | 4 | 52 | 4 | 2 | Interior of hull edges |
| 12 | 11 | 64 | 96 | 4 | 60 | 0 | 2 | — |
| 16 | 21 | 112 | 168 | 4 | 100 | 8 | 2 | Interior of hull edges |
| 24 | 55 | 264 | 396 | 4 | 244 | 16 | 1 | Interior of hull edges |

In the [24-face model](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses/s1_24_genus55.json), 250 pairs share one edge, 12 pairs share four, 6 pairs share five, 4 pairs share eight and another 4 pairs share nine. This gives 276 pairs and 396 edges. None of the 11 files satisfies the strict condition of exactly one edge per pair. In particular, the models with 12 faces have genus 10 or 11, whereas the strict case requires genus 6.

### Where to look for a witness

At vertex $v$ with neighbors $u_1,u_2,u_3$ we seek a vertex $w\ne v$ with the decomposition

$$
w-v=\sum_{i=1}^3 c_i(u_i-v),\qquad c_i\le0.
$$

**Restriction to a face of the hull.** Let $D$ be the smallest face of the convex hull containing $v$. For an interior point take the entire hull as this face. Choose an affine function $\ell$ nonnegative on the hull and vanishing there exactly on $D$. For a proper face one can sum the nonnegative supporting functions of all facets containing $D$. Then

$$
0\le \ell(w)=\sum_i c_i\ell(u_i)\le0.
$$

Thus $w$ must lie in $D$, and whenever $u_i\notin D$ we must have $c_i=0$. If $v$ lies in the interior of a **hull edge**, a witness exists if and only if this edge contains at least one incident surface edge. Necessity follows from the equality and $w\ne v$. For sufficiency take the endpoint of the hull edge lying on the opposite side of $v$ from the neighbor. When the directions are linearly independent, exactly two coefficients vanish in this case.

In 44 of the 48 checks the vertex lies in the interior of a hull edge. In all 44 cases the criterion held, and every witness lies on the extension of an incident edge. We identified this position by the two nonzero barycentric weights in the previously verified tetrahedron.

**The [11-face model of genus 8](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses/s1_11_genus8.json) gives a different case.** At vertices $(0,6,10)$ and $(1,7,10)$ all four barycentric weights are positive. Each parenthesized label lists plane numbers. In both the original and the improved realizations each of these vertices has eight witnesses. Five have exactly one zero coefficient, and three have all coefficients strictly negative. There is no witness on an edge extension. Thus searching only along such lines misses actual solutions.

For example, in the original model at vertex $(0,6,10)$, using the edge basis pointing to $(0,3,10)$, $(0,4,6)$ and $(5,6,10)$, the vertex $(2,3,9)$ has coefficients

$$
(-290/16107,\;-989/1101,\;-260/103).
$$

Their signs give a direct check. A search restricted to strictly negative coefficients would in turn miss all 44 cases on hull edges.

## Negative controls

In all these examples the first failed condition of the broad class is that at least one pair of faces has no common edge. Face numbering starts at zero.

| Group | Files | Pairs sharing an edge | One missing pair |
|---|---:|---:|---|
| Eight faces, genus 2 | 1 | 26 of 28 | 1 and 3 |
| Eight hexagons, torus | 1 | 24 of 28 | 0 and 5 |
| Ten faces, genus 2 | 18 | 36 of 45 | 1 and 5 in the original example, see `firstMissing` for variants |

In these 20 files the values $H=4,5,6,7$ occur 12, 5, 2 and 1 times, respectively. Of 69 non-extreme vertices of positive curvature, 9 had no witness across six realizations. Two of those realizations still had a tetrahedral hull.

- In [control 323bdfe84b49](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses/s6_10_2_controls/s6_10_2_323bdfe84b49.json) the vertices without witnesses were $(1,4,7)$ inside the hull and $(5,6,8)$ in the relative interior of a two-dimensional hull face. Faces 0 and 6 have no common edge.
- In [control 4c481dfa0554](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/witnesses/s6_10_2_controls/s6_10_2_4c481dfa0554.json) the vertices $(1,3,6)$ and $(3,6,9)$ have no witnesses. Both points lie in the relative interiors of two-dimensional hull faces. Faces 0 and 7 have no common edge.

Thus a tetrahedral hull alone does not guarantee 04.2. Pairwise adjacency remains an essential hypothesis in question 04.2. These examples do not refute it. Positive checks on a finite sample likewise do not prove the assertion for all gluings.

## Reproduction

The [importer](witnesses.py) reads only files on the [list of Git object IDs](blobs.json). The project does not include the authors' data. The first command below runs local tests of format conversion and [saved report](results.json) consistency without network access. The second and third commands use an explicit flag to download JSON from GitHub into memory and repeat the geometric checks. Run them from the project root.

~~~sh
python -B -m unittest -v experiments.controls.test_witnesses
python -B -m experiments.controls.witnesses --online --file s1_11_genus8.json
python -B -m experiments.controls.witnesses --online
~~~

For offline verification, supply a path to a local directory of source files instead of the network flag. The bytes must match, including line endings.

~~~sh
python -B -m experiments.controls.witnesses --directory /path/to/witnesses
~~~

The `--json` flag prints results for the selected files in place of comparing them with the control report. No code from the external directory runs.

1. In the [source format](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/SPEC.md) a plane row denotes $ax+by+cz+d=0$. In the neighbor list for face $i$, two consecutive labels $j,k$, including wraparound at the end of the list, give vertex $\{i,j,k\}$. Solve the three equations exactly to obtain the coordinates. Repeated adjacencies are preserved.
2. The [general verifier](../surfaces/verify.py) checks the surface, all pairwise intersections and genus. Mode `broad` applies to models with complete adjacency and `surface` to the negative controls.
3. The [hull check](../hull/check.py) constructs strictly supporting functions for extreme points and convex combinations for the rest. Only the 24-face case uses the `prune=True` option. It excludes vertices with a reflex angle from the initial search for supporting planes. Strict inequalities and certificates for the remaining points are still checked against the full set.
4. For each non-extreme vertex the program enumerates every other vertex and checks the exact coefficients in its edge basis. For every non-extreme vertex of positive curvature, the `positiveNonextreme` field records all qualifying labels $w$ and the number of zero coefficients. For tetrahedral hulls `positiveHullFaceDimension` gives the dimension of $D$ as the count of nonzero barycentric weights minus one. When $D$ has dimension 1 the program checks the edge-extension criterion separately.
