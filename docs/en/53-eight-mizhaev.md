# 53. A half-turn family for Mizhaev V2

**English** · [Русский](../53-eight-mizhaev.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.6](../research-map.html#9.6) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

We construct a sequence in the Mizhaev V2 class of [Note 48](48-eight-hull.md) with $E/(4\pi^2)\to61/11$, where $E=\sum_v K_v^2$. No metric floors are imposed. This gives an upper bound on the infimum. [Note 54](54-eight-gap.md) supplies a separate strict lower bound.

## Planes and symmetry

Set

$$
\alpha=\frac{15\pi}{44},\qquad \beta=\frac{16\pi}{44},\qquad \eta=\frac{23\pi}{44},\qquad
z=\tan\beta,\qquad p=\frac34,\qquad q=\frac{(1-p)\tan\alpha}{z},\qquad
\kappa=\frac{1}{1-z\cot\eta}\in(0,1).
$$

For $0<\varepsilon\le1/1000$ put $s=1-\varepsilon$, $r=\kappa\varepsilon^2$, $h_0=1-9q/4$ and $h_6=-1+7\varepsilon/5$. In Euclidean coordinates $(x,y,w)$ define $P=x/\varepsilon^2$, $Q=x/\varepsilon+zy$, $Z=w$. This change is invertible. Use the following plane equations in pairs, with the smaller index on the left.

$$
\begin{array}{rll}
0,1 & -pP+qQ+Z=h_0 & pP-qQ+Z=h_0\\
2,3 & P+Z=1 & -P+Z=1\\
4,5 & Q+Z=-1 & -Q+Z=-1\\
6,7 & rP+sQ+Z=h_6 & -rP-sQ+Z=h_6 .
\end{array}
$$

Use the incident triples and face cycles of the [reference](../../experiments/surfaces/models/mizhaev.json). The half-turn $(x,y,w)\mapsto(-x,-y,w)$ exchanges the planes of each pair. The reference itself has the same equations with $p=s=7/10$, $q=r=1/10$, $h_0=8/13$, $h_6=-8/13$ when its coordinates $(X,Y,W)$ are transformed by $P=3X/234$, $Q=-3Y/234$, $Z=W/234$.

## Uniform validity

The [polynomial check](../../experiments/curvature9/energy/mizhaev_upper.py) multiplies each triple and quadruple determinant by its reference sign. Using the right-hand side as the last column flips all 70 quadruple signs in both systems compared with [Note 49](49-eight-signs.md). The lowest power of $\varepsilon$ is 0, 1, 2 or 3 in respectively 85, 36, 4 and 1 determinants. Divide it out. To bound the remaining polynomial below, evaluate positive monomials at the lower endpoints for $q,\kappa$ and at $\varepsilon=0$, negative monomials at the upper endpoints and at $\varepsilon=1/1000$. All 126 bounds are positive. The trigonometric enclosures use 44 bisections of $[0,4]$ with rational arctangent bounds and $\cot\eta=-\tan(\pi/44)$.

By Note 49 this proves embeddedness throughout. An [independent check](../../experiments/curvature9/stretch/audit_mizhaev.py) uses tensor Bernstein coefficients of degrees $(3,2,1)$ on a parameter box. All are nonnegative and those on the upper $\varepsilon$ face are positive, which suffices for $\varepsilon>0$. Three rational controls at $\varepsilon=10^{-3},10^{-5},10^{-7}$ use interval midpoints for $z,q,\kappa$. Their intersections, genus and energies are also checked directly.

## Limit of the spherical areas

Coherently traversing the reference faces gives equation signs $(+,+,-,-,+,+,-,-)$ up to simultaneous reversal. After positive rescaling, the Euclidean normals have the form $\sigma_i(1,H_i)$ with $\sigma=(-,+,-,+,+,-,-,+)$. In the $(y,w)$ plane this gives

$$
\begin{array}{ll}
H_0=\varepsilon^2(-qz,-1)/(p-q\varepsilon), & H_1=\varepsilon^2(-qz,1)/(p-q\varepsilon),\\
H_2=\varepsilon^2(0,1), & H_3=\varepsilon^2(0,-1),\\
H_4=\varepsilon(z,1), & H_5=\varepsilon(z,-1),\\
H_6=\varepsilon(sz,1)/(s+\kappa\varepsilon), & H_7=\varepsilon(sz,-1)/(s+\kappa\varepsilon).
\end{array}
$$

By [Note 51](51-eight-identity.md), $|K|$ is the spherical area. If all three signs agree it tends to zero. Otherwise let $i$ be the lone sign and $j,l$ the others. First move all three points near the same pole. The derivative of $H\mapsto(1,H)/\|(1,H)\|$ at zero is isometric. Integrating the derivative along each segment and projecting onto the tangent plane at the first endpoint gives an error $o(\|\Delta H\|)$ for each ray. Thus the angle at $i$ differs by $o(1)$ from the smaller angle between $H_j-H_i$ and $H_l-H_i$, even for different rates of collapse. Replacing $i$ by its antipode preserves this angle and replaces each of the other two by its supplement to $\pi$. The new excess equals twice the angle at $i$ minus the old excess, which tends to zero.

Measure directions from positive $w$ toward positive $y$. The directions of $H_3-H_0$, $H_4,H_6$ and $H_5,H_7$ tend respectively to $\alpha$, $\beta$ and $\pi-\beta$. The leading vectors of $H_6-H_4$ and $H_7-H_5$ are proportional to $(-\kappa z,\pm(1-\kappa))$, at angles $\eta-\pi$ and $-\eta$. Each pair of triples below is related by the half-turn.

| Triples | Limit of $\lvert K\rvert/2$ | Units of $\pi/44$ |
|---|---|---:|
| 034, 125 | $\beta-\alpha$ | 1 |
| 046, 157 | $\eta-\beta$ | 7 |
| 023, 123 | $\pi-\alpha$ | 29 |
| 036, 127 | $\pi-\beta+\alpha$ | 43 |
| 024, 135 | $0$ | 0 |
| 037, 126 | $\pi-\alpha-\beta$ | 13 |
| 146, 057 | $\pi-\eta+\beta$ | 37 |
| 347, 256 | $0$ | 0 |
| 246, 357 | $\eta-\beta$ | 7 |
| 014, 015 | $\beta$ | 16 |
| 367, 267 | $\beta$ | 16 |
| 457, 456 | $\eta$ | 23 |

For instance, in 036 the lone sign is at 3. The directions are $\pi+\alpha$ and $\beta$. In 347 all signs agree. In reference vertex order the result is

$$
k\longrightarrow\frac1{44}(1,7,1,7,29,43,0,29,43,13,37,0,0,7,13,37,0,16,16,23,7,16,16,23).
$$

The squared norm is $61/11$. The angles minimize the sum of squares **in this table**. Indeed it is a strictly convex quadratic in $(\alpha,\beta,\eta)$, since the linear parts span three dimensions, and substitution makes all three derivatives vanish. Global optimality remains open.
