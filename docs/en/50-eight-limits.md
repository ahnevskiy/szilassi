# 50. Full concentration and many distinct maximizing shapes

**English** · [Русский](../50-eight-limits.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.3](../research-map.html#9.3) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

Use the embedded realizations of [Note 48](48-eight-hull.md). Let $P$ be the sum of positive angular defects, $C_4$ the share in the four largest positive contributions, and $C_H$ the share at extreme vertices. The classification gives

$$
P>0,\qquad C_4=C_H=1
$$

for every realization of either gluing. Attainment alone also follows directly from the [two exact controls](../../experiments/curvature9/stretch/stretch.py). Their four positive vertices span tetrahedra. Among the 80 barycentric coordinates of the other points the minima are $9/650$ and $6241/86640$, respectively. Each inner vertex has one reflex corner, while the extreme ones have none. Invertible affine maps preserve these properties.

## Size constraints

Let $D,\ell,A,V$ be the diameter, shortest edge, least face area and enclosed volume. Start from the Mizhaev control unchanged. For Röst–Vígh first apply $\operatorname{diag}(7/38,14/57,2/5)$, giving a regular tetrahedral hull. Call the resulting point sets $Q$. The squares of the normalized ratios are

| | $(\ell/D)^2$ | $(A/D^2)^2$ | $(V/D^3)^2$ |
|---|---:|---:|---:|
| M | 571/44336 | 1161875/61427528 | 207025/662604291 |
| R | 487472041/1039826205000 | 1389148423388868517/312217783745598720000 | 6040465906528436761/25289640483393496320000 |

Apply $\operatorname{diag}(s,1,1)$ for $1\le s\le S=101/100$ and rescale to diameter one. Edge lengths, areas and volume do not decrease before rescaling. Indeed, the oriented double-area vector $\sum p_i\times p_{i+1}$ transforms by $\operatorname{diag}(1,s,s)$, also for concave faces. The diameter grows by at most $S$. Dividing the three entries by $S^2,S^4,S^6$ respectively and comparing rational squares proves

$$
\ell/D>0.021,\qquad A/D^2>0.065,\qquad V/D^3>0.015 .
$$

For Mizhaev the six squared hull lengths before rescaling are $600^2,600^2s^2$ and four copies of $300^2(1+s^2)+468^2$. The second is smaller than the third throughout. The ratio of the two shortest lengths recovers $s$. For Röst–Vígh the squared lengths are 8 twice and $4(1+s^2)$ four times, so the longest-to-shortest ratio is $\sqrt{(1+s^2)/2}$. These strictly increasing invariants distinguish a continuum of diameter-one maximizing shapes under any relabelling. Every such shape is a limit of distinct maximizers.

## Even up to projective equivalence

In each original model translate only the eighth plane by replacing its right-hand side by $d+\delta$. Recompute all vertices from their triples, then apply the same fixed preprocessing as above. The 126 signs persist near zero by continuity and [Note 49](49-eight-signs.md) preserves embeddedness. The strict size margins persist too. The first five planes form a projective frame in the dual space. Using [the verifier's normalization](../../experiments/curvature9/stretch/frame.py), their ordered four-row minors in lexicographic order are

$$
M:\ (32400,181440,45360,-7776,-24624),\qquad
R:\ (-1920,-1192,632,2408,-568).
$$

Undo the final linear transformations and rescaling. A label-preserving projectivity must fix these five dual points individually. In the first four covectors as a basis its matrix is diagonal. As every coordinate of the fifth is nonzero, the matrix is scalar. Thus it fixes the eighth plane too, forcing equal parameters. Finitely many relabellings still leave a continuum of inequivalent classes.

## Degenerate limits without size constraints

Choose a direction $d$ with distinct heights $h_i=d\cdot Q_i$. Stretch by $I+(t-1)P_d$ where $P_d$ is orthogonal projection onto its line and $t\ge1$. Every finite stretch is invertible. After normalizing the diameter the limit consists of points at $(h_i-\min h)/(\max h-\min h)$ on the unit segment. The directions $(1,3,7)$ and $(1,5,13)$ give minimum separations $3/1492$ and $1/219$ for Mizhaev, $79/144400$ and $1073/779760$ for Röst–Vígh.

Equal labelled limiting distances imply $h'_i=a h_i+b$ with $a\ne0$. Taking differences and using the full affine span of $Q$ forces $d'=a d$. The allowed directions avoid only finitely many great circles. Hence even modulo relabelling there is a continuum of limits. Here $V/D^3\to0$. These conclusions concern concentration. Minimization of squared defects is a separate question in [Note 51](51-eight-identity.md).
