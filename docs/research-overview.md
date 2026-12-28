# Szilassi polyhedra and pairwise adjacent faces

**English** · [Русский](research-overview.ru.md) · [All notes](../README.md)

Research snapshot · 28 December 2026 · [Contents](../README.md) · [Offline research map](research-map.html) · [Reproduction guide](en/reproduce.md)

Can the convex hull of a polyhedron whose faces are pairwise adjacent have more than four vertices? **The general question is open.** We study embedded closed polyhedral surfaces with simple planar faces. A pair of faces can share several disjoint edges in the wider problem. Requiring exactly one common edge for every pair changes the class of surfaces.

The links below connect the ten branches of our Algebraic research journal to the public arguments, experiments and data. Each mathematical note and search report is available in English and Russian. Results have been checked within the project and await external review. An open journal entry can have partial results or a solution under extra hypotheses.

## What the searches found

| Branch | Question and evidence |
|---|---|
| 01 · Reconstruction | Given [the incidence pattern](en/01-szilassi.md), intersect triples of planes and check the surface. [Two of 147 parameter choices](en/02-find-szilassi.md) work in a small symmetric family. The timing measures reconstruction with the pattern already supplied. |
| 02 · Random bases | With a fixed gluing, the [original three series](en/07-generator.md) produced 1,142, 266 and 1 successful trials out of 100,000 each. In a separate [fixed-base study](generator-results.md), random tilts succeeded on 45 of 300 new bases. Directed search added seven. The bases were sampled by quota, so 52/300 is specific to this experiment. |
| 03 · Shape space | A [certified path](en/07-generator.md) connects a reference torus to a random realization. The gallery of [two eight-face examples](eight.html) illustrates another open problem, maximizing enclosed volume at fixed diameter for the Mizhaev V2 gluing. |
| 04 · Convex hull | The [strict seven-face argument](en/05-four-vertices.md) gives four extreme vertices. A [separate verifier](../experiments/strict7/README.en.md) checks the finite enumeration. The [octant witness question](en/11-hull.md) remains open in the wider class. |
| 05 · Reentrant corners | [Compare two genus-three examples](en/03-inward-corners.md). Join face labels when the pair shares two edges. The resulting graph is an eight-cycle for Mizhaev V2 and two four-cycles for Röst–Vígh. |
| 06 · Search without a prescribed gluing | The [seven-plane pilot](en/blind.md) produced 47 pairwise affinely inequivalent tori with the same gluing in 100,000 trials. The [billion eight-plane trials](blind-results.md) gave 43 genus-three models, 24 Mizhaev V2 and 19 Röst–Vígh. |
| 07 · Curvature evolution | The [first descents](en/10-evolution.md) led to different shapes. For the strict torus the [exact energy infimum](en/41-energy-infimum.md) is 48π²/7. The limiting defects are fixed up to relabelling, but the [limiting shapes](en/42-energy-limits.md) have two free parameters. [Explore the limits](../experiments/energy7/view.html). |
| 08 · Four vertices | Six vertices have positive angular defect in the strict Szilassi case. How much of that positive curvature can the four hull vertices carry? See the bounds below. |
| 09 · Eight-face polyhedra | In [both fixed gluings](en/48-eight-hull.md) the four extreme vertices carry all the positive curvature. [Compare the 43 finds](curvature-09-report.html). The minimum possible energy is a separate question, discussed below. |
| 10 · A strict 15-face polyhedron | Among [16 gluings of genus 11](../experiments/strict15/README.en.md), any strict embedding would have to be asymmetric. On maps 12 and 13 we found 14 simple faces and one self-crossing face. [Inspect the remaining contacts](strict15-search.html). All 16 gluings remain open. |

For genus one, a [computer-assisted classification](en/09-torus.md) addresses the case with multiple shared edges under its stated hypotheses. For higher genus see the [surface checks](en/08-surfaces.md) and [scope of the search](en/12-scope.md). Repeatedly finding the same gluing in a sample cannot establish uniqueness.

## How small can curvature energy be?

We minimize $E=\sum_v K_v^2$, where $K_v$ is the angular defect in radians, without lower bounds on lengths, areas or volume. For [Röst–Vígh](en/52-eight-rv.md) the infimum is 152π²/7 and is unattained. For [Mizhaev V2](en/54-eight-gap.md) we obtain 87π²/4 < inf E ≤ 244π²/11. The two infima therefore differ by more than π²/28. The exact Mizhaev V2 value remains open. These bounds concern whole realization classes. The [sample minima](en/47-eight-sample.md) are measured on only 43 models.

