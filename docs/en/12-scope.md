# 12. What is known about 12 and 15 faces and what we checked here

**English** · [Русский](../12-scope.md) · [All notes](../../README.md)

27 December 2026 · [Input gluings](../../experiments/topology/maps12.txt) · [Program](../../experiments/topology/large.py) · [Results](../../experiments/topology/large.json)

## Two different adjacency conditions

If the intersection of any two faces is a single shared edge, the vertices are trivalent. Otherwise, in a vertex neighborhood there would be two nonconsecutive faces with a common point outside their unique shared edge. It follows that

$$E=F(F-1)/2,\quad V=2E/3,\quad g=(F-3)(F-4)/12.$$

After seven faces, the smallest admissible $F$ is 12, with genus 6. Next come 15 faces and genus 11. The formula fails for the broad class with repeated adjacencies. In a [separate series](../../experiments/controls/README.en.md), even 12-faced models of genera 10 and 11 pass our broad check. They fail the strict condition.

## The strict 12-face case

[Andrei Pirozhkov’s preprint of 14 December 2026](https://arxiv.org/abs/2612.22739v1) claims to rule out all 59 types. Theorem A concerns an embedded closed surface made of simple polygonal disks lying in pairwise distinct planes. Each pair intersects in exactly one shared edge. A proof for the dual triangulations alone does not establish this.

We took 59 matrices from [Polyhedraproof release 1.0.2](https://github.com/pirozhkov-andrei/polyhedraproof/tree/v1.0.2/data/matrices). We checked each against SHA256SUMS. In our local text representation, each matrix row is replaced by the triple of positions of its ones, and face labels 0 through 11 are written as 0…9, a, b. The first line of the file corresponds to topology_01.txt. See the [MIT license and attribution for the original matrices](../../experiments/topology/LICENSE-matrices.txt).

For each line we checked that the source catalog supplied 44 distinct triples, that each of the 66 pairs was covered twice, that the orientation was consistent and that each face had a single cycle of length 11. To canonicalize, choose a starting face, its first neighbor and a direction. The traversal immediately labels all remaining faces. The minimal word among $2F(F-1)$ choices is invariant under relabeling, and matching words exhibit an isomorphism. We obtained 59 distinct words. Automorphism group orders 1, 2, 3, 4, 6 and 12 occurred 39, 9, 1, 7, 2 and 1 times respectively. This checks the contents of the supplied list. We did not independently derive its completeness.

**Example 1.** In the original labeling, the neighbors around face 0 occur in the order 1, a, 4, 5, 8, 3, 2, 9, 6, 7, b. The closing pair b, 1 gives the triple 01b. The only automorphism is the identity. The full cycles are in large.json. In an isolated container without network access, the authors’ program passed 10 of 10 control checks, including 132 angles, 200 order comparisons and verification of the first formula. The formula has 5 257 variables and 52 177 clauses. Its SHA-256 digest is

~~~text
f23cd5a8a2acea32efd62ad744e577c4be6c7f8b623238aaffe4c4bbaeb91d00
~~~

To check the data from the Szilassi repository, run

~~~sh
python -B -m experiments.topology.large
~~~

To reproduce the control build of the formula separately, follow [the Quickstart for release 1.0.2, steps 1–2](https://github.com/pirozhkov-andrei/polyhedraproof/blob/v1.0.2/docs/QUICKSTART.md). After installing the three packages from the release, run `python -m faces12_campaign selftest`.

The paper reports 1 385 631 terminal subproblems. [Appendix B](https://arxiv.org/pdf/2612.22739v1#page=30) estimates about 25 000 CPU hours to recompute all leaves on the processors used. For a sample of 50 leaves of one formula, the author reports 0.4–3.9 CPU hours. Our control check did not include rerunning the solver or verifying all refutations. We cite the theorem as a result of the preprint.

## The strict 15-face case

This case requires 70 trivalent vertices and 105 edges. After fixing the boundary order of one face, we must choose 56 triples from the $\binom{14}{3}=364$ that omit it. A crude upper bound before pruning is $\binom{364}{56}\approx4{,}28\cdot10^{66}$. This is far from the number of types.

For a trial generation run, we specified a permutation consisting of three cycles of length five. We considered orbits of oriented triangles covering each ordered pair exactly once. We discarded partial solutions that closed a cycle prematurely in the star of a vertex. The first 60 labeled results gave **16 pairwise nonisomorphic gluings**. Canonicalization uses up to 420 traversals per gluing. This is a lower bound from a small sample restricted by an automorphism of order 5. We have established neither coordinates nor the existence of a spatial embedding for these gluings. A gluing automorphism alone does not establish symmetry of a geometric realization.

## Symmetry and priority

The [contents of Symmetry 13, nos. 3–4 (2002)](https://journal-scs.symmetry.hu/content-pages/volume-13-numbers-3-4-pages-225-448-2002/) list J. Bokowski and L. Schewe, *On Szilassi’s torus*, pp. 231–240. We could not find a publicly accessible full text of the paper or the 2004 preprint of the same name. [Bokowski](https://www.mi.sanu.ac.rs/vismath/visbook/bokowsky/) discusses a maximum geometric symmetry group order of 2. [Szilassi](https://www.mi.sanu.ac.rs/vismath/visbook/szilassi/) mentions essential uniqueness of the axially symmetric realization. A [2025 survey, Section 8.2](https://doi.org/10.3390/sym17040622) gives a broader uniqueness statement. Without the original definition of equivalence we cannot equate these statements with uniqueness of shape, connectivity of the embedding space or a claim about the convex hull.

At the time of our check, the public records for [Mizhaev](https://arxiv.org/abs/2609.17700), [Röst and Vígh](https://arxiv.org/abs/2609.32998) and [Pirozhkov](https://arxiv.org/abs/2612.22739) showed v1. The statements in this release refer to those versions. We also took account of the [earlier work on six planes](09-torus.md) and the [comparison of hypotheses for the hull problem](11-hull.md). We make no claim of novelty for any of the open conjectures on the basis of this search.
