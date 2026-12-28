**English** · [Русский](README.ru.md)

# The Szilassi polyhedron

The Szilassi torus has seven planar faces. Each shares an edge with every other face. This repository reconstructs the torus from planes and explores a question about its geometry. Why do **six vertices have positive angular defect while only four are vertices of the convex hull**?

[Research overview](docs/research-overview.md) · [Research questions](docs/en/publications/README.md) · [Reproduce the results](docs/en/reproduce.md) · [Independent check of the seven-face case](experiments/strict7/README.en.md)

**Open question.** Must every embedded closed polyhedral surface with simple planar faces, each pair sharing an edge, have a tetrahedral convex hull? The general problem and the case allowing several shared edges per pair require separate arguments. [Priority for the general conjecture is unresolved](docs/en/03-inward-corners.md). The results below have been checked within this project and await external review.

## Explore the models offline

Download the repository and open any of these files in a browser. GitHub displays the HTML source. Use the language switch on each page to view the same experiment in Russian.

| File | Try this |
|---|---|
| [Research map](docs/research-map.html) | Start with branch 01. In branch 08, stretch the torus and watch the fraction of positive curvature carried by the four extreme vertices. |
| [3D curvature lab](cmd/szilassi/view.html) | Translate plane 0 without tilting it. Edge lengths change while angular defects stay fixed. Then start the evolution. |
| [Deformation path](docs/generator-path.html) | Move the slider from a reference torus to the only hit in series C. Both are in a common affine coordinate system. |
| [8,754 base shapes](docs/base-shapes.html) | Compare outlines side by side or overlay them. [Read about the distribution of notches](docs/en/base-shapes.md). |
| [47 tori](docs/blind.html) | Rotate the models found without a prescribed gluing. The first is trial 285. |
| [Two eight-face models](docs/eight.html) | Compare two realizations of Mizhaev V2. Zoom in, select one face or show the convex hull. |

## Two ways to search

