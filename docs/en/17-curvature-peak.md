# 17. A local maximum on the boundary of the space of labelled models

**English** · [Русский](../17-curvature-peak.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Domain of realizations](15-curvature-domain.md) · [Upper bound](16-curvature-cones.md) · [Verification](../../experiments/evolution/local_peak.py)

A working record of the computational verification. We use the result of note 05 on the four extreme vertices of a strict Szilassi polyhedron. The verification is local. [Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment.

We normalize the diameter to one and impose thresholds of 1/50 for edge lengths and 1/100 for areas and volume. For scheme A we find a boundary configuration of 14 points at which the continuous extension has value

$$
0.99795416695418331804972925 < C_* < 0.99795416695418331804972926 .
$$

In some neighborhood of this configuration every feasible strict realization satisfies $C<C_*$. There are sequences of feasible strict realizations with values tending to $C_*$. Consequently, $\sup C\ge C_*$. The local statement concerns labelled vertices up to Euclidean isometries and normalization of scale. In the boundary configuration itself, four planes coincide and two nonadjacent vertices coincide. The quantity $C_*$ is a limit along strict models.

For comparison, a [strict rational example](../../experiments/evolution/projective.py) gives a fraction in the interval $(0{,}99795416695418234,\,0{,}99795416695418237)$. All pairwise intersections, vertex positions, positive angular defects and thresholds have been verified for this example. At $t=2\cdot10^{-20}$ in the notation below, its normalized measurements are approximately $0{,}020000000000003$, $0{,}05455839656$ and $0{,}010000000000003$. Standard-precision binary arithmetic can lose signs here, so we use rational numbers and intervals. The example and the boundary point of the optimization problem are distinct.

### How we searched

We used local SLSQP optimization in separate numerical experiments. We first took 160 starts with seed 2026122801. Then we examined nearly coincident planes at 260 starts with seed 2026122802 and $\log(1/t)=30$. Start number 63 led to the active constraints below. We also examined 600 starts with seed 2026122803. These experiments helped us select the point and the equations to check. The proof of local optimality is independent of them. The code includes all inputs needed to repeat the verification. The optimizer logs remain in the local notebook.

## 1. Parameters

Set $A=124$, $B=145$, $C=235$ and $D=256$. In the angle formulas the letter $C$ denotes a vertex, and in the optimization formula we denote the fraction by $\mathcal C$. Write $P=012$, $R=023$, $U=034$, $Q=045$, $S=056$, $T=016$, $F=135$, $M=136$, $E=246$ and $L=346$.

Up to a Euclidean motion, six parameters describe the coordinates of the tetrahedron

$$
A=(0,0,0),\quad B=(x,0,0),\quad C=(y,z_0,0),\quad D=(u,v,h_0),\qquad x,z_0,h_0>0 .
$$

In homogeneous coordinates $[a:b:c:w]$, take the physical barycentric coordinates proportional to $(a,b,c,tw)$ for $t>0$. The planes are given by

$$
w=a+kb-Gc,\quad w=\alpha c,\quad b=0,\quad
w=pa+nb,\quad w=\beta c,\quad a=0,\quad c=ia+jb .
$$

Write $n=\beta j(1+\eta)$. The full set consists of 15 variables $k,G,\alpha,\beta,p,\eta,i,j,x,y,z_0,u,v,h_0,t$. For every $t>0$ the transformation on the tetrahedron maps each segment to the segment joining the images of its endpoints and preserves incidence. At $t=0$ we extend the formulas for each vertex by taking limits, in particular leaving $D$ in place. The other 13 points lie in $ABC$.

## 2. Active conditions

Define 14 slack functions $g_r$. In the local problem these must be nonnegative.

* For the pairs $AC,AD,BC,BD,CD$ take one minus the distance.
* For the edges $PR,RU,QS,QB,TM,FC$ take the length minus $e=1/50$.
* For volume take $V-1/100$.
* The two remaining slacks are $\eta$ and $t$.

Set all 14 slacks to zero simultaneously. From the five unit distances we obtain

$$
y=u=x/2,\qquad z_0=\sqrt{1-x^2/4},\qquad
v=(1/2-x^2/4)/z_0,\qquad h_0=\sqrt{z_0^2-v^2}.
$$

In the limit $P,R,E$ lie on $AC$ and $Q,S,F$ lie on $BC$. Here $BQ=e$, $BS=2e$, $BF=1-e$ and $L=S$. From $S,F$ and $n=\beta j$ we obtain

$$
j=1/24,\qquad n=49\alpha,\qquad \beta=1176\alpha .
$$

The limiting volume formula follows from an oriented decomposition of the surface. All terms missing $D$ vanish when we take the origin at $A$. The contributions of the three remaining faces reduce to the oriented triangles $ECD$, $SCD$ and $ESD$. Thus the absolute value is the volume of the tetrahedron $C,D,E,S$,

$$
V=\frac{x\sqrt{3-x^2}}{12(1+i)(1+j)},\qquad i=8x\sqrt{3-x^2}-1 .
$$

Set $z=AP$ and $f=1/z-1$. From $P,Q,R$ we obtain $f=G+\alpha$, $G+\beta=49k$ and $AR=z-e$. Hence

$$
\alpha=(49k-f)/1175,\qquad G=f-\alpha,\qquad p=1-G(z-e)/(1-z+e).
$$

These identities make twelve slacks vanish identically in an open neighborhood in the variables $(x,z,k)$. The remaining two equations are $f_1=|R-U|^2-e^2=0$ and $f_2=|T-M|^2-e^2=0$. Direct substitution into the corresponding triples of planes gives the coordinates of $U,T,M$. In the basis $(B-A,C-A)$ a point with unnormalized coordinates $(1,b,c)$ has the pair $(b,c)/(1+b+c)$, and the squared norm of a pair $(s,r)$ is $x^2 s(s+r)+r^2$. The function reduced implements this calculation.

## 3. Elementary formula

Write $\theta=\angle BAC=\arctan(2z_0/x)$. At $A$ two rays point toward $C$, and the same holds at $B$. At $C$ we have directions toward $A,B,D$. Thus

$$
K_A=K_B=2\pi-2\theta,\qquad K_C=\pi/3+2\theta.
$$

The angular defect $K_D$ equals $2\pi-\angle CDE-\angle CDS-\angle EDS$. The code computes the angles using dot products with $CE=1/(1+i)$ and $CS=1/(1+j)$. At $Q$ two rays are opposite, so $K_Q=0$. At $P$ the rays to $A,R$ have the same direction. The ray $PT$ is a positive multiple of $B-A+(k-1)z(C-A)$. Consequently,

$$
K_P=2\arctan\frac{xz_0}{(k-1)z+x^2/2},
\qquad
\mathcal C=\frac{H}{H+K_P},\qquad H=2K_A+K_C+K_D.
$$

This expression is smooth in $(x,z,k)$ in the neighborhood under consideration.

## 4. A stationary point on the curve

With the variables ordered as $(x,z,k)$, set $W=\nabla f_1\times\nabla f_2$ and $f_3=\nabla\mathcal C\cdot W$. Solve $f_1=f_2=f_3=0$. In local_peak.py the function root defines a decimal center $c_0$ and a closed box $B_0$ with half-widths $10^{-27},10^{-27},10^{-23}$. The interval matrix $J$ contains all values of the derivative of $F=(f_1,f_2,f_3)$ on $B_0$. Computation with outward rounding verifies invertibility of every matrix in $J$ and the inclusion

$$
c_0-J^{-1} F(c_0)\subset\operatorname{int} B_0 .
$$

Here inversion means solving an interval system by Gaussian elimination with pivots whose intervals exclude zero. To justify the procedure, put $A(q)=\int_0^1 F'(c_0+s(q-c_0))\,ds$. Then $A(q)\in J$. The continuous map $c_0-A(q)^{-1}F(c_0)$ takes $B_0$ into itself, so it has a fixed point by Brouwer's theorem. This is a root. If there were two roots, averaging the Jacobian on the segment between them would give a singular matrix in $J$.

The interval for the first component of $W$ excludes zero. On the curve $f_1=f_2=0$ a local coordinate is $x$. Then $\mathcal C'=f_3/W_x$, and at the stationary point

$$
\mathcal C''=\frac{\nabla f_3\cdot W}{W_x^2}\in(-0.111368,-0.111367).
$$

Approximately, $x=0.187887725134$, $z=0.040093570417$ and $k=305.882100288$. We computed the interval for $\mathcal C$ at the start of this note on a certified enclosure of the root.

## 5. All parameters and local maximality

To check the full space, return to the 15 variables of section 1. The function full reconstructs the 14 points and independently computes six angular defects from the three angles between edges at each vertex. Boundary orientations are consistent. The volume is the sum of determinants for the triangles of the fan triangulations divided by six, with a single overall sign. The volume is nonzero, so the sign stays constant in a neighborhood. We check that lengths are nonzero and that all inactive edge constraints, all area constraints and the constraint on distance $AB$ have strictly positive slack.

Four collinear pairs at $t=0$ require special care. They are $AP,AE$ at $A$, $BQ,BF$ at $B$, $PA,PR$ at $P$ and $QB,QS$ at $Q$. For each pair the cross product $Y$ vanishes identically on $t=0$ even as the other parameters vary. The rational vertex formulas give $Y=tY_1$, where $Y_1$ is smooth and $\|Y_1(0)\|=\|\partial_t Y(0)\|$ is strictly positive by the check. For a smooth extension of the angle from $t\ge0$, replace $\|Y\|$ by $t\|Y_1\|$. If $X$ is the dot product of the directions, the derivative of the angle with respect to $t$ at zero is $\|\partial_tY(0)\|/X(0)$. All other partial derivatives of this angle vanish. We check the signs of $X$ and the nonvanishing cross products of the remaining pairs using intervals.

The function kkt removes the column for $x$ from the Jacobian of the 14 slacks. Gaussian elimination verifies that the resulting square submatrix is invertible. Hence in a full neighborhood we can use $(x,g_1,\ldots,g_{14})$ as coordinates. When all slacks vanish, this is precisely the curve of section 4 by uniqueness in the inverse function theorem. At the point in question we have $\mathcal C'_x=0$ on the curve. We compute the coefficients of the expansion

$$
d\mathcal C=-\sum_{r=1}^{14}\lambda_r\,dg_r.
$$

It suffices to solve the 14 equations omitting the column for $x$. The remaining equation follows from stationarity on the curve along which $x$ varies. Checking that the residual interval contains zero provides an additional control. All $\lambda_r$ are strictly positive. In particular, the coefficient of $\eta$ lies between $1.4345\cdot10^{-5}$ and $1.4346\cdot10^{-5}$, and the coefficient of $t$ lies between 808 and 809.

By continuity each partial derivative $\partial\mathcal C/\partial g_r$ stays strictly negative in a sufficiently small rectangular neighborhood in these coordinates. Thus for fixed $x$ and $g_r\ge0$, the maximum occurs only when all slacks vanish. Section 4 established a strict local maximum on this curve. This gives a strict local maximum in the full sector of feasible parameters including the boundary.

## 6. Approximation by strict realizations

We must still show that the verified sector contains strict realizations approaching the boundary point. To this end the function chamber considers a box with a margin of $10^{-7}$ around the first eight parameters. For $\eta$ it takes $[0,10^{-7}]$. The box contains the exact reference example from projective.py, verified for all contacts. For $t>0$ and any nondegenerate tetrahedron, changing $t$ or the tetrahedron preserves the intersection geometry because the transformation is projective inside the hull.

For 34 of the 35 determinants of four rows from section 1, the interval excludes zero. The remaining determinant in the order 3456 equals $n-\beta j=\beta j\eta$, so it is nonzero for $\eta>0$. The cofactors of each of the 14 triples give continuous homogeneous coordinates, verified to be nonnegative after division by their sum. For the first coordinate of $L$ we use the identity $a_L/b_L=\beta j\eta/(\beta i-p)$ with strictly positive denominator. Thus the points remain finite and within the hull, and no vertex can lie on a fourth plane.

We explain why this suffices to extend the strict verification. Each side of face $i$ lies on the line of intersection with another face $j$. No two such lines in the plane of $i$ coincide, since otherwise the corresponding triple of rows would have rank less than three. Nonadjacent sides of a simple boundary cycle can start intersecting only when an endpoint touches the supporting line of the other side or when the lines coincide. The former would require a vertex on a fourth plane. Adjacent sides remain noncollinear.

For two faces, consider their common line. Apart from the shared edge, intersections with the other sides are determined by the signs of the endpoints relative to the second plane. All intersections away from the endpoints of the shared edge are transverse. The list of such intersections is preserved. Their order along the line is also preserved because coincidence of two points with different third indices would make a determinant of four rows vanish. With equal third indices the points would coincide along the entire path, while the reference example has no extraneous contacts. Each listed point stays on a finite segment. We recover the intervals belonging to each polygon by following the intersections from infinity to each endpoint of the shared edge. Thus no extra contacts appear. The signs of the turns in the simple cycles and the vertex stars of positive curvature remain the same.

Now use the coordinates of section 5 and fix $x=x_*$ and all $g_r=\sigma>0$ for sufficiently small $\sigma$. The inverse function theorem gives the corresponding parameters. They lie in the verified region and satisfy $t,\eta>0$. The other constraints have strictly positive slack. The diameter is less than one, so normalizing by it preserves the thresholds for lengths, areas and volume. As $\sigma\downarrow0$ we obtain the required sequence.

## 7. Why proximity of the vertices themselves suffices

In the boundary configuration $A,B,C,D$ are extreme vertices separated from all other vertices by strict maxima of linear forms. This property persists for all sufficiently close labelled configurations. By the result of note 05 a strict Szilassi polyhedron has no other extreme vertices. Hence all barycentric coordinates are nonnegative. Below, $a_V,b_V,c_V,d_V$ denote the ordinary barycentric coordinates of point $V$ with respect to the current $A,B,C,D$.

The triples of extreme vertices force planes 2 and 5. Planes 1 and 4 contain $AB$, so their equations have the form $d=r c$ and $d=s c$ since $c_P,c_Q>0$. In plane 0 the coefficient of $a$ is nonzero. Otherwise substituting $P,T$ with $b_T\ne0$ would force coincidence with plane 1. Normalize this coefficient to one. Define

$$
f=a_P/c_P,\qquad k=(f c_T-a_T)/b_T,\qquad h=k b_Q/c_Q.
$$

In the limit $h\ne f$. Thus the coefficient of $d$ in plane 0 is also nonzero, since otherwise $h=f$. Write the equation $d/t=a+kb-Gc$ with $t\ne0$. For $\alpha=r/t$ and $\beta=s/t$ we have $G+\alpha=f$ and $G+\beta=h$.

Plane 3 contains $C$. The coefficient of $d$ is nonzero because otherwise substituting $R,F$ with $a_R,b_F>0$ would make all its coefficients zero. Likewise, using $E,S,D$, plane 6 has the form $c=ia+jb$. The quantities $i=c_E/a_E$ and $j=c_S/b_S$ depend continuously on the configuration. We can now write plane 3 as $d/t=pa+nb$.

To recover the missing ratios, first work without dividing by $\alpha$. From $F,M,L$ we obtain successively

$$
m=c_F/b_F,\qquad n=m\alpha,\qquad
u_1=(c_M-m b_M)/a_M,\qquad p=u_1\alpha,\qquad
r_1=(u_1a_L+m b_L)/c_L,\qquad\beta=r_1\alpha .
$$

In the limit $r_1=1176$. All denominators are bounded away from zero, including $a_M\approx0.3816$ and $c_L=0.04$. Hence

$$
\alpha=(h-f)/(r_1-1),\qquad G=f-\alpha,\qquad
t=d_P/(\alpha c_P),\qquad\eta=n/(\beta j)-1.
$$

We also have $\alpha>0$, which implies $t>0$ by the nonnegativity of $d_P$ and the established condition $t\ne0$. Since $\beta i-p>0$, the formula for $a_L/b_L$ gives $\eta\ge0$. If $\eta=0$, then $L$ and $S$ satisfy $a=0$ and $c/b=j$, but their values of $w/b$ are $\beta j$ and $k-Gj$, respectively, where $\beta j>k-Gj>0$. Then $L$ lies strictly inside segment $SD$, which is impossible for a strict surface.

We have thus recovered all parameters continuously up to the chosen boundary configuration. This rules out a different lift of nearby vertices to which the conclusion of the local computation would fail to apply.

## 8. Separate check of the strict example

The program [projective.py](../../experiments/evolution/projective.py) fixes 12 rational numbers and $T_0=2\cdot10^{-20}$. The strict model at $t=T_0$ determines an entire family. For every $0<t\le T_0$ this is a projective image inside the original tetrahedron with a nonzero scale factor on the fourth coordinate. All intersections are preserved. For vertices other than $D$ normalize $a+b+c=1$. Their positions have the form $(X_0+twD)/(1+tw)$. The relative displacement compared with $T_0$ is at most $\rho_0=\max T_0w/(1+T_0w)<1{,}84\cdot10^{-16}$. The four extreme vertices and the diameter remain fixed.

By the triangle inequality the change in normalized length is bounded by $2\rho_0$. The vector area formula has six terms with two arguments and a factor of $1/2$, giving $6\rho_0$. For volume, using four triangles in each of the seven faces, we obtain $28\cdot3\rho_0/6=14\rho_0$. In both cases we vary one argument of the determinant or cross product at a time and take the origin at $A$. The program checks with fractions that the actual slacks at $T_0$ exceed these three bounds. Thus the thresholds hold throughout the interval. This is a separate path to a nearby boundary configuration with fixed positive $\eta$. To reach exactly $\mathcal C_*$ in the limit, use the path of section 6.

## 9. Reproduction and limits of the verification

Run the following commands from the repository root with Python assertions enabled. The `-O` flag disables `assert` statements, and `peak_intervals.py` stops the verification in that mode.

~~~powershell
python -B -m experiments.evolution.projective
python -B -m experiments.evolution.local_peak
python -B -m unittest experiments.evolution.test_peak
~~~

The files peak_intervals.py, local_peak.py and projective.py use the standard library and verification modules from the original project. In peak_intervals.py, Decimal arithmetic uses 72 significant digits with outward expansion to adjacent representable numbers. Square roots are correctly rounded. Half-angle identities reduce the arctangent argument to the interval up to 1/10. We bound it using 38 terms of the alternating series with an allowance of $10^{-77}$ for the remainder. We compute $\pi$ by Machin's formula. Nested automatic differentiation of intervals gives derivatives through second order. The calculation uses no numerical differentiation. Neither the search programs nor the run logs are required for this verification.

This is an internal computer check that relies on the standard Python interpreter and its arithmetic. Independent review and verification with another implementation would be valuable. Better points may exist outside the verified neighborhood.

The same limit gives the maximum [for coincident planes](29-curvature-boundary.md). See also [the estimate for nearby sections](33-curvature-transfer.md).
