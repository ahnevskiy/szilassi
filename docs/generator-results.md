# Can a given hexagon be completed to a Szilassi polyhedron?

**English** · [Русский](generator-results.ru.md) · [All notes](../README.md)

Branch 02 · Experiment 2.2 · 27 December 2026 · [Search profiles](en/search-profiles.md) · [Verification](#verification)

**Random search found completions for 45 of 300 new bases. An exact follow-up found seven more.** Six of those seven already admit a solution on the original 121-level grid. The seventh requires at least 167 levels under the conventions below. This is a computer-assisted result for a fixed incidence scheme. It has not been externally reviewed.

[Compare all 300 bases](../experiments/generator/results-02/fixed-base-02/witness/compare.html) · [Download the table](../experiments/generator/results-02/fixed-base-02/witness/comparison.csv) · [Seven exact models](../experiments/generator/results-02/fixed-base-02/witness/seven-models.json)

## The two samples

In series C the base is a counterclockwise hexagon on the plane $z=0$. Each of its six edges carries a side plane. The [incidence scheme A](en/07-generator.md) fixes which triples of planes must meet at the 14 vertices. A success is a strict, embedded torus with 21 edges, one shared edge per pair of faces. The [blind plane search](en/blind.md) is a separate experiment.

For the side from $(u,v)$ to $(x,y)$, put $a=y-v$, $b=u-x$, $M=\max(|a|,|b|)$. Its plane is $6aX+6bY+kMZ=6(ax+by)$. In the standard profile, $k=i/5$ for an integer $i$ drawn uniformly from $[-60,60]$. The angular distribution is therefore nonuniform.

Each sample contains 100 convex bases, 100 with one reflex vertex, and 100 with two opposite reflex vertices. For each base we drew **one million fresh six-tuples**, including draws after the first success. The base, its order, the first side and its placement on the 65 × 65 grid were fixed.

| Base type | Previously successful bases completed | Successful draws | Fresh bases completed | Successful draws |
|---|---:|---:|---:|---:|
| Convex | 100/100 | 720,027 | 37/100 | 40,558 |
| One reflex vertex | 100/100 | 573,915 | 5/100 | 1,553 |
| Two opposite reflex vertices | 100/100 | 311,947 | 3/100 | 5,823 |
| **Total** | **300/300** | **1,605,889** | **45/300** | **47,934** |

- [Archived bases, full report](en/generator-results/fixed-base-01.md) · [Protocol](../experiments/generator/results-02/fixed-base-01/protocol.en.md) · [Per-base counts](../experiments/generator/results-02/fixed-base-01/per-base.csv). From 8,264 earlier successes in the standard seed-0 billion, each group was ranked by SHA-256 of `fixed-base-01/N`, where `N` is the one-based trial number. We took the first 100 per group and used seed `2026122702` for new tilts. This sample favors bases with abundant completions.
- [Fresh bases, full report](en/generator-results/fixed-base-02.md) · [Protocol](../experiments/generator/results-02/fixed-base-02/protocol.en.md) · [Per-base counts](../experiments/generator/results-02/fixed-base-02/per-base.csv). With seed `2026122704`, the first 22,596 trials filled all three quotas using planar criteria alone. The six draws preceding contour generation were retained for reproducibility. Fresh tilts used seed `2026122705`. Equal quotas make 45/300 a sample statistic, unsuitable as a population frequency for arbitrary bases.

For zero-based slot $s$ and one-based local trial $t$, the six indices use the first six draws of `counter-v1` at zero-based counter $10^6s+t-1$. The original GPU and CPU runs agreed for every trial. The original rational checks covered [1,605,889 hits and 300 controls](../experiments/generator/results-02/fixed-base-01/verification.json) and [47,934 hits](../experiments/generator/results-02/fixed-base-02/verification.json).

## From zero hits to a certificate

[Full report](en/generator-results/fixed-base-witness.md) · [Protocol](../experiments/generator/results-02/fixed-base-02/witness/protocol.en.md) · [Certificates](../experiments/generator/results-02/fixed-base-02/witness/witnesses.json) · [Audit](../experiments/generator/results-02/fixed-base-02/witness/check/report.json)

| Fresh bases | Random hits at 121 levels | Additional at 121 | First feasible at 167 | Excluded under the stated assumptions |
|---|---:|---:|---:|---:|
| Convex | 37 | 5 | 1 | 57 |
| One reflex vertex | 5 | 1 | 0 | 94 |
| Two opposite reflex vertices | 3 | 0 | 0 | 97 |
| **Total** | **45** | **6** | **1** | **248** |

An exploratory [dictionary of planar sign patterns](../experiments/generator/results-02/fixed-base-02/scored.json) matched all 45 bases with random hits and also 79 without hits. We kept it separate from the subsequent certificate calculation and from the random trial counts.

1. Repeating the [sign enumeration](en/05-four-vertices.md) gave 27,240 bracket assignments, 2,758 after the simplicity test and [21 remaining cases](../experiments/generator/results-02/fixed-base-02/sign-audit/cases.json) after bounding the number of reflex angles. Matching the planar signs under all 128 orientation choices left 122 bases and 322 compatible pairs of base and case. Zero planar entries were ignored for exclusion.
2. Only the height column of the plane matrix depends on the six tilts. The 15 four-plane determinants among the side planes and eight normal determinants away from the base therefore give **23 homogeneous linear forms**. Orienting their signs gives a strict system $Ak>0$ for each compatible pair.
3. For 269 systems the archive gives nonzero $w\geq0$ with $w^\mathsf{T}A=0$, contradicting strict positivity. These certificates exclude 70 more bases. The other 53 systems admit integer directions on 52 bases, with one base supporting two cases. Each supplied construction was checked as an embedded surface.
4. Overall, 178 bases failed the planar test and 70 failed the linear test. Of the 52 positive bases, 51 admit integer indices in $[-60,60]$. The six extra successes there and the 167-level example are separate from the random statistics.

The exclusions depend on completeness of the sign enumeration and the strict generator conditions, including the fourth-plane test. They concern these labeled contours with scheme A. [Note 15, Section 1](en/15-curvature-domain.md) later showed that in any strict realization of this gluing exactly three face planes pass through each vertex. Changing the first side, relabeling the faces, or changing the geometric assumptions would require a separate check.

### Why exactly 167 levels for C:15634?

The ordered contour in slot 63 is $(0,11),(3,12),(15,19),(25,31),(27,34),(23,41)$. For indices in $[-N,N]$, the least feasible radius is **83**. At that radius the only solutions are
$(-73,-83,-43,76,69,-49)$ and its negative. They give reflected embeddings. The common step is $12/83$ for the range $[-12,12]$. Positive changes to the common step rescale height.

Two of three matching sign cases have exact exclusion certificates. For the third, four necessary inequalities suffice to rule out smaller boxes. Two scans fix different triples of indices and optimize the remaining three by monotonicity. At $N=82$ the maxima of the required nonnegative forms are $-21$ and $-230$. Every smaller box is contained in this one. At $N=83$ one triple survives in the chosen orientation and its continuation is unique. All 23 signs, the embedding and its reflection were verified. This threshold gives no general optimum for other contours.

[Proof and scan details](../experiments/generator/results-02/fixed-base-02/witness/grid-check/README.en.md) · [Scan output](../experiments/generator/results-02/fixed-base-02/witness/grid-check/report.json) · [Reverse scan](../experiments/generator/results-02/fixed-base-02/witness/reverse.json) · [Exact coordinates](../experiments/generator/results-02/fixed-base-02/witness/grid-check/model-83.json)

## Earlier experiments behind the standard profile

| Experiment and full report | Sample and outcome |
|---|---|
| [2020 contour generator](en/generator-results/legacy-2020.md) | Within 100,000 trials at seed `20261227`, the original planar function supplied bases for successes 37,437 and 94,680. The rewritten implementation succeeded at 65,952. The 3D solver and verifier date from 2026 in both cases. Random consumption differs. [Three models](../experiments/generator/results-02/legacy-2020/models.html) |
| [Grid width](en/generator-results/grid-study.md) | Five million attempts per width, seeds 101–105, 25 tilt values. Widths 5, 9, 17, 33, 65, 129 and 257 gave **2, 20, 20, 29, 49, 48, 51** hits. The 2.45× ratio for 65 vs 17 describes the observed hit rate. A separate [4 × 4 construction](../experiments/generator/results-02/grid-study/tiny.json) demonstrates feasibility. |
| [Tilt resolution](en/generator-results/tilt-study.md) | Twenty million attempts per setting, seeds 201–210, common draws, width 65. At 25, 49, 128, 129, 257 and 121 levels we saw **146, 155, 150, 155, 153, 150** hits. The later 121-level run preserved all 25 original values. Comparing 25 and 128 gave 109 joint hits and 37 vs 41 discordant pairs, with no clear advantage. |
| [First GPU prototype](en/generator-results/gpu-study.md) | At 16,777,216 attempts the median of five runs was 4.754 s on 12 CPU threads vs 0.145 s with GPU filtering and CPU completion, a 32.9× speedup. All outcomes agreed, including 146 hits. A separate single billion-trial run took 5.518 s, plus 7.059 s for independent verification of 8,264 hits. |

An earlier [CPU scaling experiment](../experiments/generator/results-02/parallel-c/measured-c.json) used [revision 983c017](https://github.com/ahnevskiy/szilassi/tree/983c0178ba59e36156ee516717aafd9b743b4e3f), Go 1.24.13, the historical 17 × 17 profile and blocks of 256. With 100,000 trials and seed `20261227` the medians of five runs were 1.080 s for one worker and 0.204 s for twelve (**5.30×**). The 12-worker control matched every serial outcome in order, and all timings reproduced the counts and the hit at 65,952. Hardware, code versions and workloads differ across measurements. These ratios cannot be multiplied.

The prototype used a zero-based counter. Adding one to every [archived GPU hit ID](../experiments/generator/results-02/gpu-study/billion-hits.json) recovers the standard seed-0 subset of the [published catalog](../experiments/generator/base-catalog.json). The shorter runs are nested prefixes. See the [production GPU benchmark](en/gpu-search.md) for the later implementation.

## Verification

Run from the repository root with Python 3.10+ and Go 1.22+ using their standard libraries. These commands read the archived data and use the repository geometry checks. References to revision `983c017` in the reports identify the starting point for local experimental changes. That commit predates the additional search programs. No GPU or Algebraic installation is required.

~~~sh
python -B experiments/generator/results-02/verify.py --replay-archive
python -B experiments/generator/results-02/fixed-base-02/sign-audit/runner.py
python -B experiments/generator/results-02/fixed-base-02/witness/check/check.py
python -B experiments/generator/results-02/fixed-base-02/witness/grid-check/runner.py
python -B experiments/generator/results-02/fixed-base-02/witness/reverse.py
~~~

- The [data checker](../experiments/generator/results-02/verify.py) reconstructs the historical successes, 219 grid and 909 tilt successes, compares all prototype IDs with the catalog, checks both samples and all seven new models. The archive stores positive gaps between successive successful trial numbers, starting from zero per slot, as [XZ-compressed JSON](../experiments/generator/results-02/fixed-base-01/trial-gaps.json.xz). The flag regenerates 1,605,889 tilt vectors and compares the SHA-256 of the entire reconstructed original JSON with the original audit. Omit the flag for a quicker check. The [fresh sample](../experiments/generator/results-02/fixed-base-02/results.json.gz) retains all 47,934 hits and their tilts.
- The [sign audit](../experiments/generator/results-02/fixed-base-02/sign-audit/runner.py) injects a test via a temporary Go overlay, enumerates the sign cases again and checks the planar matches. The [certificate checker](../experiments/generator/results-02/fixed-base-02/witness/check/check.py) takes those cases as inputs, reconstructs the linear forms independently, verifies all certificates and checks the signs of every fresh random hit. It checks full geometry for the certificate constructions and one random hit per successful fresh base.
- The last two commands reproduce the complementary scans at the threshold. Archived hashes describe the original files. Some exported tables have normalized LF line endings. The public checkers compare the mathematical outputs using this checkout. The commands do not repeat the GPU timings, reclassify hundreds of millions of rejected trials or rerun every original rational check.
