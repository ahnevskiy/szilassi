package polygon

import (
	"math"
	"testing"
)

// Reference form used before the orientation-sign optimization.
func referenceClosed(s, other Segment) bool {
	contains := func(e Segment, p Point) bool {
		a, b := e.p1, e.p2
		return min(a.X, b.X) <= p.X && p.X <= max(a.X, b.X) &&
			min(a.Y, b.Y) <= p.Y && p.Y <= max(a.Y, b.Y) &&
			collinear(a, b, p)
	}
	return s.CheckIntersection(other) ||
		contains(s, other.p1) || contains(s, other.p2) ||
		contains(other, s.p1) || contains(other, s.p2)
}

func TestClosedEquivalent(t *testing.T) {
	// All ordered quadruples include reversed, touching, overlapping and
	// zero-length segments. The second grid spans the full generator range.
	m := int(math.Sqrt(float64(math.MaxInt/4))) - 1
	for _, axis := range [][]int{{-2, -1, 0, 1, 2}, {0, 1, m - 1, m}} {
		var pts []Point
		for _, x := range axis {
			for _, y := range axis {
				pts = append(pts, xy(x, y))
			}
		}
		for _, a := range pts {
			for _, b := range pts {
				for _, c := range pts {
					for _, d := range pts {
						s, other := Segment{a, b}, Segment{c, d}
						if s.IntersectsClosed(other) != referenceClosed(s, other) {
							t.Fatalf("changed closed contact for %v and %v", s, other)
						}
					}
				}
			}
		}
	}
}
