package main

import (
	"cmp"
	"math/bits"
	"slices"
)

// Scheme A in docs/01-szilassi.md. Each vertex is named by its three faces.
var triples = [14][3]int{
	{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 5, 6}, {0, 1, 6},
	{1, 2, 4}, {1, 3, 5}, {1, 3, 6}, {1, 4, 5},
	{2, 3, 5}, {2, 4, 6}, {2, 5, 6}, {3, 4, 6},
}

// edge[i][j] contains the two vertices whose names include both i and j.
var edge = makeEdges()

func makeEdges() (edges [7][7][2]int) {
	for i := range edges {
		for j := i + 1; j < len(edges); j++ {
			var ends []int
			for v, t := range triples {
				if slices.Contains(t[:], i) && slices.Contains(t[:], j) {
					ends = append(ends, v)
				}
			}
			if len(ends) != 2 {
				panic("each pair of faces must define exactly one edge")
			}
			edges[i][j] = [2]int(ends)
			edges[j][i] = edges[i][j]
		}
	}
	return edges
}

// Face 0 follows the first six triples. Walk each other face starting
// with its common edge with 0 in the opposite direction.
func faceCycles() (faces [7][6]int) {
	faces[0] = [6]int{0, 1, 2, 3, 4, 5}
	for i := 1; i <= 6; i++ {
		v, previous := i-1, 0
		faces[i][0] = v
		for k := 1; k < 6; k++ {
			a, b := edge[i][previous][0], edge[i][previous][1]
			if v == a {
				v = b
			} else {
				v = a
			}
			faces[i][k] = v
			for _, next := range triples[v] {
				if next != i && next != previous {
					previous = next
					break
				}
			}
		}
	}
	return faces
}

// Plane ax+by+cz=d. A point stores (X,Y,Z,W) for (X/W,Y/W,Z/W).
// The original family has coefficients bounded by 12. The larger A/B/C
// family checks column-specific bounds before using this arithmetic.
type plane [4]int64
type point [4]int64
type planes [7]plane
type vertices [14]point

// Keep the signed determinant for the interval check in TestDeformation.
func cramer(a, b, c plane) point {
	det := func(i, j, k int) int64 {
		return a[i]*(b[j]*c[k]-b[k]*c[j]) -
			a[j]*(b[i]*c[k]-b[k]*c[i]) +
			a[k]*(b[i]*c[j]-b[j]*c[i])
	}
	return point{det(3, 1, 2), det(0, 3, 2), det(0, 1, 3), det(0, 1, 2)}
}

func intersect(a, b, c plane) point {
	p := cramer(a, b, c)
	if p[3] < 0 {
		for i := range p {
			p[i] = -p[i]
		}
	}
	return p
}

func (p plane) side(v point) int64 {
	return p[0]*v[0] + p[1]*v[1] + p[2]*v[2] - p[3]*v[3]
}

// intersect normalizes finite points to W > 0. For a negative numerator
// Mul64 treats x as x+2^64, so subtract the extra w from the high word.
func coordinateProduct(x, w int64) (int64, uint64) {
	hi, lo := bits.Mul64(uint64(x), uint64(w))
	if x < 0 {
		hi -= uint64(w)
	}
	return int64(hi), lo
}

// The cross products can exceed int64 even though all four coordinates fit.
func compare(a, b point, axis int) int {
	ah, al := coordinateProduct(a[axis], b[3])
	bh, bl := coordinateProduct(b[axis], a[3])
	if c := cmp.Compare(ah, bh); c != 0 {
		return c
	}
	return cmp.Compare(al, bl)
}

// Multiplying two plane evaluations can overflow even on the 17x17 grid.
func opposite(a, b int64) bool {
	return a < 0 && b > 0 || a > 0 && b < 0
}

// Both faces meet on one line. An edge crossing the other's plane
// gives a cut on that line. A cut inside their shared edge means a
// self-intersection. Outside it, the two filled regions must be disjoint.
func (p *planes) validPair(v *vertices, i, j int) bool {
	ends := edge[i][j]
	left, right := v[ends[0]], v[ends[1]]
	axis := 0
	for axis < 3 && compare(left, right, axis) == 0 {
		axis++
	}
	if axis == 3 {
		return false
	}
	if compare(left, right, axis) > 0 {
		left, right = right, left
	}

	type cut struct {
		at   point
		face int
	}
	var before, after []cut
	for _, f := range [2]int{i, j} {
		other := i
		if f == i {
			other = j
		}
		for k := range p {
			if k == i || k == j {
				continue
			}
			e := edge[f][k]
			if !opposite(p[other].side(v[e[0]]), p[other].side(v[e[1]])) {
				continue
			}
			at := intersect(p[i], p[j], p[k])
			switch {
			case at[3] == 0:
				return false
			case compare(at, left, axis) < 0:
				before = append(before, cut{at, f})
			case compare(at, right, axis) > 0:
				after = append(after, cut{at, f})
			default: // another edge crosses the shared edge
				return false
			}
		}
	}
	// Sweep from each infinity towards the shared edge. After entering
	// one face we must exit that same face before entering the other.
	slices.SortFunc(before, func(a, b cut) int { return compare(a.at, b.at, axis) })
	slices.SortFunc(after, func(a, b cut) int { return compare(b.at, a.at, axis) })
	for _, cuts := range [][]cut{before, after} {
		for k := 1; k < len(cuts); k++ {
			a, b := cuts[k-1], cuts[k]
			if compare(a.at, b.at, axis) == 0 || (k%2 == 1 && a.face != b.face) {
				return false
			}
		}
	}
	return true
}

func (p planes) realize() (vertices, bool) {
	v, outcome := p.classify()
	return v, outcome == success
}