## How close can the four vertices of the strict torus get to 100%?

At a vertex let $K$ be $2\pi$ minus the sum of incident face angles, including reflex angles. Let $C$ be the sum of $K$ at the four hull vertices divided by the sum of all positive $K$. With no size constraints, an [affine stretch](en/05-four-vertices.md) gives $C\to1$ while two other vertices still have positive defect at every finite stretch.

Normalize the diameter to one. Require every edge to have length at least 0.02, every face to have area at least 0.01 and the enclosed volume to be at least 0.01. The [global result](en/39-curvature-supremum.md) is

$$
0.99795416695418331804972925 < \sup C = C_* < 0.99795416695418331804972926.
$$

The value $C_*$ is defined by the [boundary equations](en/17-curvature-peak.md). **No strict realization attains it.** Up to isometry and relabelling, all maximizing sequences have the same limit. Thirteen of the fourteen vertices approach a common plane while the volume stays at least 0.01. Four face planes coincide and two nonadjacent vertices merge in the limit.

**How much does face area matter?** For the same edge and volume bounds the supremum is unchanged for every minimum area from zero through $a_*\approx0.05455839656$. It [decreases quadratically](en/40-curvature-area.md) just to the right of that threshold.

**What happens as we relax the constraints?** Write $e,a,w$ for the lower bounds on edge lengths, face areas and volume. As all three tend to zero with $e,w>0$ and $a\ge0$, the gap $1-\sup C$ has order $\min\{w^2,e\max(a,w)\}$. Two types of deformation give the leading term, one by flattening the model and the other by shortening edges. With $e=0.02$ and $a=0.01$ held fixed instead, the ratio $(1-\sup C)/w^2$ tends to $40.0134377264\ldots$ as $w\downarrow0$. This limit alone gives no error bound at $w=0.01$.

The [interim report](en/36-branch-08.md) records the cases left after the earlier bounds. The [final argument](en/39-curvature-supremum.md) combines the closed intervals. The computer-assisted proof awaits external review.

| Part of the argument | Reading order |
|---|---|
| Why a gap exists and which thresholds force it | [13 · Initial gap](en/13-curvature-gap.md), [14 · Thresholds](en/14-curvature-thresholds.md) |
| Bounds on the two remaining positive defects | [15 · Domain](en/15-curvature-domain.md), [16 · Normal cones](en/16-curvature-cones.md), [19 · Cross sections](en/19-curvature-slices.md), [24 · Earlier bound](en/24-curvature-bound.md), [31 · Without an area bound](en/31-curvature-global.md), [34 · Separated sections](en/34-curvature-separation.md) |
| Which shapes can attain the boundary value | [17 · Local peak](en/17-curvature-peak.md), [20 · Boundary curve](en/20-curvature-curve.md), [29 · Boundaries C and D](en/29-curvature-boundary.md), [33 · Neighbouring strip](en/33-curvature-transfer.md) |
| Why every strict model falls short | [37 · Projection](en/37-curvature-projection.md), [38 · Three edges](en/38-curvature-middle.md), [39 · Exact supremum](en/39-curvature-supremum.md) |
| Earlier exclusions by profile | [18 · Angle profiles](en/18-curvature-angles.md), [21 · Decision procedure](en/21-curvature-decision.md), [22 · Contact profiles](en/22-curvature-contacts.md), [23 · First exclusions](en/23-curvature-exclusion.md), [28 · Five remaining angle profiles](en/28-curvature-candidates.md) |
| Conditions for a local maximum among strict models | [25 · Plane translations](en/25-curvature-slide.md), [27 · Active constraints](en/27-curvature-variation.md) |
| How the gap vanishes | [26 · Short edges](en/26-curvature-orders.md), [30 · Existence of a leading coefficient](en/30-curvature-scales.md), [32 · Transition between regimes](en/32-curvature-transition.md), [35 · Fixed edge threshold](en/35-curvature-flat.md) |

## Checking the evidence

The [search protocol](en/search-rules.md) specifies how trial numbers, seeds and comparisons are recorded. The [GPU implementation](en/blind-gpu.md) and [verification pipeline](en/blind-pipeline.md) have separate timing measurements. Rechecking saved hits verifies the models. Reproducing counts of rejected trials requires replaying the recorded ranges.

To explore the geometry, download the repository and open the [interactive map](research-map.html), [curvature lab](../cmd/szilassi/view.html) or [gallery of 47 tori](blind.html) in a browser. GitHub displays the HTML source. The [journal questions](en/publications/README.md) link back to numbered branches of the map.
