# Project history

**English** · [Русский](../history.md) · [All notes](../../README.md)

[Contents](../../README.md) · [Research map](../research-map.html) · [Reproducing the calculations](reproduce.md)

## From the planar generator to the Szilassi torus

The original generator was written in [January](https://github.com/ahnevskiy/szilassi/commit/9b8bc7909cdbb70b72f18e5290e875da7aa0d412) and [February 2020](https://github.com/ahnevskiy/szilassi/commit/adb2c0d89c7673d8df4d44352ee4474a68506402). Work resumed on 27 December 2026. The table gives the Moscow time (UTC+3) by which each milestone was already present in the local copy. Publication times on GitHub are recorded separately.

| 27 December | What the project already contained |
|---|---|
| 00:58 | Go module and first segment intersection tests |
| 01:02 | Enumeration of torus gluings |
| 01:17 | Seven-plane search and browser-based model viewer |
| 01:21 | Comparison of notches and convex hulls of three models |
| 01:38 | First research map |
| 01:50 | Angular defect experiments |
| 02:01 | Sign enumeration and verification of four extreme vertices |
| 02:16 | Interactive evolution and a series of six experiments |
| 02:22 | Formulation of the common degenerate shape conjecture |
| 02:29 | Review of earlier work on tetrahedral hulls |

## First publication of the research · v0.1.0

On 27 December 2026 at 02:33:38 Moscow time (26 December, 23:33:38 UTC), GitHub accepted four commits and the annotated tag [`v0.1.0`](https://github.com/ahnevskiy/szilassi/tree/v0.1.0). This is the `pushed_at` value returned by GitHub immediately after the push. Neither the local timeline nor the publication time alone establishes scientific priority.

| Commit | Contents |
|---|---|
| [`7ffafdc`](https://github.com/ahnevskiy/szilassi/commit/7ffafdc32d647398a6428f6c7ee1812112a78e50) | Running the 2020 generator and testing segment intersections |
| [`4fa7cba`](https://github.com/ahnevskiy/szilassi/commit/4fa7cbab392763e92d0a6ccf09ff963331e0b6f8) | Seven-plane model search, 3D lab and numerical evolution |
| [`ae0bb7e`](https://github.com/ahnevskiy/szilassi/commit/ae0bb7e96cfbc3273c09b36f54054e1206bd9a82) | Sign enumeration and verification of extreme vertices in the strict seven-face case |
| [`7d29445`](https://github.com/ahnevskiy/szilassi/commit/7d2944570331ac91bc975a6a4ff9a67c09cb9678) | Research map, six research notes and timeline |

The [v0.1.0 archive](https://github.com/ahnevskiy/szilassi/archive/refs/tags/v0.1.0.zip) contains the planar generator source as it stood then, in the root directory. To reproduce that version exactly, follow the [instructions from the same commit](https://github.com/ahnevskiy/szilassi/blob/7d2944570331ac91bc975a6a4ff9a67c09cb9678/README.md).

## Reproducible generator and research map · [v0.2.0](https://github.com/ahnevskiy/szilassi/tree/v0.2.0)

On 27 December 2026 we moved the planar generator code to [`internal/polygon`](../../internal/polygon). We corrected the checks for the preceding and closing edges, added reproducible random point selection and limited the number of attempts. The command `go run .` remained available. These changes concern [branch 02](../research-map.html#2). At this stage the seven-plane search still used a fixed base.

The [reproduction guide](reproduce.md) collects the commands and reference counts. [Note 05](05-four-vertices.md) examines vertex 023, which illustrates the limits of the opposite-octant criterion. We added the refined question for vertices with positive defect to [branch 04](../research-map.html#4.2).

## 27 December 2026 · Experiments after v0.2.0

With the gluing fixed, the original boundary generator yielded a [random model on attempt 65 952](07-generator.md). We verified a continuous path from the reference model. We carried out [embeddedness checks](08-surfaces.md), an [independent analysis of the six-face case](09-torus.md) and a [comparison of trajectories](10-evolution.md). For the [octant question](11-hull.md) we repeated the calculations on external models. The [scope of verification](12-scope.md) distinguishes checking the gluings and reproducing the first formula from solving the full 12-face problem.

The date of the work does not establish scientific priority. In particular, our literature review uncovered an earlier proof of a lower bound on the number of faces of a torus under more general conditions.

## 27 December 2026 · Blind search with eight planes

On [attempts 11 450 969 and 15 093 349](blind.md#eight-hits), the program constructed two realizations of the Mizhaev V2 type. We used random planes with no prescribed gluing. The comparison with known models took place after the search. The [first archive](blind.md#eight-hits) contains block reports for the first 15,100,000 trials of the main series. The [later checkpoint](../blind-results.md) covers 582,400,000 trials and includes these two models among its 28 finds. For the completed billion seven-plane attempts we saved all successful indices and block checksums.

## 28 December 2026 · Four vertices

[Snapshot cdc83f3](https://github.com/ahnevskiy/szilassi/commit/cdc83f325a1447ae8188925dffc652a9a0737a86) records the first gap under constraints and an example with a share of approximately 99.527676129%. Subsequent results include [threshold families](14-curvature-thresholds.md), [contact analysis](22-curvature-contacts.md) and [refined bounds](24-curvature-bound.md). We established the [peak on the boundary curve](20-curvature-curve.md) under 14 active constraints. At that stage the other active sets still required investigation. The [checks](reproduce.md#verifying-curvature-concentration) are internal.

## 28 December 2026 · Curvature on three gluings

The [global bound for the strict torus](39-curvature-supremum.md) settled the concentration question at the chosen thresholds. The [critical area](40-curvature-area.md) determines how far the area constraint may be increased without changing that bound. The [energy problem](41-energy-infimum.md) has a different answer, with a [family of limiting shapes](42-energy-limits.md).

The billion eight-plane trials yielded [43 models](47-eight-sample.md). For the two observed gluings we studied [the hull and defect signs](48-eight-hull.md) and [separated the energy infima](54-eight-gap.md). The arguments have been checked internally. The general hull problem remains open.

## How to cite a result

Specify the version, note number and a link containing the full commit hash. For example, to cite the verification of four extreme vertices in `v0.1.0`, use [Note 05](https://github.com/ahnevskiy/szilassi/blob/7d2944570331ac91bc975a6a4ff9a67c09cb9678/docs/05-four-vertices.md) and the [verification code](https://github.com/ahnevskiy/szilassi/blob/7d2944570331ac91bc975a6a4ff9a67c09cb9678/cmd/szilassi/curvature_test.go).

For subsequent results we record the date, statement, scope, verification method and prior work. For numerical experiments we record the run parameters, code version and stopping criterion.
