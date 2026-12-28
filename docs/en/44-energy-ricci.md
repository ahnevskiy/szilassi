# 44. The first Ricci flow step and its projections

**English** · [Русский](../44-energy-ricci.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.3](../research-map.html#7.3) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [04](04-curvature.md) · [10](10-evolution.md) · [43](43-energy-symmetry.md) · [46](46-energy-experiment.md)

Internal checks only. External mathematical review is pending. The scripts and data for this note are in [experiments/energy7](../../experiments/energy7/), in the `flow` subdirectory.

**At the a=2 reference model, motions of the seven planes cannot produce the requested length rates. Both projections onto plane motions initially increase energy.**

## Intrinsic metric and extrinsic geometry

**Summary**

Each of the seven faces admits two tilts and a normal translation. Six of these 21 parameters affect only the position and orientation of the model. This leaves 15 degrees of freedom to vary 21 lengths. A dimension count is insufficient, since the requested rates could happen to lie in those 15 directions. Below we give a linear relation obeyed by every plane motion. The intrinsic flow violates it already on the edges of the original hexagons.

Let ℓᵢⱼ(u) = ℓᵢⱼ(0) exp((uᵢ+uⱼ)/2), u(0)=0 and u′ᵢ(0)=−Kᵢ. Here Kᵢ equals 2π minus the sum of interior angles at vertex i, in radians. A torus has mean defect zero. Cutting a face along straight diagonals without adding vertices preserves its angle sums over the triangles. Thus every such triangulation requires the same rate Rᵢⱼ = (log ℓᵢⱼ)′ = −(Kᵢ+Kⱼ)/2 on each original edge.

For any plane motion at least one of the 21 edges has rate error at least 2.0080234365927404. The smallest possible maximum error is 46.8169349898% of the largest absolute requested rate on the original edges. This ratio of norms refers to rates. It gives neither a percentage error for each individual edge nor a finite length change of 46.8%. Using exp(uᵢ+uⱼ) with the same u′ doubles the absolute rates while preserving the ratio and the obstruction.

Requiring scaling on diagonals too locally allows only similarities. This second conclusion needs no angle estimates.

### 1. From seven planes to an explicit matrix

Rows (n₁,n₂,n₃,d) specify n·x=d. Face indices run from 0 to 6.

~~~text
f   n1   n2   n3   d
0    0    0    1   0
1    6    0    2   6
2    0    2   -1   6
3   -2    2   -3   6
4   -6    0    2   6
5    0   -2   -1   6
6    2   -2   -3   6
~~~

Vertex ijk is xᵢⱼₖ = Nᵢⱼₖ⁻¹ (dᵢ,dⱼ,dₖ)ᵀ, where the three normals form the rows of N. The triples and cycles are listed in flow.py. Two labels sharing two digits form an edge. Coordinates in certificate.json were checked against experiments/surfaces/models/szilassi.json.

To fix the freedom to rescale equations, hold the first nonzero coordinate of each normal fixed. Denote the other spatial coordinates by xᵣ,xₛ in natural order. The parameter velocity p for plane f consists of (d′, −n′ᵣ, −n′ₛ). Differentiating n·x=d gives

$$
n_f\cdot x_i^{\prime}=p_{f,0}+p_{f,1}x_{i,r}+p_{f,2}x_{i,s}.
$$

Solve the three equations for the planes at i with the same matrix N. We obtain x′ᵢ = Tᵢ p. Put

> Aᵢⱼ = (xᵢ−xⱼ)ᵀ (Tᵢ−Tⱼ) / ‖xᵢ−xⱼ‖²,
>
> Bᵢⱼ,ᵥ = 1/2 for v=i or v=j and 0 otherwise.

Then A p gives (log ℓ)′. On the 21 original edges the flow problem becomes A p = −B K. Every motion of seven planes preserving the labelled gluing near the reference model satisfies this linearization, even with simultaneous changes in all tilts and offsets.

The file matrix.csv gives the full matrix H. The first 21 vertex pair rows and 21 numeric columns form A. The next 14 columns are −B. The last seven rows give the mandatory diagonals in part 3. Omit the header and the text column pair when indexing from zero. For example, for 012–016, x₀₁₂−x₀₁₆ = (0,5,0), so (log ℓ)′ = (y′₀₁₂−y′₀₁₆)/5. The seven coefficient triples in the first row of A are

> (7/15,7/15,−13/30) (−1/30,1/15,0) (1/10,1/10,0)
>
> (0,0,0) (0,0,0) (0,0,0) (1/10,−1/5,0).

Set J=(0,…,11,13,14,16). Rows 0,…,14 and columns J of A give

> det = 5326149057869 / 18052409970273163161600 ≠ 0.

The kernel of A contains six independent infinitesimal rigid motions, hence rank is exactly 15. The rank of B is 13. The edge graph is connected and bipartite, so the kernel consists of alternating constants on its parts. On original edges [A,−B] has rank 21. For all 21 rows and columns J,21,…,25,27 the determinant modulo 65537 is 12423. The JSON gives exact fractions for three minors.

### 2. A rigorous certificate using only original edges

Take w in the row order of matrix.csv

> (83054700,35750970,0,46944630,0,46944630,0,83054700,0,
>
> 35750970,0,0,−162718380,−5283768,1522345,−5283768,17147403,

> −103408100,−92146080,17147403,1522345).

Direct multiplication gives wᵀA=0 and ‖w‖₁=737680192. For every velocity p,

> ‖R−A p‖∞ ≥ wᵀ(R−A p)/‖w‖₁ = −wᵀB K / 737680192 = δ.

Rational interval evaluation yields

> 2.008023436592740414345752 ≤ δ ≤ 2.008023436592740414345753.

Thus incompatibility already holds without diagonals. The weights w sum to zero. Adding a constant to all rates u′ cannot help.

To check the bound without transcendental libraries, let a and b at each face vertex point to the previous and next vertices. For the acute part use arctan(‖a×b‖/|a·b|), treating a right angle separately. For a·b<0 take the supplement to π. For a reflex angle subtract from 2π. The sign of (a×b)·n detects reflex angles, where n is the oriented double area vector of the face. A positive sign means reflex in this order of a,b. All signs are exact. Enclose each square root of a rational between consecutive multiples of 10⁻³⁸ by integer square root. For arctangent take reciprocals first for t>1. For 1/2<t≤1 use

> arctan(t)=π/4−arctan((1−t)/(1+t)).

Use arctan(1/2)+arctan(1/3) for π/4. For 0≤t≤1/2 sum 64 terms of the alternating series, rounding each term outward. The remainder lies between zero and t¹²⁹/129. All endpoint operations are rational.

To attain the minimax bound retain the 15 unknowns p with indices J and set the others to zero. On the 15 edges with wᵢ≠0 impose

> Aᵢ p + sign(wᵢ) δ = Rᵢ.

Select one solution by requiring equal residual errors on rows 2 and 10 (012–124 and 045–145). The resulting 16×16 matrix is invertible. Symbolic elimination expresses all 16 unknowns as linear functions of K. The last is exactly −wᵀB K / 737680192. For the six remaining edges the same rational intervals give |Rᵢ−Aᵢ p| < 1.871 < δ. Thus δ equals minₚ‖R−A p‖∞ on the 21 edges. For a complete triangulation it gives only a lower bound.

### 3. From prescribed flow rates to arbitrary conformal factors

Consider straight internal diagonals on each face without new vertices. A hexagon has 14 combinatorial triangulations. Enumerate them recursively by the triangle on the closing side. A valid triangulation has all triangles oriented like the face. This is also sufficient. Off the edges the triangle winding numbers sum to the winding number of the original simple polygon since interior sides cancel. Positive orientations give onefold coverage of the interior. A second script independently checks diagonal visibility and absence of crossings.

The valid triangulation counts for faces 0,…,6 are (14,2,1,2,2,1,2). All 224 combinations contain the following seven diagonals

> face 1   016–135   016–145
>
> face 2   023–124   023–246   235–246

> face 3   023–136   136–235.

Add them to the original edges. Now H=[A,−B] has 28 rows and 35 columns. For all 28 rows and columns J,21,…,33 the exact determinant is

> −15658486068441061811176994530262923019 / 418744954101191410895815697896410314660904960000.

Its residue modulo 65537 is 11120. Thus rank is 28. The seven-dimensional kernel contains six independent rigid motions and uniform scaling with constant u′. These seven directions are independent and exhaust the kernel.

For a local finite deformation write the 28 equations

> log(ℓᵢⱼ(p)/ℓᵢⱼ(0)) − (uᵢ+uⱼ)/2 = 0

in the same local plane coordinates and variables u. Their derivative H has maximum rank. By the implicit function theorem the local solution set is a smooth seven-dimensional manifold. The family of similarities with uᵢ equal to the logarithm of the scale lies inside it and has invertible derivative as a map between seven-dimensional manifolds. Thus it exhausts all solutions in a neighbourhood. Adding the remaining diagonals preserves these conclusions. Nonzero triple areas prevent changes to the set of admissible diagonals in a sufficiently small neighbourhood.

### 4. Generic realizations of gluing A

We can test more triangulations than the reference model requires. On faces 1,2,3 consider all 14³=2744 formal triples of triangulations, including some currently extending outside the nonconvex faces. We only test rational distance matrices here, without asserting geometric admissibility.

In every case the nine additional rows restricted to the kernel of the 21 original rows have rank at least 7. After clearing denominators, flow.py computes an exact integer basis over Q, chooses seven vectors and checks rank 7 of the 9×7 matrix modulo the prime 65537 in every case. All denominators are invertible. A nonzero reduced minor proves a nonzero minor over Q. The seven similarity directions bound the combined rank by 28. Thus every formal choice has rank exactly 28 at the reference model.

The coefficients are rational functions of the plane parameters. For each of the finitely many triples some minor is nonzero at the reference model. The product of their numerators is a nonzero polynomial. Outside its zero set, vanishing normalization factors and degenerate plane triples, local conformal rigidity persists for any valid triangulation of this labelled gluing. This generic result leaves exceptional realizations unclassified.

### 5. Scope and reproduction

We fixed gluing A realized by seven planes. The intrinsic triangulation retains the original edges. Flows with extra vertices, retriangulations removing original edges or alternative length rules require separate analysis. The obstruction allows minimization of ΣK² by plane motions, since that search leaves length derivatives free. It settles neither convergence nor divergence of descent trajectories and does not rule out Ricci flows in general.

The main certificate uses Python 3.12 without additional packages. From flow run python flow.py and python flow.py --matrix. They print certificate.json and matrix.csv respectively. Keep assertions enabled. For an independent check against the original coordinates run `python experiments/energy7/flow/independent.py` from the repository root with SymPy 1.14.0. An optional argument specifies szilassi.json. The second check uses 42 vertex velocity components and 21 coplanarity conditions from determinant derivatives. Adding lengths, u′ variables and diagonals gives ranks 36, 42, 49. Subtracting 21 yields 15, 21, 28. It checks exact minors and the annihilator. A 70-digit arccos calculation cross-checks angles. The main script contains the rigorous interval proof.

## How projection affects energy

At the a=2 Szilassi model both natural projections onto plane motions increase energy ℰ=ΣK². Meanwhile the original intrinsic metric gives a negative initial derivative for all 224 admissible triangulations by straight diagonals without new vertices.

Fix ℓᵢⱼ(u)=ℓᵢⱼ(0) exp((uᵢ+uⱼ)/2), u′=−K at u=0. Defects are in radians. The original 21 edges require Rᵢⱼ=−(Kᵢ+Kⱼ)/2. Project by choosing motions of the seven planes minimizing the error between R and actual log length derivatives on these 21 edges. All edges have equal weight. Only the intrinsic metrics use diagonals.

**Certified intervals for dℰ/dt at t=0**

> Orthogonal projection in ℓ₂
>
> [31.676822934537723327965732, 31.676822934537723327965733]

> Any minimizer in ℓ∞
>
> [2.302271068310942179006848, 2.302271068310942179006849]

> Intrinsic step, minimum over triangulations
>
> [−2511.481642715047656108180211, −2511.481642715047656108180210]

> Intrinsic step, maximum over triangulations
>
> [−2318.569054359539604792569112, −2318.569054359539604792569111]

These values depend on the time parametrization. Replacing the exponent by uᵢ+uⱼ while keeping u′ doubles them and preserves the sign at the reference model. The velocities have different norms, so derivative ratios do not compare algorithm speeds.

### 1. Extrinsic projections

Use A,B,J above and matrix.csv. The full 21×21 matrix A maps plane parameter velocities to log length rates, with rank 15. Set A₀=A[:,J] for J=(0,…,11,13,14,16). Curvature is unchanged under the six infinitesimal rigid motions, which exhaust ker A. Thus choosing a representative with zero parameters outside J preserves the energy derivative for given rates on the 21 edges.

In ℓ₂ use the exact formula

> p₂ = −(A₀ᵀ A₀)⁻¹ A₀ᵀ B K.

All coefficients of K are rational. The expression A₀ᵀ(R−A₀p₂) vanishes exactly as a linear function of K. The realizable rate vector is unique. The error norm is about 6.47212 for ‖R‖₂≈10.05727, or about 64.35%.

In ℓ∞ the optimality proof and the chosen representative p∞ appear above. The maximum error is about 2.00802, or 46.82% of ‖R‖∞. This projection is nonunique. All minimizers give the same energy derivative.

Indeed equality in the dual bound with w requires, for each of the 15 nonzero-weight rows,

> (R−A₀p)ᵢ=sign(wᵢ) δ.

Let A₁ be the submatrix of these rows. Its rank is 14. In the chosen 15 coordinates the difference between two minimizers is a multiple of the generator z of the one-dimensional kernel of A₁. For p∞ the other six edge errors are strictly below δ, so small changes along z are feasible.

The half-turn (x,y,z)↦(−x,−y,z) with face permutation (14)(25)(36) preserves the reference model. Let Π permute the 21 edges accordingly. Exact computation gives Π A₀z=−A₀z. The energy differential is a linear function of the realizable edge rates since it vanishes on ker A. This function is invariant under Π and hence vanishes on A₀z. Thus sign and magnitude of the derivative agree for all ℓ∞ minimizers.

### 2. Energy derivative

At vertex v of a face with consistently oriented normal n let a,b point to the previous and next vertices. Orient n according to the sum of cross products of consecutive position vectors on the contour. Obtain a′ and b′ from vertex motions given by three planes. The contribution to K′ᵥ is the derivative of the oriented turn from −a to b, namely

> n·( b×b′/‖b‖² − a×a′/‖a‖² ) / ‖n‖.

The common rotation of the local basis cancels for the two directions. The sign persists at reflex angles. Differentiating the cosine of the interior angle instead gives

> −‖n‖ [a′·b+a·b′−(a·b)(a·a′/‖a‖²+b·b′/‖b‖²)] / ((a×b)·n).

After multiplication by ‖n‖ these formulas agree over the rationals for each corner and all 15 basis velocities.

Now dℰ/dt=2Σ Kᵥ K′ᵥ. Substituting p₂ or p∞ gives quadratic functions of K with rational coefficients divided by the original normal lengths. The script uses rational outer intervals for defects from flow.py and integer bounds for roots. The interval for ΣK′ᵥ contains zero.

### 3. Intrinsic step as a control

In each triangle ijk with angles αᵢ,αⱼ,αₖ differentiating the cosine law under the same scaling gives

> α′ᵢ = (cot αₖ (u′ⱼ−u′ᵢ) + cot αⱼ (u′ₖ−u′ᵢ))/2.

Summing over triangles gives

$$
\frac{d\mathcal E}{dt}=-\sum_{\triangle ijk}\sum_{\mathrm{cyc}(i,j,k)}\cot\alpha_i\,(K_j-K_k)^2.
$$

Before negation the sum on each triangle is nonnegative even with one negative cotangent. It equals twice the triangle area times the squared gradient norm of the affine function with values K at the vertices. On a connected surface the derivative is negative for nonconstant K. The numerical intervals enumerate all 14×2×1×2×2×1×2=224 choices. Each cotangent is the dot product of two sides divided by the norm of their cross product with rational rounding control.

### 4. Verification and scope

Run python projected.py from flow for the main calculation. It needs the adjacent flow.py and the standard Python 3.12 library. Output is in projected.json, with the same parameter order as matrix.csv. For a cross-check run `node experiments/energy7/flow/review_projection.cjs` from the repository root. It supplies perturbed planes to cmd/szilassi/lab.js and recomputes all log lengths, defects and energy independently. With steps of 10⁻⁶ and 10⁻⁷ in both directions, differences from the reference derivatives of log ℓ and K are below 8.1·10⁻⁹. For intrinsic metrics direct evaluation using the cosine law on 224 triangulations with step 10⁻⁷ gives a range from approximately −2511.481642 to −2318.569054. These finite differences serve as cross-checks. The intervals above prove the signs.

The result concerns one point a=2 and unweighted projections of log rates on the original edges. A projection using every triangulation edge, absolute length rates, another metric or another initial shape requires a fresh sign check. The obstruction does not automatically apply to other discrete flows or describe long-term descent behaviour.