**Without a prescribed gluing.** The program samples planes and reconstructs the vertices, edges and face cycles. The genus is unspecified. In a [checkpoint covering 582,400,000 eight-plane trials](docs/blind-results.md), all 28 models have genus three. Sixteen match Mizhaev V2 and twelve match Röst–Vígh. The [first two hits](docs/en/blind.md#eight-hits) are included in those 28.

**With a prescribed gluing.** The generator samples a planar base and tilts the side planes. For [52 of 300 fresh bases](docs/generator-results.md), we found tilts that work. Random trials succeeded on 45 bases and directed search added seven. The bases were sampled by quota.

## Mathematical notes

In the **strict case**, the torus is embedded, with seven simple hexagons in distinct planes. The intersection of any two faces is exactly one shared edge. Edges have positive length and consecutive sides are noncollinear. The notes are chronological. Branch numbers refer to themes on the research map.

**[Four vertices · Branch 08](docs/en/39-curvature-supremum.md).** With diameter one, edge lengths at least 0.02, face areas at least 0.01 and enclosed volume at least 0.01, the supremum of the share of positive curvature on the four hull vertices is **approximately 99.79541669541833%**. No strict model attains it. Every maximizing sequence approaches the same shape up to isometry and relabelling. The computer-assisted proof awaits external review.

| Note | Main result | Branch |
|---|---|---|
| [01. Gluing the torus](docs/en/01-szilassi.md) | The strict gluing is unique up to relabelling. | [01](docs/research-map.html#1), [06](docs/research-map.html#6) |
| [02. Finding coordinates](docs/en/02-find-szilassi.md) | Two of 147 parameter choices work. A continuous deformation connects the two models. | [01](docs/research-map.html#1), [02](docs/research-map.html#2), [03](docs/research-map.html#3) |
| [03. Notches and convex hulls](docs/en/03-inward-corners.md) | The Szilassi example and two eight-face models have tetrahedral hulls. Includes earlier observations. | [04](docs/research-map.html#4), [05](docs/research-map.html#5) |
| [04. Angular defects](docs/en/04-curvature.md) | Translating a plane preserves defects as long as edge directions and their order persist. | [07](docs/research-map.html#7) |
| [05. Four extreme vertices](docs/en/05-four-vertices.md) | Geometry and [sign enumeration](cmd/szilassi/curvature_test.go) give six positive and eight negative defects. Exactly four of the six positive vertices are extreme. | [04](docs/research-map.html#4), [08](docs/research-map.html#8) |
| [06. Shape evolution](docs/en/06-evolution.md) | Six runs from three initial shapes show an edge shrinking. A common limit as numerical tolerances tend to zero remains conjectural. | [07](docs/research-map.html#7), [07.5](docs/research-map.html#7.5) |
| [07. Generator and deformation path](docs/en/07-generator.md) | Three series of 100,000 trials gave 1,142, 266 and 1 hits. The last connects to the reference model. | 01–03 |
| [08. Surface checks](docs/en/08-surfaces.md) | We checked surfaces with 4, 7 and 8 faces, their angles and the limits on widening notches within an affine class. | 05–06 |
| [09. Could there be a different torus?](docs/en/09-torus.md) | Two enumerations rule out six faces under the stated assumptions. An earlier result is discussed. | 06 |
| [10. Comparing trajectories](docs/en/10-evolution.md) | The end shapes differ. Translating a plane permits further descent. | 07–08 |
| [11. Hull and octant](docs/en/11-hull.md) | We checked 447 plane sets and [models with up to 24 faces](experiments/controls/README.en.md). | 04 |
| [12. Scope](docs/en/12-scope.md) | We checked 59 twelve-face gluings and found 16 abstract fifteen-face types in a restricted sample. | 06 |
| [13. A gap below 100%](docs/en/13-curvature-gap.md) | At the first thresholds from note 10, an example reaches approximately 99.527676129%. The initial upper bound is 99.9997838%. | [08.3](docs/research-map.html#8.3) |
| [14. Which thresholds matter?](docs/en/14-curvature-thresholds.md) | Edge length and volume together force a gap. Without either constraint the supremum is 100%, even with the area threshold of 0.01. | [08.4](docs/research-map.html#8.4) |
| [15. All strict shapes](docs/en/15-curvature-domain.md) | With no size thresholds, strict models are path connected up to relabelling and reflection. Includes a parametrization and necessary conditions on maximizing sequences. | [08.3](docs/research-map.html#8.3) |
| [16. Common normals](docs/en/16-curvature-cones.md) | A bound on the sum of the defects at the two positive non-extreme vertices. | [08.5](docs/research-map.html#8.5) |
| [17. A local maximum](docs/en/17-curvature-peak.md) | A verified strict example and a family approaching a limit with a share of about 99.7954166954%. | [08.5](docs/research-map.html#8.5) |
| [18. Degenerating angles](docs/en/18-curvature-angles.md) | A table of 42 angles, 21 possible degeneration profiles and 52 limiting parameter cases. | [08.3](docs/research-map.html#8.3) |
| [19. Cross sections](docs/en/19-curvature-slices.md) | Relating sections to volume gives an upper bound of 99.970976%. | [08.5](docs/research-map.html#8.5) |
| [20. The boundary curve](docs/en/20-curvature-curve.md) | Under the chosen 14 equalities the best limit is unique up to isometry. | [08.5](docs/research-map.html#8.5) |
| [21. Testing a rational threshold](docs/en/21-curvature-decision.md) | A polynomial reduction, SMT-LIB export and limitations of direct solution. | [08.5](docs/research-map.html#8.5) |
| [22. Face contacts](docs/en/22-curvature-contacts.md) | There are 48 contact dimension profiles, 52 with self-contacts and 76 accounting for coincident vertices. | [08.3](docs/research-map.html#8.3) |
| [23. Excluding angle profiles](docs/en/23-curvature-exclusion.md) | This step left at most seven angle profiles and 24 contact profiles as candidates for optimality. | [08.5](docs/research-map.html#8.5) |
| [24. Global upper bound](docs/en/24-curvature-bound.md) | The intermediate bound was 99.955060%. Note 31 lowers it to 99.87%. | [08.5](docs/research-map.html#8.5) |
| [25. Translating face 0](docs/en/25-curvature-slide.md) | Which combinations of equalities are necessary for a local maximum in the strict class? | [08.5](docs/research-map.html#8.5) |
| [26. Short edges](docs/en/26-curvature-orders.md) | For small edge, area and volume thresholds $e,a,w$, the gap $1-\sup C$ has order $\min\{w^2,e\max(a,w)\}$. | [08.4](docs/research-map.html#8.4) |
| [27. Active constraints](docs/en/27-curvature-variation.md) | At a local maximum among strict models, at least two of 29 constraints are active. If there are exactly two, only 13 of 406 pairs remain possible. | [08.5](docs/research-map.html#8.5) |
| [28. Further exclusions](docs/en/28-curvature-candidates.md) | Excluding RT and SU leaves at most five angle profiles and 20 labelled contact patterns. | [08.5](docs/research-map.html#8.5) |
| [29. Boundaries C and D](docs/en/29-curvature-boundary.md) | The limit in note 17 is optimal on both boundaries. Equality determines the shape up to isometry and relabelling. | [08.5](docs/research-map.html#8.5) |
| [30. Leading coefficients](docs/en/30-curvature-scales.md) | A leading coefficient exists along power laws under uniform bounds on the order of the gap. | [08.4](docs/research-map.html#8.4) |
| [31. Bound without area restrictions](docs/en/31-curvature-global.md) | At unit diameter, minimum edge length 0.02 and minimum volume 0.01 imply **$\sup C<99.87\,\%$** even without an area threshold. | [08.5](docs/research-map.html#8.5) |
| [32. Two limiting regimes](docs/en/32-curvature-transition.md) | As all three thresholds tend to zero, the smaller of the terms for flattening and short edges gives the leading term at every ratio. | [08.4](docs/research-map.html#8.4) |
| [33. Near C and D](docs/en/33-curvature-transfer.md) | For plane parameter difference $0<s\le0.005$, every strict model stays below the limiting value in note 17. | [08.5](docs/research-map.html#8.5) |
| [34. Separated sections](docs/en/34-curvature-separation.md) | At the three original thresholds, $\sup C<99.848\,\%$. A strict model reaching $C_*$ would require $0.005<s<0.1$. | [08.5](docs/research-map.html#8.5) |
| [35. Vanishing volume](docs/en/35-curvature-flat.md) | At $e=0.02$ and $0\le a\le0.013$, the ratio $(1-\sup C)/w^2$ tends to $40.0134377264\ldots$ as $w\downarrow0$. | [08.4](docs/research-map.html#8.4) |
| [36. Interim report](docs/en/36-branch-08.md) | Earlier proofs and the interval still open at that stage. | [08.5](docs/research-map.html#8.5) |
| [37. Projection](docs/en/37-curvature-projection.md) | Projected lengths exclude the large slopes in two ranges of section separations. | [08.5](docs/research-map.html#8.5) |
| [38. Three short edges](docs/en/38-curvature-middle.md) | Combining $AP,PR,UY$ closes the rest of the strip $0.005\le s\le0.1$. | [08.5](docs/research-map.html#8.5) |
| [39. Exact supremum](docs/en/39-curvature-supremum.md) | $\sup C=C_*$, unattained. Thirteen vertices approach one plane in every maximizing sequence. | [08.5](docs/research-map.html#8.5) |
| [40. Critical face area](docs/en/40-curvature-area.md) | The same value holds up to $a_*\approx0.05455839656$. Just above it the loss is quadratic. | [08.5](docs/research-map.html#8.5) |

## Run from source

Set the environment variable `SZILASSI_LANG=ru` for Russian messages from the planar generator and the Szilassi search. With Go 1.22 or later, run these commands from the repository root.

~~~sh
go run ./cmd/szilassi
go test -count=1 ./...
~~~

The first prints the coordinates and builds a portable `szilassi.html`. The second tests the Go generators and calculations. The separate command `go run .` runs the restored 2020 planar generator and saves `map.png`.

- [Blind search](docs/en/blind.md) — run `go run ./cmd/blind -faces 7 -seed 2026122717 -trials 1000`. On Windows x64, the [GPU backend](docs/en/blind-gpu.md) supports seven and eight planes. Use `-backend gpu` for OpenCL and `-stream` to process multiple blocks in one invocation.
- [Long runs](docs/en/blind-pipeline.md) — three Python processes independently verify previous blocks while the GPU searches. SQLite lets the queue resume at the first unconfirmed trial. See the [eight-plane background queue](experiments/blind/background/README.en.md) and the [index of all 376,674 successful seven-plane trials](experiments/blind/seven-billion.jsonl).
- [Fixed gluing](docs/en/search-profiles.md) — run `go run ./cmd/szilassi -experiment search` for one million trials on a 65 × 65 grid with 121 tilts. The guide also covers the historical 17 × 17 and high-resolution 257 × 257 profiles.
- [GPU search with a fixed gluing](docs/en/gpu-search.md) — on Windows x64 with OpenCL, run `go run ./cmd/szilassi -backend gpu -profile standard -seed 0 -attempts 100000000`. On an RTX 3070 and Ryzen 5 3600X, search took 0.212 s and the compiled program took 0.557 s overall. All 872 models from 100 million trials matched the CPU results.

[Search rules](docs/en/search-rules.md) require replayable trials, comparing every outcome against a baseline and repeated timings on identical inputs. The [CPU audit](docs/en/cpu-audit.md) covers eight changes and 6,950,002 trials.

[Project history and citation](docs/en/history.md) · [Release v0.1.0](https://github.com/ahnevskiy/szilassi/tree/v0.1.0) · [Language and maintenance guide](docs/localization.md)

Codex assisted with the code, computational checks and research notes in 2026.
