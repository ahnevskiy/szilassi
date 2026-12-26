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
