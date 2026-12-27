package polygon

import (
	"image"
	"image/color"
)

// Segment is a closed line segment. All predicates use the XY projection.
type Segment struct {
	p1, p2 Point
}

// The grid size check in Generate bounds both products and their difference.
func turn(a, b, p Point) int {
	return (b.X-a.X)*(p.Y-a.Y) - (b.Y-a.Y)*(p.X-a.X)
}

func collinear(a, b, p Point) bool {
	return turn(a, b, p) == 0
}

// CheckIntersection reports a proper crossing, excluding contact and overlap.
func (s Segment) CheckIntersection(other Segment) bool {
	straddles := func(a, b Segment) bool {
		x, y := turn(a.p1, a.p2, b.p1), turn(a.p1, a.p2, b.p2)
		return x < 0 && y > 0 || x > 0 && y < 0
	}
	return straddles(s, other) && straddles(other, s)
}

// IntersectsClosed also counts endpoint contacts and overlaps in XY.
func (s Segment) IntersectsClosed(other Segment) bool {
	return s.intersectsPoints(&other.p1, &other.p2)
}

// While extending a contour, the other edge already lives in the point
// slice. Read its endpoints directly instead of constructing a Segment.
func (s *Segment) intersectsPoints(first, second *Point) bool {
	a, b, c, d := s.p1, s.p2, *first, *second
	x, y := turn(a, b, c), turn(a, b, d)
	u, v := turn(c, d, a), turn(c, d, b)
	if x != 0 && y != 0 && u != 0 && v != 0 {
		// XOR marks opposite signs. Both pairs must straddle their
		// supporting line. Multiplying two turns could overflow.
		return (x^y)&(u^v) < 0
	}
	// No proper crossing is possible. Only a collinear endpoint
	// inside the opposite segment's box can give closed contact.
	inside := func(a, b, p Point) bool {
		return min(a.X, b.X) <= p.X && p.X <= max(a.X, b.X) &&
			min(a.Y, b.Y) <= p.Y && p.Y <= max(a.Y, b.Y)
	}
	return x == 0 && inside(a, b, c) || y == 0 && inside(a, b, d) ||
		u == 0 && inside(c, d, a) || v == 0 && inside(c, d, b)
}

// Draw walks the longer axis one pixel at a time.
func (s Segment) Draw(canvas *image.RGBA, c color.RGBA) {
	a, b := s.p1, s.p2
	dx := max(a.X, b.X) - min(a.X, b.X)
	dy := max(a.Y, b.Y) - min(a.Y, b.Y)
	mirror := dx < dy
	if mirror {
		a.X, a.Y = a.Y, a.X
		b.X, b.Y = b.Y, b.X
		dx, dy = dy, dx
	}
	if a.X > b.X {
		a, b = b, a
	}
	step := 1
	if a.Y > b.Y {
		step = -1
	}
	y, err := a.Y, 0
	for x := a.X; x <= b.X; x++ {
		if mirror {
			canvas.Set(y, x, c)
		} else {
			canvas.Set(x, y, c)
		}
		err += dy + 1
		if err >= dx+1 {
			y += step
			err -= dx + 1
		}
	}
}
