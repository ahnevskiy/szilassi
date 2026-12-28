# A strict 15-faced polyhedron of genus 11

[Русский](README.md) · 28 December 2026 · Algebraic 10.1–10.3 · Internally checked, no external review

**Every realization of any of the 16 maps would be geometrically asymmetric.** All 16 maps remain open without the symmetry restriction. The general existence question is open.

## 10.1. Audited input

Read the keys of sample15.maps in the [catalogue](../topology/large.json) in file order, starting at 1. These are the first 60 labelled outputs of the [generator](../topology/large.py) with a specified order-five automorphism, after removing duplicates. No exhaustiveness is assumed. The 12-face regression data have a [separate license](../topology/LICENSE-matrices.txt).

Every pair of labels occurs in two triples. Joining the corresponding vertices [recovers](audit.py) a single cycle of 14 different neighbors on each face. Walks induce opposite directions on each common edge. Each vertex link is a triangle. The surface is connected and orientable, with $V-E+F=70-105+15=-20=2-2g$, hence $g=11$.

Each of 420 flags fixes a starting face, first neighbor and direction. This determines all labels. Comparing canonical words and [propagating the image of one triple](transport.py) across adjacent triples agree on all 120 pairs. The latter is exhaustive because the other endpoint across a shared edge is forced and the graph is connected. The 16 maps are pairwise nonisomorphic. Every full group is $C_5$. Both procedures give the same permutations. The action is free on faces, edges and vertices, with 3, 21 and 14 orbits.

## 10.2. Order and contact

For planes with rows $r_i=(n_i,-h_i)$ set $D_{ijk}=\det(n_i,n_j,n_k)$ and $Q_{ijkl}=\det(r_i,r_j,r_k,r_l)$. On line $ij$ directed by $n_i\times n_j$ write $t_k$ for the parameter of intersection with plane $k$. Substitution in the two plane equations gives

$$Q_{ijkl}=(t_k-t_l)D_{ijk}D_{ijl}.$$

In general position all these determinants are nonzero. For a fixed trivalent map, the orders determine edge membership. A nonvertex triple point in two open edges gives a self-intersection of a face. This test suffices for boundary simplicity since any two nonadjacent sides of one face can meet only at the corresponding triple point.

**Pair rule.** Suppose actual planes are given and two simple faces A and B share an edge. On each external ray of their common line walk from infinity towards the edge. Write A or B at crossings with the rest of the respective boundary. A double mark is forbidden. Intersection is exactly the common edge if and only if letters 1 and 2 match, 3 and 4 match and so on, on each ray. One last unpaired letter is allowed.

We start outside both disks. In general position every mark outside the common edge is transverse and cannot be a vertex. The first crossing enters one disk. The second must leave it or an interval of overlap occurs. Each matching pair resets the argument. Conversely, matching pairs and a possible final singleton exclude extra contacts, including at the marks themselves. Applied on all 105 lines, together with simple boundaries, the test suffices for given planes and a valid abstract map. [Exact tests](test_contacts.py) compared the rule with [independent sections](../surfaces/verify.py) on 2,750 pairs of simple faces. All answers agreed.

