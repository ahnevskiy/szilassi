// The search has no catalogue of surfaces. A trial supplies only equations
// ax+by+cz=d. All predicates use integer arithmetic on homogeneous points.
package main

import "math/bits"

const maxF = 8
const maxV = 56 // C(8,3) possible intersections, not a required vertex count

type plane [4]int64
type point [4]int64

// A line has up to six points. Each choice is an even nonempty set
// of endpoints, named by the other planes in increasing label order.
type option struct {
	ends   uint64
	inside uint64 // points in relative interiors of the paired segments
}

type line struct {
	mask     uint64
	byLabel  [maxF - 2]uint8
	ordered  [maxF - 2]uint8
	position [maxV]uint8
	options  [1 << (maxF - 2)]option
}

type arrangement struct {
	n        int
	xyz      [maxV]point
	labels   [maxV]uint8      // bitset of the three incident planes
	positive [maxV]uint8      // planes whose linear form is strictly positive
	lines    [maxF][maxF]line // upper triangle
	through  [maxF][maxF]*line
}

func crossPoint(a, b, c plane) point {
	det := func(i, j, k int) int64 {
		return a[i]*(b[j]*c[k]-b[k]*c[j]) - a[j]*(b[i]*c[k]-b[k]*c[i]) + a[k]*(b[i]*c[j]-b[j]*c[i])
	}
	p := point{det(3, 1, 2), det(0, 3, 2), det(0, 1, 3), det(0, 1, 2)}
	if p[3] < 0 {
		for i := range p {
			p[i] = -p[i]
		}
	}
	return p
}

// The coordinate numerators and denominator are bounded by 6*128^3.
// Even a difference of two cross-products is < 2^49.
func (a *arrangement) prepare(planes []plane) bool {
	n := len(planes)
	a.n = n
	var next [maxF][maxF]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			l := &a.lines[i][j]
			l.mask = 0
			a.through[i][j], a.through[j][i] = l, l
		}
	}
	v := 0
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			for k := j + 1; k < n; k++ {
				p := crossPoint(planes[i], planes[j], planes[k])
				if p[3] == 0 {
					return false
				}
				labels := uint8(1<<i | 1<<j | 1<<k)
				var pos uint8
				for f, h := range planes {
					if labels&(1<<f) != 0 {
						continue
					}
					side := h[0]*p[0] + h[1]*p[1] + h[2]*p[2] - h[3]*p[3]
					if side == 0 {
						return false
					}
					if side > 0 {
						pos |= 1 << f
					}
				}
				a.xyz[v], a.labels[v], a.positive[v] = p, labels, pos
				// Lexicographic enumeration also orders the third labels
				// on a fixed pair, whether the third label is i, j or k.
				for _, pair := range [3][2]int{{i, j}, {i, k}, {j, k}} {
					x, y := pair[0], pair[1]
					l := a.through[x][y]
					l.byLabel[next[x][y]] = uint8(v)
					next[x][y]++
					l.mask |= 1 << v
				}
				v++
			}
		}
	}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			a.prepareLine(a.through[i][j])
		}
	}
	return true
}

func (a *arrangement) prepareLine(l *line) {
	m := a.n - 2
	p, q := a.xyz[l.byLabel[0]], a.xyz[l.byLabel[1]]
	axis := 0
	for p[axis]*q[3] == q[axis]*p[3] {
		axis++
	}
	for i, v := range l.byLabel[:m] {
		x := a.xyz[v]
		j := i
		for j > 0 {
			y := a.xyz[l.ordered[j-1]]
			if y[axis]*x[3] < x[axis]*y[3] {
				break
			}
			l.ordered[j] = l.ordered[j-1]
			j--
		}
		l.ordered[j] = v
	}
	// A selected point is an endpoint, anything strictly between an
	// opening and its closing endpoint lies on the interior of that edge.
	var before [maxV]uint64
	var seen uint64
	for j, v := range l.ordered[:m] {
		l.position[v] = uint8(j)
		before[v] = seen
		seen |= 1 << v
	}
	// An XOR of prefixes pairs consecutive selected endpoints.
	// The recurrence also fills odd masks for use as partial results.
	for mask := 1; mask < 1<<m; mask++ {
		t := l.byLabel[bits.TrailingZeros(uint(mask))]
		prev := l.options[mask&(mask-1)]
		ends := prev.ends | 1<<t
		// Previously selected points can never become interior points.
		l.options[mask] = option{ends, (prev.inside ^ before[t]) &^ ends}
	}
}
