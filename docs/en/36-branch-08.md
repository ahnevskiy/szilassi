# 36. Four vertices. Branch 08 report and verification

**English** · [Русский](../36-branch-08.md) · [All notes](../../README.md)

28 December 2026 · [Research map](../research-map.html#8) · [Reproduction commands](reproduce.md#verifying-curvature-concentration)

> **Historical report at commit `e3705e1`.** The open case in § 6 was subsequently resolved. [Note 39](39-curvature-supremum.md) gives the supremum, proves nonattainment and identifies the unique limiting shape. The report below records the earlier state of the investigation.

**Can four vertices carry all the positive curvature of a Szilassi polyhedron?** No. Every strict realization has six vertices with positive curvature. With no metric thresholds the share at the four extreme vertices can approach 100% as closely as desired. With our three thresholds, even the supremum is strictly below 100%.

The main open question is whether the best known limit is globally optimal. Normalize the diameter to one and require every edge to have length at least 0.02, each face to have area at least 0.01 and the enclosed volume to be at least 0.01. The [new bound](34-curvature-separation.md) is

$$
\boxed{99.7954166954\,\%< C_*\le\sup\mathcal C<99.848\,\%}.
$$

The interval is less than 0.052584 percentage points wide. The previous upper bound in [Note 24](24-curvature-bound.md) was 99.955060%. The interval is now roughly three times narrower. All results below have been checked within this project. External review and formal verification remain outstanding.

## 1. What is being measured

The strict class consists of embedded tori made of seven simple planar hexagons in distinct planes. Each pair of faces meets precisely in one common edge. Edges have positive length, and consecutive sides are noncollinear. The conclusions here do not cover the eight-face models with several common edges per pair.

At a vertex $v$ take the angular defect $K_v$. Write $H$ for the sum at the four extreme vertices and $P,Q$ for the other two vertices of positive defect. Then

$$
K_v=2\pi-\sum_{f\ni v}\alpha_{fv},\qquad
\mathcal C=\frac{H}{H+K_P+K_Q}.
$$

Only positive defects enter the denominator. The signed sum over the torus is zero. The measurements of the six trajectories in the [evolution experiment](06-evolution.md) concern a different objective. Their apparent flattening alone cannot establish global optimality.

## 2. Answers to the five questions

**08.1. Signs and hull.** The [finite classification](05-four-vertices.md) gives six positive and eight negative defects. Exactly four of the six positive vertices are extreme. The hull is a tetrahedron in this class. The same question for an arbitrary number of faces is separate.

**08.2. Unrestricted concentration.** Stretch the reference model along $(1,1,0)$. The four extreme defects tend to $2\pi$ each, the other two positive defects tend to zero. Consequently $\sup\mathcal C=1$, and no strict realization attains it. Normalizing the diameter makes the enclosed volume tend to zero.

**08.3. Uniform gap.** Positive lower bounds on shortest edge and volume at unit diameter force a [uniform gap](13-curvature-gap.md). At our length and volume thresholds we have [an upper bound of 99.87%](31-curvature-global.md) even with no minimum face area.

**08.4. Necessary thresholds.** At the stated values, dropping either length or volume restores the unattained supremum 1 even if every face still has area at least 0.01. [Two explicit families](14-curvature-thresholds.md) establish the two directions.

**08.5. Exact value and attainment.** Open. The [rational strict example](17-curvature-peak.md) satisfies

$$
0.99795416695418234<\mathcal C<0.99795416695418237.
$$

A sequence of feasible strict models approaches a different value

$$
0.99795416695418331804972925<C_*<0.99795416695418331804972926 .
$$

At the limit four planes coincide and two nonadjacent vertices merge. We have a feasible sequence and a limit outside the strict class. This leaves two possibilities to check. A competing model could exceed the limit, or a strict model could attain a global supremum equal to that limit.

## 3. Where a competing model could still occur

- **Coinciding planes.** [Note 29](29-curvature-boundary.md) determines the maximum on both boundaries C and D. All vertices except one lie in a common plane. With [Note 15](15-curvature-domain.md) this accounts for all limits with coinciding planes. Equality singles out the [limit of Note 17](17-curvature-peak.md) up to labelling and isometry. The proof derives the 13 additional equalities before invoking the [one-dimensional calculation](20-curvature-curve.md).
- **Distinct planes.** The two planes through $AB$ meet $CD$ at fractions $u,v$ measured from $C$. Write $s=v-u$. The [near-boundary calculation](33-curvature-transfer.md) excludes $0<s\le0.005$. The [separated-section bound](34-curvature-separation.md) excludes $s\ge0.1$. Any strict realization with $\mathcal C\ge C_*$ therefore needs **$0.005<s<0.1$**. On $0.025\le s\le0.1$ we further have $\mathcal C<0.99834$.
- **Angle and contact patterns.** [Notes 18](18-curvature-angles.md) and [22](22-curvature-contacts.md) classify 21 patterns of angle degeneration and 76 labelled contact patterns including vertex coincidences. After [the exclusions](28-curvature-candidates.md), at most five angle patterns remain, the empty pattern and R, S, C, D. At most 20 labelled contact patterns remain. The empty angle pattern includes strict shapes and some limits with contacts.
- **Active constraints.** [Note 27](27-curvature-variation.md) requires at least two of the 29 metric inequalities to be equalities at a local maximum in the strict class. If exactly two hold with equality, only 13 of the 406 unordered pairs survive. Eleven involve volume. In profile S with the chosen labelling a single active volume constraint can be replaced, at unchanged limiting value, by volume together with $QS$ or $ST$ at minimum length. Cases with three or more equalities still matter.

## 4. How the gap vanishes

Write $G=1-\sup\mathcal C$. Let $e,a,w$ be the lower bounds on edge lengths, face areas and volume. Two distinct questions have different leading coefficients.

**All three thresholds tend to zero.** For $e,w>0$ and $a\ge0$, with no restrictions on the ratios, [Note 32](32-curvature-transition.md) gives

$$
G(e,a,w)=(1+o(1))\min\left\{
\frac{324\sqrt3}{5\pi}w^2,\ ew S_{a/w}\right\}.
$$

One family flattens, the other shortens edges. The first coefficient is about 35.7261. The planar minimum in [Note 26](26-curvature-orders.md) gives $S_1=8.925418375\ldots$. For $a=w$ the two leading terms cross at $e/w=4.002738126\ldots$.

**Only the volume threshold tends to zero.** [Note 30](30-curvature-scales.md) gives existence under the stated hypotheses. [Note 35](35-curvature-flat.md) determines the coefficient for the original length threshold, uniformly over $0\le a\le0.013$.

$$
\lim_{w\downarrow0}\frac{G(0.02,a,w)}{w^2}
=40.01343772640198\ldots .
$$

This describes a limit. Substituting $w=0.01$ into its leading term does not give a certified value at the original thresholds.

## 5. What was checked

The [reproduction guide](reproduce.md) lists the commands. We ran the computations on CPU with assertions enabled in a clean export. The checks fall into three groups.

From the repository root, the [combined check](../../experiments/evolution/check_branch.py) runs the classification, the evolution replay, the tests and the interval certificates. It requires Python, Go and Node.js. We used Python 3.12.10, Go 1.24.13 and Node.js 24.14.0.

~~~sh
python -B -m experiments.evolution.check_branch
~~~

1. **Classification and examples.** The Go tests and the [second implementation in Python](../../experiments/strict7/README.en.md) reproduce the classification. The filter leaves 2,758 pairs of sign tables and then 21 admissible sign assignments. A separate audit checks the 42 witnesses of nonextremality. We also checked the stretching limit, the two threshold families, the rational strict example and its embedding, and compared the six evolution runs with the stored results. The 21 sign assignments and 21 angle profiles count different objects.
2. **Limit cases and coefficients.** We reproduced the angle, contact and coincidence tables, the earlier exclusions and the local and one-dimensional calculations. For Note 29 the checks visit 43,351 nodes over 13 covers and enclose 13 negative derivatives. For Note 33 they visit 311,305 nodes over 103 covers and check 300 rational projections. Note 35 uses four interval checks totalling 377 subboxes. We also recalculated its coefficient with 100-digit arithmetic.
3. **Bounds for the whole class.** [Note 31](31-curvature-global.md) covers 698,401 terminal boxes. A separate numerical calculation checked the final leaves after an endpoint choice in a development version had been corrected. [Note 34](34-curvature-separation.md) covers 2,484,989 terminal boxes in 14 closed ranges, with maximum depth 82. The programs use outward rounding and check coverage by exact integer arithmetic. A second run using the same inequalities with 16 different ranges checked 2,469,576 terminal boxes and reproduced the bounds.

The combined branch run includes 65 evolution tests, 7 tests in the separate classification package and 9 Node.js tests. A wider repository check passed all 152 Python tests collected by module name, the Go test suite and Go vet. Those 152 include both the 65 evolution tests and the 7 classification tests.

The alternative partition can be replayed independently of the default choice of cuts. It uses the same interval inequalities. From the repository root run the following Python code with assertions enabled.

~~~python
from itertools import pairwise
from experiments.evolution import separation as s

s.constants()
cuts = (5, 10, 20, 25, 60, 100, 125, 150, 250, 370, 550, 730, 850, 900, 940, 970, 1000)
total = volume = 0
for left, right in pairwise(cuts):
    theta = 55 if left < 25 else 60 if left < 100 else 74
    counts, depth, area = s.cover(left * s.N // 1000, right * s.N // 1000, theta * s.N // 100)
    total += sum(counts.values())
    volume += area
assert total == 2_469_576
N = s.N
assert volume == (14*N) * (3*N//8) * (94*N//100)**2 * (995*N//1000) * N
~~~

**A reproducibility issue found during the audit.** The arctangent cache previously keyed entries by argument alone. A calculation at 100 digits could change the width returned by a later calculation at 72 digits, which caused an order-dependent test failure. The cache now distinguishes decimal contexts. A regression test interleaves 100, 72 and 28 digits. The isolated certificates and the repeated mixed run agree on the reported bounds.

Additional numerical tests of the new angular inequalities and rounding serve as diagnostics. They do not prove a universal claim by sampling. The [polynomial formulation](21-curvature-decision.md) was exported and tested for $488/489$. No exact solver decision for the global optimum is claimed. The calculations concern the strict seven-face problem only.

## 6. Next test that would settle the main question

A proof of $\mathcal C<C_*$ for every strict realization in $0.005<s<0.1$ would settle both questions. The supremum would be $C_*$ and would be unattained. One verified strict example above $C_*$ would disprove that proposed value. To narrow the remaining interval, the next estimates should keep the lengths of $AP,ED,UY$ coupled to the same section angles. Any argument using only the 13 pairs must also cover configurations with more active constraints and limits with contacts.