The general [formula exporter](fullcnf.py) uses [A. Pirozhkov's preprint](https://arxiv.org/pdf/2612.22739v1#page=9) and a [pinned version of neighbourly](https://github.com/pirozhkov-andrei/polyhedraproof/tree/dc8e4d355f39f93a17d0663f66891145cbefa152/packages/neighbourly). An optional layer R extends SHABI. It checks continuation parity at both ends of each edge and requires an even number of preceding marks of the other disk at each mark. Layer B already forbids double marks. An UNKNOWN result in a [bounded run](bounded.py) excludes no map. A SAT model would still need planes realizing the signs.

## 10.2. Why symmetry is impossible

A projective automorphism defined everywhere on the surface permutes the faces because it preserves locally flat patches. The identity permutation fixes every vertex. Each face has four vertices with no three collinear. Choose noncollinear A,B,C. Any vertex outside their three side lines works. Otherwise two lines, say AB and AC, have additional points P and Q. Then B,C,P,Q form a frame. The alternative puts all but one vertex on a line, impossible for 14 successive corners with noncollinear sides. Thus the transformation fixes each face pointwise. A linear lift is scalar on two distinct three-dimensional subspaces, the scalars agree on their intersection, and the action is faithful.

Any nontrivial symmetry has order five. Take a real lift with $T^5=I$. On the connected surface the denominator has constant sign and its product over five steps is 1. Thus $\ell=\sum_{k=0}^4 e_4^*T^k$ is positive on representatives with last coordinate 1. In the chart $\ell=1$ the action is affine, preserving segments and filled faces as such. Averaging a point and a metric over the group gives an ordinary rotation. One of its powers rotates by 72°. We test all four nonidentity permutations for this rotation.

The axis misses the surface, since otherwise five distinct faces would meet at a point. Normals at a vertex are independent or the incident edges would be collinear. The vertices vary continuously with the planes. Fix a triangulation of each face with no added vertices. Under small changes of the planes, simplices with disjoint vertex sets stay separated. Any identification of distinct points would, after canceling common barycentric weights and normalizing, give equal combinations with disjoint supports. Thus the embedding persists.

Perturb one representative of each of the three orbits independently and propagate by rotation. With vertical axis the rows have form $(u_i,1,-h_A)$, where $u_i=s_A(\cos(\phi_A+2\pi i/5),\sin(\phi_A+2\pi i/5))$, $s_A>0$. Within one orbit a cyclically ordered triple has positive sign. For mixed triples a singleton orbit representative varies freely. For AABC the coefficient of height C is $\pm D_{AAB}$. For AAAB and AABB expansion gives

$$Q_{AAAB}=(h_A-h_B)D_{AAA},\qquad Q_{A_i A_j B_k B_l}=(h_B-h_A)\det_2(u_j-u_i,v_l-v_k).$$

Here v denotes the vectors of orbit B. Thus all required determinants can be made nonzero simultaneously by avoiding a finite union of proper polynomial zero sets. Forced zeros AAAA remain and are never compared. For $i<j,\ k<l$ the chord determinant has the sign of $\sin(\phi_B-\phi_A+(k+l-i-j)\pi/5)$. If $k+l-i-j=5q+r$ with $0\le r<5$, each orbit pair and residue has a common Q sign up to $(-1)^q$.

The [sign formula](rotations.py) imposes invariance, alternation, transitive orders, simple boundaries, absence of axial points on edges and the identities above. The three terms of the Plücker relation $D_{iab}D_{icd}-D_{iac}D_{ibd}+D_{iad}D_{ibc}=0$ cannot all have the same sign. Before adding chord identities, 08-1, 08-3, 16-1 and 16-3 admitted assignments. With chords, each of the 64 formulas has 6,229 variables and 47,891 clauses. The [replay](verify.py) rebuilt the formulas and [checked](checkrup.py) 36,925 DRUP additions, including an empty clause for each case. An [independent enumeration](axis.py) excluded 18 actions when joining orbit tables and all 1,792 states for the other 46 actions by polygon turning numbers.

## 10.3. Searching for plane coordinates

**Two maps reached one crossing of sides.** Both configurations still have extra contacts between filled faces. The [search log summary](evidence/summary.json) and [selected plane equations](evidence/selection.json) distinguish the objectives. An entry in `ref` gives the series, map, trajectory and step. Series J uses a zero-based optimizer ID and its iteration count.

| Map | Series | Start | Step | Crossings | Simple faces | Correct contacts |
|---|---|---:|---:|---:|---:|---:|
| 12 | I | 12 | 16384 | 1 | 14 | 42/91 |
| 13 | P/temper | 25 | 198505 | 1 | 14 | 39/91 |
| 12 | R | 9 | 47351 | 2 | 14 | 45/91 |
| 12 | G | 27 | 28163 | 1 | 14 | 37/91 |
| 13 | L | 18 | 316769 | 1 | 14 | 37/91 |

The last two rows are the reference configurations G/12 and L/13 for the replacement tests. Only pairs of simple disks are checked. A strict solution requires all 15 simple boundaries and all 105 correct contacts. The [rational reconstruction](coordinates.py) checked 9,090 records, including repetitions, representing 7,961 distinct pairs of a map and a matrix of equations. These are selected outputs of heuristic searches. No map has been ruled out.

### Local obstructions

- **One plane.** For each of the 16 reference configurations G and also L/13, moving any one plane with the others fixed cannot produce simple nondegenerate boundaries. The [255 certificates](evidence/one-plane.zip) partition the space of the moving row into cones. Every relevant determinant is constant or linear in this row. In each leaf two sides must intersect. The checker recomputes extreme rays by intersecting triples of constraints.
- **Two planes.** For G/12 and L/13 even changing any two planes is insufficient. Fix signs of minors involving neither moving row. Impose the available three-term Grassmann–Plücker relations and forbid simultaneous cuts on two sides at any unused triple. The [210 refutations](evidence/s-proof.zip) include one stronger test for G/12, rows 0 and 4, using 1,820 signs. The checker reconstructs the formulas and verifies 98,318 additions by reverse unit propagation. At least three planes must change. Sufficiency is unknown.
- **Boundaries of sign regions.** A solution with simple nondegenerate cycles and unique finite designated triple points persists under small changes of just the moving rows. All nonadjacent sides have positive separation. Every determinant used is a polynomial nonzero at the reference input. The open neighborhood therefore contains a solution away from all sign boundaries.
- **Signs and distances.** For G/12 at least 13 of the 805 selected nonzero signs must change, with the same labelling and row convention. The [tree checker](evidence/verify_m.py) verifies 4,764 nodes. In [25 configurations](evidence/boxes.json) the [arc test](chart.py) excludes whole neighborhoods. On each edge a chart change retains or complements all its interior marks. The complement flags sum to an even number on a face. Implication paths force either a contradiction or an odd sum. This extends to perturbations preserving the four-row signs used by those paths. The endpoint denominator sign at each vertex can only toggle all its incident flags together.

Normalize each equation by its largest absolute coefficient. For a supporting minor matrix $A$, its distance to singularity in the maximum entry norm is $1/\max_{s\in\{-1,1\}^4}\|A^{-1}s\|_1$. Indeed the least perturbation killing a fixed $x\ne0$ has size $\|Ax\|_\infty/\|x\|_1$. Minimize over $x$ and use convexity on the cube. Taking the minimum over the [support](local_box.py) gives a sufficient open box. For G/12 its radius is $12424193674015/968484519623404$. This need not equal the distance to a realization.

### Three movable planes

For G/12 and L/13 we tested 455 choices of three planes each. All [19 initial sign assignments](evidence/v-models.zip) violate additional determinant identities. Separate [certificates](evidence/w2-proof.zip) exclude five G/12 triples with the other 12 planes fixed — (0, 3, 4), (0, 5, 8), (0, 7, 8), (3, 4, 13), (8, 10, 12). Labels are zero-based and decimal. The other 905 cases remain open. Extract the archives into separate directories and run `python -B verify_v.py` and `python -B verify_w.py` respectively. The second command requires Go. Algebraic records are SZ10-TRIPLE-SIGNS and SZ10-FIVE-TRIPLES.

### Replay of 10.3

Extract the [10.3 archive](evidence/strict15-10-3.zip) to its own directory. From there, run `python -B replay.py` with Python 3.12 to check the file hashes, selected configurations and local proofs for one and two moving planes. Use `python -B replay.py --full` to reconstruct all 9,090 saved outputs, check contacts and verify the largest compatible groups. This checks stored outputs without repeating every search trajectory. The two archives for triples are separate.

The [integer search](search/run.go) uses rows `[a,b,c,h]` for $ax+by+cz=h$ with coefficients of magnitude at most 16,000. SplitMix64 streams depend on seed 20261228103, mode, map and trajectory. The number of workers does not change a stream. From the repository root run the following tests. Extract `one-plane.zip` and `s-proof.zip` into separate directories and run `python -B t/verify_t.py --test-corruption` and `python -B verify_s.py` from the respective roots.

The [replay script](search/replay.py) builds the search executable and verifies 48 distinct trajectories from the report, including input hashes, plane coefficients, best step and geometry.

~~~sh
go test -count=1 ./experiments/strict15/search
python -B -m unittest experiments.strict15.test_coordinates experiments.strict15.test_chart
python -B experiments/strict15/evidence/verify_m.py 12
python -B experiments/strict15/search/replay.py
~~~

Algebraic MAP-10-3, revision 1. SZ10-PLANES-01 records the experiment. SZ10-LOCAL-BOXES, SZ10-SIGN-DISTANCE, SZ10-ONE-PLANE and SZ10-TWO-PLANES give the local results. All await external review.

## Replay of 10.1 and 10.2

From the repository root with Python 3.12. The first three commands use the standard library. The fourth runs a separate check without SAT.

```bash
python -B -m unittest experiments.strict15.test_audit experiments.strict15.test_rotation experiments.strict15.test_contacts
python -B experiments/strict15/audit.py
python -B experiments/strict15/transport.py
python -B experiments/strict15/axis.py
```

Extract the [10.1–10.2 archive](evidence/strict15-replay.zip) to its own directory. Run `python -B replay.py` there to rebuild the formulas and check all 64 stored refutations with the Python 3.12 standard library. The archive has its own snapshot of the catalogue and scripts.

To regenerate the proofs from the repository root on Linux with python-sat 1.9.dev28, save the two catalogue outputs as UTF-8 in `inputs/audit.json` and `inputs/transport.json`. Then run the commands below. The last command needs no solver.

```bash
python -B experiments/strict15/rotations.py inputs chord-proof --budget 40000
python -B experiments/strict15/verify.py chord-proof --workers 3
```

Algebraic records at revision 1 for MAP-10-1 and MAP-10-2 are SZ10-CATALOG, SZ10-PAIR-RULE, SZ10-NO-SYMMETRY. The certificates verify the formulas. The geometric reduction requires mathematical review.

### 10.2 without imposed symmetry

The [optional diagnostics](evidence/strict15-diagnostics.zip) include the original 32 UNKNOWN results at conflict limits of 80,000 for SHABI and 200,000 for SHABI+R. To inspect the inputs, extract this archive alongside the 10.1–10.2 files in the same directory. `INSTRUCTIONS.txt` describes how to rebuild the formulas and run the original tests. The pinned external code retains Andrei Pirozhkov’s MIT license in `pp/LICENSE`. The symmetry proof is independent of these diagnostics.

On 28 December 2026, the [repeat with tenfold limits](evidence/bounded-x10.json) was stopped on request after 20 of 32 cases. All 16 SHABI runs and SHABI+R runs 01–04 reached their limits of 800,000 and 2,000,000 conflicts respectively, with status UNKNOWN. SHABI+R runs 05–07 were interrupted and 08–16 never started. The four positive controls passed separately. This rules out no map.

To audit the snapshot without launching a solver, compare each `cnf_sha256` with the corresponding `digest` in the archive’s `strict15-runs.json`. The input formulas and default CaDiCaL 1.9.5 settings were unchanged. Only the conflict limits increased. Each completed case has a conflict count at least as large as its budget.

### SHA-256 of the replay archives

| Archive | SHA-256 |
|---|---|
| `one-plane.zip` | `38b2f0570c5368832a13440d114bd80c42e547e751d93c13aab2d558a27c74df` |
| `s-proof.zip` | `6011e01943f5f709ecbd48902111321669e51fa05791a7affbbe5e2ac68d245a` |
| `strict15-10-3.zip` | `e10349301dfe76e2f1319a3f4d496fb7e5fa1a5ec82c4de504235d85da124e65` |
| `strict15-diagnostics.zip` | `df14ea01fbb4a0385507fd822df1c5f39c9e2f94b2414eddb608dc1129f089f1` |
| `strict15-replay.zip` | `64237a40dfef6dda303aec9bf1d742210135eeda827ce2f76eff1d73b205d0d1` |
| `v-models.zip` | `00424ce25baec24a80d2be79f638c5ae58be1b17f92913f612c03e02e310209f` |
| `w2-proof.zip` | `7574045da11d4b243d66a536d42202102004bc99561a1bfcb3cdef648dd65162` |
