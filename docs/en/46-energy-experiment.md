# 46. 144 descent runs and first contacts

**English** · [Русский](../46-energy-experiment.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.4](../research-map.html#7.4) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [10](10-evolution.md) · [41](41-energy-infimum.md) · [42](42-energy-limits.md) · [43](43-energy-symmetry.md) · [44](44-energy-ricci.md) · [45](45-energy-paths.md)

Internal checks only. External mathematical review is pending. All paths below are relative to [experiments/energy7](../../experiments/energy7/).

**With identical algorithm settings, three starts gave distinguishable final shapes. The results are particularly sensitive to the choice of tilt directions.**

The new experiments use the original rule for updating the seven planes. For all 144 final states we recomputed vertices from the plane equations, treating stored binary coefficients as exact rationals. A separate replay of the six initial trajectories of Note 10 matched all checkpoints and final statistics.

## Why compare shapes separately from energy

In a strict Szilassi realization angular defects depend only on face directions and fixed turn signs. Translating a plane parallel to itself moves vertices and preserves angles. To compare shapes first divide all 91 intervertex distances by each shape's diameter. For each of the 42 gluing automorphisms find the maximum absolute difference. Take the smallest of these 42 values. The difference between defect vectors K can be minimized independently over the same permutations.

## Experimental design

| Parameter | Values |
|---|---|
| Starting family | a = 1, 1.5, 2 |
| Mode | Single tilt or symmetric pair |
| Traversal | Forward or reverse |
| Basis rotation | 0°, 22.5°, 45°, 67.5° |
| Initial step | 0.01, 0.02, 0.04 rad |
| Length threshold | 0 |
| Geometric tolerance | 10⁻⁹ |
| Improvement threshold | 10⁻¹² max(1, current energy) |
| Resolution | 10⁻¹⁰ rad |

This gives 3 × 2 × 2 × 4 × 3 = 144 runs. Ties within tolerance still favour the first move. The settings are deterministic and use no random numbers. Four runs exceeded the original 1,500-step cap. We repeated them with identical inputs, raising only the safety cap to 20,000 in a separate in-memory copy of the module. Runs 10, 15, 46, 51 accepted 3,896, 2,091, 3,898, 2,091 steps respectively. Repeats do not increase the run count.

## Results

| Basis | Single tilt energy, rad² | Paired tilt energy, rad² |
|---|---:|---:|
| 0° | 91.980–93.172 | 96.998–100.171 |
| 22.5° | 93.813–95.339 | 99.380–100.043 |
| 45° | 108.802–110.604 | 108.811–110.590 |
| 67.5° | 89.322–92.190 | 98.138–100.981 |

The lowest observed energy was 89.3217594311 rad² at a=1.5, basis rotation 67.5°, forward traversal, single tilts and initial step 0.04 rad. The best paired result was 96.9976000429 rad². Paired tilts gave lower energy in 12 of 72 matched comparisons. No run establishes a minimum. All values lie well above the 67.6772873218 rad² of Note 41.

| One factor changed | Pairs | Range of shape distances |
|---|---:|---:|
| Starting a | 144 | 0.027567…0.257783 |
| Basis by 22.5° | 108 | 0.101658…0.633313 |
| Adjacent initial steps | 96 | 0.004473…0.110197 |
| Traversal order | 72 | 0…0.000000006 |
| Single vs paired tilt | 72 | 0.004592…0.582572 |

Comparing different starts, the maximum angular defect difference minimized over 42 permutations ranged from 0.046914 to 0.474798 radians. Within trajectories, after resolution 10⁻⁶ the additional shape change stayed below 0.00000568 diameters. This observation concerns the numerical tolerances used. Convergence when all tolerances vanish together remains unproved.

## What stops the motion

At the last accepted plane configuration of each of the 72 single-tilt runs, try 28 directions in its own basis at two scales. When one row of plane coefficients changes linearly, every vertex and quadruple determinant is affine in the segment parameter. Convert the IEEE coefficients to integers and compare fractions to locate the first zero. For contacts we also checked signs and positions on both sides of the root.

| Trial outcome | Step 0.02 rad | Last small step |
|---|---:|---:|
| Edge collapse | 1,150 | 0 |
| Contact | 502 | 0 |
| Numerical tolerance rejection | 215 | 1,378 |
| Insufficient improvement | 149 | 638 |
| Total | 2,016 | 2,016 |

First edge collapses occurred 414 times each for quadruples 0123 and 0456, and 161 times each for 0156 and 0234. In 251 trials vertex 136 touched the interior of edge 023–235 on face 3. In 251 more vertex 346 touched the interior of 056–256 on face 6. There were zero intersections before the first root. Immediately after it two sides crossed the indicated edge. These continuations were rejected.

The program's stopping condition must be distinguished from the exact sequence in Note 45. On that sequence the fastest shrinking edges are 023–034 and 056–016. Across 144 numerical runs the shortest final edge was always 012–023 or 045–056. Its final size of about 10⁻⁹ diameters depends on tolerance and resolution.

## Verification

First grid.cjs checks the earlier results and saves the run states. Then events.cjs studies continuations in each run's own basis. The generated grid.json also includes diagnostics in the common standard basis. The event table above uses events.json. The script grid_verify.py independently verifies strict incidences, simplicity, relative face positions and genus for all shapes. It computes angles from boundary cycles with rational rounding control. The discrepancy from the lab energy is below 10⁻¹⁰ rad². Distance comparisons check integer square root bounds with spacing 10⁻¹⁴. The numerical search itself made decisions in floating point.

## Continuing until the step rounds to zero

In the browser ../../cmd/szilassi/flow.js stops at resolution $10^{-6}$ or the safety cap. The main series above refined the step to $10^{-10}$. A separate half-to-zero series removed just the limit on halvings. Calls to the original lab.step start at 0.02 rad using single tilts, the original basis, forward order and zero length threshold. While the step is positive, halve it on failure. Keep the relative improvement threshold $\eta=10^{-12}$.

For the default geometric tolerance $\epsilon=10^{-9}$ we first checked exact agreement of move count, energy and shortest edge against Note 10 at $10^{-10}$. Continuing gave the following results.

| Start | Extra moves | Last accepted step, rad | Final energy, rad² |
|---|---:|---:|---:|
| a = 1 | 12 | 4.657·10⁻¹² | 92.9614264902 |
| a = 1.5 | 10 | 9.313·10⁻¹² | 92.9070590237 |
| a = 2 | 14 | 1.863·10⁻¹¹ | 92.5168387881 |

Each run took 1,069 halvings before rounding to zero, including the last test at the smallest positive binary64 number $2^{-1074}$. This exhausts the halving sequence for this program. Final shape distances for start pairs (1 and 1.5), (1 and 2), (1.5 and 2) respectively lie in

$$
[0{,}07031994637137,0{,}07031994637139],\quad
[0{,}13664632473958,0{,}13664632473960],\quad
[0{,}07055518621067,0{,}07055518621069].
$$

We also varied $\epsilon$ by powers of ten from $10^{-7}$ to $10^{-12}$, giving 18 runs including the default ones. All final coefficients passed rational checks. We recomputed the angles and 91 distances independently. For a fixed start and different $\epsilon$ the discrepancy was at most 0.00009722 diameters. For different starts and the same $\epsilon$ it always exceeded 0.07031. A separate in-memory module copy allowed tolerance changes without modifying the project code.

### Why fixed tolerances matter even in exact arithmetic

The plane equations use normalized normals, and $D$ denotes model diameter. For any edge with endpoints $v=ijk$ and $w=ij\ell$ the absolute determinant of four plane rows equals

$$
|\det(n_i,n_j,n_k)|\,|n_\ell\cdot(v-w)|\le |v-w| .
$$

For this quadruple the program checks the same determinant up to row permutation. The geometric filter requires magnitude strictly greater than $\epsilon D$. Thus **even at zero explicit length threshold, every accepted state has all edges longer than $\epsilon D$** under exact operations. This is a geometric barrier to the degeneration in Note 42.

A second reason concerns improvement. Each accepted move decreases energy by a fraction greater than $\eta$. At fixed $\eta>0$ the bound $\mathcal E>48\pi^2/7$ implies finitely many accepted moves. Moreover for $\eta=10^{-12}$ and $\epsilon>0$ in exact arithmetic no single tilt of size $\alpha\le10^{-13}\epsilon$ can improve enough. Indeed every pair of normals belongs to a vertex triple with absolute determinant above $\epsilon$. Thus $|n_i+n_j|\ge|n_i\times n_j|>\epsilon$. During a small tilt the distance to the opposite direction remains greater than $\epsilon/2$. As in Note 43, in stereographic coordinates centred at $n_i$ each $|z_j|\le4/\epsilon$, and the gradient of an individual defect in $n_i$ has norm at most $8/\epsilon$. Six angular defects vary, with $|K|<2\pi$. Hence

$$
 |\Delta\mathcal E|\le \frac{192\pi}{\epsilon}\,\alpha
 \le 192\pi\cdot10^{-13} < 10^{-12}\frac{48\pi^2}{7}.
$$

Use the short arc between the original and trial directions obtained by normalizing the segment between two plane rows. For an admissible move the determinant signs persist along it. This estimate concerns the mathematical rule in exact arithmetic. The trajectories above used binary64 on the specified Node.js version.

Keeping both tolerances while removing the resolution limit alone therefore gives no common degenerate limit. Removing all three simultaneously is a separate question. The scripts zero.cjs and zero_verify.py generate the full trace zero.json and the summary zero-verified.json.

## Separate exploration without imposed symmetry

An early exploration used 28 L-BFGS-B starts in the transformed parameter box [−5,5]¹⁴. Initial values use the pair (2026122807, index from 0 to 27) in numpy.random.default_rng. The cap was 1,600 iterations. Only 9 of 28 returns flagged successful convergence. Run 17 gave the best observed value of 72.5267270817 rad². All 28 results are preserved. The proof of the global bound is independent of this partial search.

## Reproducing Notes 41–46

From the repository root in an isolated Python environment run

~~~sh
python -m pip install -r experiments/energy7/requirements.txt
python -B experiments/energy7/verify_all.py --grid --fit
~~~

Tested on Windows x64 with Python 3.12.10, the [pinned packages](../../experiments/energy7/requirements.txt), Node.js 24.14.0 and Go 1.24.13. The original lab used Git revision `6a39f9ac40016329e319924d7c45ad0f75d31b70`. Keep Python assertions enabled.

The program runs the checks in a temporary directory using code from the current checkout. Without options it replays the computational lemmas, matrices, geometry checks and path examples. The `--grid` option adds 144 trajectories and 18 continuations. For the large files `grid.json`, `events.json` and `zero.json` it compares SHA-256 digests after JSON normalization. The files are generated afresh and removed on exit. The repository retains the [checks on 144 trajectories](../../experiments/energy7/grid-verified.json) and [checks on 18 continuations](../../experiments/energy7/zero-verified.json). The `--fit` option also checks [28 exploratory runs](../../experiments/energy7/explore-open.json).

The series data include the Node.js version. On another platform or with another math library the last moves and numerical results may differ, triggering a comparison failure. The integer covers in Note 41 are independent of these numerical trajectories.
