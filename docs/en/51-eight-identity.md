# 51. A spherical area identity for the curvature energy

**English** · [Русский](../51-eight-identity.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.6](../research-map.html#9.6) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

## Conventions and scope

Use the two classes of [Note 48](48-eight-hull.md) without metric floors. The face indices run from 0 to 7, the vertex labels from 1 to 24. Choose a labelling, reflection and coherent orientation as in [Note 49](49-eight-signs.md). For each ordered triple of unit face normals write $C_{ijk}=\operatorname{sign}\det(n_i,n_j,n_k)$. These signs match the corresponding reference. Denote by $a_{ijk}$ the area of their positive cone on the unit sphere divided by $2\pi$. The three normals are independent, so each triangle lies in an open hemisphere, uses the shorter arcs and has $0<a_{ijk}<1$. Set

$$
K_v=2\pi-\sum_{f\ni v}\alpha_{fv},\qquad k_v=\frac{|K_v|}{2\pi},\qquad
E=\sum_v K_v^2=4\pi^2\|k\|^2 .
$$

At every vertex $k_v=a_{t(v)}$ for the triple of incident faces $t(v)$. To see this, order its outgoing rays cyclically as $r_1,r_2,r_3$. The normal opposite ray $r_i$ is parallel to $r_j\times r_l$ in cyclic order. Coherent face cycles run in opposite directions along shared edges, giving a common sign for ordinary corners and the opposite sign for a reflex one. If the corner opposite $r_i$ is reflex, reverse that ray. This reverses just the other two cross products and makes all three signs agree.

For the corrected rays let $\theta_i$ be the angle between the other two. The spherical triangle angle at $n_i$ is $\pi-\theta_i$. The two projected tangent directions in its tangent plane are quarter turns of the respective rays in opposite senses. Spherical excess therefore gives area $2\pi-\sum\theta_i$. For ordinary corners this equals the defect. For a reflex sector $2\pi-\gamma$ and ordinary sectors $\alpha,\beta$, the three corrected angles are $\gamma,\pi-\alpha,\pi-\beta$, giving area $\alpha+\beta-\gamma=-K_v$.

## Exact decomposition

For Mizhaev V2 take

$$
d=24,\quad w=15,\quad L=65/12,\quad A=\{027,056,136,147\},
$$
$$
g=(1,7,1,7,14,22,1,14,22,7,22,1,1,1,7,22,1,7,7,14,1,7,7,14).
$$

For Röst–Vígh take

$$
d=14,\quad w=8,\quad L=38/7,\quad A=\{034,037,156,256\},
$$
$$
g=(8,8,8,8,1,1,1,1,0,0,0,0,4,4,4,4,13,13,13,13,4,4,4,4).
$$

In both cases we have the identity

$$
\boxed{\quad\frac{E}{4\pi^2}
=L+\|k-g/d\|^2+\frac{2w}{d}\sum_{t\in A}a_t .\quad}
$$

Every admissible model has normalized energy strictly above $L$. A sequence approaching $L$ must satisfy $k\to g/d$ and all four auxiliary areas must tend to zero. The [Röst–Vígh construction](52-eight-rv.md) does approach it. For Mizhaev [Note 54](54-eight-gap.md) excludes even a neighbourhood of this profile.

## Proof by a spherical chain

For increasing triples put

$$
c_t=\sum_{v:\,t(v)=t}g_v-w\,{\bf1}_{t\in A},\qquad Z=\sum_{i<j<l}c_{ijl} C_{ijl}[ijl].
$$

[Integer verification](../../experiments/curvature9/energy/lower.py) adds the 28 boundary coefficients using $\partial[ijl]=[jl]-[il]+[ij]$. All vanish. Thus $Z$ is the boundary of its cone from index 0. For every triangle missing index 0 take the simplex $[0ijl]$ with the corresponding coefficient.

For any increasing quadruple $q$, let $t_j$ omit its position $j$ starting at zero. Put $\sigma_j=(-1)^j C_{t_j}$. Radial projection of the boundary of the tetrahedron of four normals covers the sphere with oriented multiplicity one up to sign when it contains the origin in its interior, and zero otherwise. The unique linear dependence has coefficients given by the alternating minors, so the interior case is exactly agreement of the four signs. Its orientation is given by the opposite face to the first vertex. An affinely flat tetrahedron with independent triples misses the origin and is covered by continuity. In units of $2\pi$ this gives

$$
\sum_{j=0}^3\sigma_j a_{t_j}
=2\sigma_0\,{\bf1}_{\sigma_0=\sigma_1=\sigma_2=\sigma_3}.
$$

With apex 0 the nonzero contributions before doubling are

* M — $157\mapsto7,\ 123\mapsto14,\ 146\mapsto22,\ 367\mapsto7,\ 457\mapsto14,\ 357\mapsto1$.
* R — $236\mapsto8,\ 356\mapsto4,\ 146\mapsto13,\ 257\mapsto13$.

Consequently $g\cdot k-w\sum_{t\in A}a_t=\sum_t c_t a_t=\|g\|^2/d$, equal to 130 or 76. Expanding the square and using $L=\|g\|^2/d^2$ proves the formula. The checker repeats the computation at each apex.

An [independent verification](../../experiments/curvature9/combinatorics/audit_lower.py) sums the weighted triangle indicators. Their jumps across all 28 arcs vanish by the same edge coefficients. Away from the arcs the weighted multiplicity is constant. Testing directions in the cells using ordered infinitesimal perturbations of normals gives 65 and 38. Integration over the sphere yields the same totals.
