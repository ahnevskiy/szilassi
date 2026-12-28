# Reproducing the calculations

**English** · [Русский](../reproduce.md) · [All notes](../../README.md)

[Contents](../../README.md) · [Research map](../research-map.html) · [Version history](history.md)

Run all commands from the repository root. A browser is sufficient to view an archived model. The generators require Go 1.22 or later. The Go and JavaScript tests use standard libraries, so no npm packages are needed.

## Fifteen faces and genus 11

The [branch 10 guide](../../experiments/strict15/README.en.md) lists the certificates and hashes. The command below builds the Go search program and replays the 48 distinct trajectories shown in the [face viewer](../strict15-search.html). It checks each final configuration independently. The larger archive verifies all 9,090 stored records. These checks do not restart the interrupted search without symmetry.

~~~sh
python -B experiments/strict15/search/replay.py
~~~

## Audit of the public snapshot · 28 December 2026

Run the following offline check on an unpacked copy before comparing the numerical results.

~~~sh
python -B tools/localization.py
~~~

The [language check](../localization.md) compares both editions, links and the research map. The numerical and geometric checks are separate. The [completed billion eight-plane trials](../blind-results.md#eight-billion) yielded 43 models of genus 3, comprising 24 Mizhaev V2 and 19 Röst–Vígh realizations. [Branch 09](#curvature9) rechecks all 43 saved models.

The earlier CPU audit replayed the three original 100,000-trial series, the seven-plane pilot and the 28 successful trials in the [582,400,000-trial checkpoint](../blind-results.md#eight-prefix). All 28 models matched the saved face cycles and split into 16 Mizhaev V2 and 12 Röst–Vígh realizations. These 28 are included in the 43.

We also checked the block index for the separate billion seven-plane trials and repeated the geometry checks on the [31 external controls](../../experiments/controls/README.en.md). The audit did not replay the full long runs or repeat the GPU timings. These internal checks leave open whether the two eight-face types exhaust all possibilities. Each mathematical result has its own assumptions and review status.

## Repeating the blind search with random planes

The [search protocol](blind.md) gives the ranges and CPU verification commands. For Windows x64, the [OpenCL guide](blind-gpu.md) explains how to compare inputs, rejections and models for seven and eight planes. This experiment belongs to branch 06, step 6.2.

To repeat timings from search startup through writing a verified block to SQLite, use the [queue protocol](blind-pipeline.md). It also gives commands for pausing and resuming a series.

For [the first two Mizhaev V2 finds](blind.md#eight-hits), you can replay the individual attempts and verify the gluing. The [standalone background queue](../../experiments/blind/background/README.en.md) reproduces the continuation of the series. Check the seven-plane index and run the search tests from the project root.

~~~sh
python -B -m experiments.blind.seven_index
python -B -m unittest experiments.generator.test_base_shapes experiments.blind.test_verify experiments.blind.test_stream experiments.blind.test_pipeline experiments.blind.test_queue experiments.blind.background.test_prepare
python -B -m unittest experiments.blind.test_view_eight experiments.blind.background.test_breakdown experiments.blind.background.test_display
~~~

<a id="energy7"></a>

## Branch 07 · Energy of the seven-face Szilassi polyhedron

[Interactive model](../../experiments/energy7/view.html) · [Infimum](41-energy-infimum.md) · [Numerical protocol](46-energy-experiment.md) · [Verifier](../../experiments/energy7/verify_all.py)

Use a fresh Python environment with assertions enabled. The recorded run used Python 3.12.10, Go 1.24.13 and Node.js 24.14.0. Make sure `go` and `node` are on the search path. The [pinned packages](../../experiments/energy7/requirements.txt) also cover the full branch 09 check.

~~~sh
python -m pip install -r experiments/energy7/requirements.txt
python -B experiments/energy7/verify_all.py --grid --fit
~~~

The verifier works in temporary storage. With no flags it checks the certificates and reference calculations for Notes 41–46, including the curvature flow and symmetry tests. The `--grid` option adds 144 runs and 18 continuations. The `--fit` option repeats 28 exploratory optimizations. The latter do not enter the proof. The trajectory digests include the Node.js version. Floating-point results can also differ across platforms and numerical libraries.

<a id="curvature9"></a>

## Branch 09 · Curvature of eight-face surfaces

[Interactive models](../curvature-09-report.html) · [All 43 hits](47-eight-sample.md) · [Energy bounds](54-eight-gap.md) · [Verifier](../../experiments/curvature9/replay.py)

Python 3.12 with assertions enabled suffices for the standard check. The full check also uses SymPy and mpmath. If you have not installed the branch 07 packages, run the first command below.

~~~sh
python -m pip install sympy==1.14.0 mpmath==1.3.0
python -B experiments/curvature9/replay.py --full
~~~

The script verifies the hashes of [the search report](../../experiments/curvature9/complete8.json) and [the type labels](../../experiments/curvature9/types8.json). It regenerates the planes for every hit from seed `2026122718` and the trial number, checks exact geometry and face bijections, and recomputes [the CSV table](../../experiments/curvature9/sample.csv) for 43 hits and two separate references. It checks the totals for trials 10,001–1,000,010,000. It does not regenerate the 998,301,176 empty or 1,698,781 degenerate trials.

The same command checks the certificates and energy bounds in Notes 47–54, compares 16 normalized JSON results with [the recorded hashes](../../experiments/curvature9/expected.json) and compares the CSV byte for byte. Without `--full`, the standard library suffices. That mode verifies the supplied rational estimates, skipping their symbolic reconstruction and the independent high-precision angle calculation. Both modes check the supplied RUP proofs without a SAT solver. Add `--out DIR` to keep outputs in a new directory.

## Verifying curvature concentration

[Note 13](13-curvature-gap.md) gives the justification for the bound and the experimental thresholds. The first command checks the canonical labeling of 21 tables. The second computes bounds on the share using integer equations for the seven planes.

~~~sh
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
python -B -m experiments.evolution.concentration
python -B -m unittest experiments.evolution.test_concentration
~~~

### Checking the refinements in branch 08

For the [threshold families](14-curvature-thresholds.md), [boundary of shape space](15-curvature-domain.md) and [contact table](22-curvature-contacts.md), the Python 3.12 standard library suffices. Leave Python assertions enabled. The `-O` option disables some checks.

~~~sh
python -B -m experiments.evolution.flat
python -B -m experiments.evolution.short_edges
python -B -m experiments.evolution.check_limits
python -B -m experiments.evolution.check_angles
python -B -m experiments.evolution.check_contacts
python -B -m experiments.evolution.check_coincidences
~~~

The reference counts are 21 sets of degenerate angles among the 42 angles, 52 parameter combinations and 76 labeled sets accounting for vertex coincidences. With all three thresholds imposed, no edges disappear.

For the [strict example and local maximum](17-curvature-peak.md), [curve](20-curvature-curve.md), [excluded cases](23-curvature-exclusion.md) and [upper bound](24-curvature-bound.md), run

~~~sh
python -B -m experiments.evolution.projective
python -B -m experiments.evolution.local_peak
python -B -m experiments.evolution.curve
python -B -m experiments.evolution.check_slices
python -B -m experiments.evolution.exclude_dr
python -B -m experiments.evolution.slices_bound
python -B -m unittest experiments.evolution.test_flat experiments.evolution.test_short_edges experiments.evolution.test_angles experiments.evolution.test_contacts
python -B -m unittest experiments.evolution.test_peak experiments.evolution.test_decision experiments.evolution.test_slide
~~~

The two peak calculations give $C_*=0.99795416695418331804972925\ldots$ in the limit. The two angle cases use 455 and 23,649 nodes. The 764 rectangles reproduce the earlier bound of 99.955060% in note 24. Note 31 below improves it to 99.87%. Neither the [polynomial system export](21-curvature-decision.md) nor a local optimizer is required.

### Checking the new results in branch 08

Use Python 3.12 with assertions enabled. These local checks use only the standard library and run on CPU. The [branch report](36-branch-08.md) distinguishes the mathematical arguments from the finite checks. The results await external review.

For all finite checks of branch 08, including the Go and Python classifications and the Node.js replay, run the [combined check](../../experiments/evolution/check_branch.py). It reads the stored results without updating them. Allow several minutes for the large covers. To repeat individual results, use the commands below.

~~~sh
python -B -m experiments.evolution.check_branch
~~~

**Notes 26–29.** Start with [short edges](26-curvature-orders.md), [necessary conditions for a local maximum](27-curvature-variation.md) and [the remaining angle profiles](28-curvature-candidates.md). Then check [boundaries C and D](29-curvature-boundary.md). This last argument reuses the curve calculation from note 20.

~~~sh
python -B -m experiments.evolution.check_orders
python -B -m unittest experiments.evolution.test_orders
python -B -m unittest -v experiments.evolution.test_variation
python -B -m experiments.evolution.check_candidates
python -B -m experiments.evolution.screen_d
python -B -m experiments.evolution.boundary_d
python -B -m experiments.evolution.curve
~~~

Expect 13 possible pairs of active constraints when exactly two are active, at most five angle profiles and at most 20 labelled contact patterns. The boundary check visits 43,351 nodes over 13 covers, bounds 13 derivatives strictly below zero and recovers $C_*$.

**Notes 30–33.** The [existence proof](30-curvature-scales.md) has no separate program. The commands below check the [global upper bound](31-curvature-global.md), examples and constants for the [two limiting regimes](32-curvature-transition.md) and the [strip near C and D](33-curvature-transfer.md).

~~~sh
python -B -m experiments.evolution.global_bound
python -B -m experiments.evolution.check_flat_orders
python -B -m unittest experiments.evolution.test_flat_orders
python -B -m experiments.evolution.check_transfer
python -B -m unittest -v experiments.evolution.test_boundary_d
~~~

- The global calculation checks 698,401 terminal boxes to a maximum depth of 44. Without a minimum area the certified interval is **99.7954166954% < sup C < 99.87%**. The exact supremum and its attainment remain open.
- As all three thresholds tend to zero, the flattening coefficient is $35.726112423\ldots$. The short-edge coefficient for equal area and volume thresholds in note 26 is $8.925418375\ldots$.
- The strip check tests 300 rational inputs and visits 311,305 nodes over 103 covers. For plane parameter difference $0<s\le0.005$, every strict model satisfies $C<C_*$.

**Note 34.** The [section bounds](34-curvature-separation.md) use 14 adjacent intervals in the separation parameter. With all three original thresholds the resulting bound is **99.7954166954% < sup C < 99.848%**. The first command checks several million boxes. Allow several minutes.

~~~sh
python -B -m experiments.evolution.separation
python -B -m unittest -v experiments.evolution.test_global_bound
~~~

**Note 35.** For the [volume limit at fixed edge threshold](35-curvature-flat.md), run

~~~sh
python -B -m experiments.evolution.check_fixed_orders
python -B -m unittest experiments.evolution.test_fixed_orders
~~~

The four interval checks use 16, 3, 4 and 354 subboxes. With the original edge and area thresholds, $(1-\sup C)/w^2$ tends to $40.0134377264\ldots$ as the volume threshold $w$ tends to zero. The separate rational example gives approximately 40.0134377412 when the gap is divided by its squared volume.

**Notes 37–39.** The [projection](37-curvature-projection.md) and [three-edge estimates](38-curvature-middle.md) exclude 369,170 and 737,511 terminal boxes, respectively. [Note 39](39-curvature-supremum.md) combines the ranges and proves that the supremum is unattained. The first three commands are included in the combined check. The last is an optional repeat with different partitions and a finer grid for the projection.

~~~sh
python -B -m experiments.evolution.check_near
python -B -m experiments.evolution.check_middle
python -B -m unittest -v experiments.evolution.test_near experiments.evolution.test_middle
python -B -m experiments.evolution.check_repartition
~~~

**Note 40.** The [area threshold check](40-curvature-area.md) computes all seven face areas on the limiting model and their derivatives in two coordinate systems. This command is also included in the combined check.

~~~sh
python -B -m experiments.evolution.check_area
~~~

## Checking the random-base experiments and other gluings

For new series C runs, use the [three random search modes](search-profiles.md). The commands below reproduce the archived experiments with their original parameters.

To check the GPU speedup, use the [paired CPU and GPU benchmarks](gpu-search.md). The same guide explains the comparison of every index and independent verification of saved solutions.

These experiments used Go 1.24.13, Python 3.12 and Node.js 24. From the project root of the unpacked copy, run

~~~sh
go test -count=1 ./...
go vet ./...
go run ./cmd/szilassi -experiment main -trial C:65952
node --test cmd/szilassi/lab.test.js experiments/evolution/evolution.test.js
python -B -m unittest experiments.topology.test_topology experiments.hull.test_check experiments.surfaces.test_verify experiments.controls.test_witnesses
python -B -m experiments.topology.charts
python -B -m experiments.topology.audit
python -B -m experiments.topology.large
python -B -m experiments.hull.check
~~~

The checks require only standard libraries and archived data. Expected results are 1 409 solutions in the three main series, 447 distinct lists of planes, 0 survivors out of 330 496 candidates in the six-face check and 59 distinct gluings in the 12-face catalog. For 15 faces, expect 16 classes among the first 60 results of the restricted generator.

Two additional experiments use external input data. To retrieve the [31 control surfaces](../../experiments/controls/README.en.md) you need network access or a previously downloaded directory. Checking formula 1 requires a [separate release of Polyhedraproof](12-scope.md). This set of checks does not include full verification of the refutations of all 59 formulas.

## Obtaining two Szilassi shapes

~~~sh
go run ./cmd/szilassi
go run ./cmd/szilassi -index 2 -html second.html
~~~

Both commands check 147 parameter sets and find 2 solutions. The first saves to `szilassi.html` the shape with coefficients `(2, −1, −3)`. The second saves to `second.html` the shape `(1, −1, −3)`. The terminal displays the rational coordinates of the 14 vertices. The generated HTML file is portable on its own. Repeating the run overwrites the selected file.

To check a larger grid, use `-limit 12`. Expect 283 solutions out of 7 500 sets. [Note 02](02-find-szilassi.md) describes the parameters, traversal order and timing method.

## Checking the gluing and convex hull

~~~sh
go test -count=1 ./...
go vet ./...
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
~~~

The first two commands run tests and static analysis. The last shows the progress of the seven-face checks. Look for this line in the output of `TestCurvatureSigns`

~~~text
brackets 27240, simple 2758, R <= 10: 21
~~~

The sign relations leave 27 240 assignments. Face simplicity reduces the count to 2 758. The bound on the number of reflex angles leaves 21 sign assignments. Each has a separate check of the candidate extreme vertices. This count does not determine the number of geometric shapes.

- [Note 01](01-szilassi.md) gives a separate enumeration of gluings in Python 3. Expect two lines of triples related by relabeling.
- [Note 05](05-four-vertices.md) explains the reduction from geometry to a finite check, including special positions of the planes. The argument requires no symmetry of the generated models.

### Repeating the strict Szilassi check in Python

The [standalone package](../../experiments/strict7/README.en.md) uses only the Python 3.12 standard library. From the repository root, run

~~~sh
python -B experiments/strict7/verify.py
python -B experiments/strict7/audit.py
python -B experiments/strict7/reference.py
python -B -m unittest discover -s experiments/strict7 -v
~~~

The first command enumerates the gluings and signs afresh, then compares the result with the [certificates](../../experiments/strict7/certificates.json). Expect 120 labeled gluings in one orbit and the same counts as in Go, namely 27 240, 2 758 and 21. The second command checks the 42 witnesses of nonextremality in the saved tables. Checking completeness of the list requires the first run. The third command verifies the exact geometry of the reference model and the limits of the defects under stretching. The last runs seven tests. Use the [run log and checksum](../../experiments/strict7/RUN.en.md) to compare results.

## Repeating the six curvature experiments

Tested in Node.js 24.14.0.

~~~sh
node --test cmd/szilassi/lab.test.js
node cmd/szilassi/flow.js
~~~

The second command prints six lines of JSON. Compare the step count `steps`, final energy `end` and shortest-edge-to-diameter ratio `edgeRatio` with the [table in Note 06](06-evolution.md). For instance, for `a = 2` and a threshold of `guard = 0.02`, the first series accepted 111 steps and reached a final energy of about 99.337 rad². This is a numerical experiment.

## Repeating the planar boundary experiment

~~~sh
go run . -v 6 -r 1000 -seed 42 -img map.png
~~~

The file `map.png` will contain a hexagon on a 1000 × 1000 grid. Without `-seed` the program chooses and prints the initial seed. Save it together with the parameters and code version. On Windows you can perform the same run with `.\make.bat -seed 42`.

- `-v` sets the number of vertices, starting at three. It cannot exceed the number of grid points.
- `-r` sets the side length of the image from 2 to 8192 pixels. At the upper limit the RGBA buffer occupies 256 MiB.
- `-attempts` limits the number of attempts to construct the entire boundary. The default is 1000. Each successive vertex gets up to 64 random candidates before construction restarts. Exhausting the attempts does not prove that construction is impossible.

In series C the seven-plane search command calls the planar boundary generator. [Note 07](07-generator.md) describes how to reproduce the random base and all six tilts. The standalone generator command saves only the boundary.

## Where to find the implementation

| Task | Files |
|---|---|
| Spatial search and HTML export | [Command and family of planes](../../cmd/szilassi/main.go), [exact geometry](../../cmd/szilassi/geometry.go), [checks](../../cmd/szilassi/geometry_test.go), [benchmarks](../../cmd/szilassi/search_test.go) |
| Checking signs and extreme points | [curvature_test.go](../../cmd/szilassi/curvature_test.go) |
| Interactive model | [Page](../../cmd/szilassi/view.html), [geometry](../../cmd/szilassi/lab.js), [evolution](../../cmd/szilassi/flow.js), [controls and rendering](../../cmd/szilassi/viewer.js), [tests](../../cmd/szilassi/lab.test.js) |
| 2020 generator | [Command](../../main.go), [boundaries](../../internal/polygon/polygon.go), [segments](../../internal/polygon/segment.go), [PNG output](../../internal/polygon/canvas.go), [tests](../../internal/polygon/polygon_test.go) |

In the source tree, `view.html` loads three JavaScript files from the same directory. The Go command embeds those files and the coordinates of the selected model in one page.
