package main

import (
	"image"
	"image/color"
	"math"
)

// Segment is a type for desript segment/line with a two points
type Segment struct {
	p1, p2 Point
}

// IsPointBelongLine return True if point belongs to line
func (s *Segment) IsPointBelongLine(p Point) bool {
	deltaX := s.p2.X - s.p1.X
	deltaY := s.p2.Y - s.p1.Y
	deltaZ := s.p2.Z - s.p1.Z
	xPart := precisionRound(float64(p.X-s.p1.X)/float64(deltaX), precision)
	yPart := precisionRound(float64(p.Y-s.p1.Y)/float64(deltaY), precision)
	zPart := precisionRound(float64(p.Z-s.p1.Z)/float64(deltaZ), precision)
	if deltaX == 0 {
		if deltaY == 0 {
			return p.X == s.p1.X && p.Y == s.p1.Y
		}
		if deltaZ == 0 {
			return p.X == s.p1.X && p.Z == s.p1.Z
		}
		return yPart == zPart
	}
	if deltaY == 0 {
		if deltaX == 0 {
			return p.Y == s.p1.Y && p.X == s.p1.X
		}
		if deltaZ == 0 {
			return p.Y == s.p1.Y && p.Z == s.p1.Z
		}
		return xPart == zPart
	}
	if deltaZ == 0 {
		if deltaX == 0 {
			return p.Z == s.p1.Z && p.X == s.p1.X
		}
		if deltaY == 0 {
			return p.Z == s.p1.Z && p.Y == s.p1.Y
		}
		return xPart == yPart
	}
	return (xPart == yPart) && (xPart == zPart)
}

// Draw is for drawing segment on canvas
// Bresenham's line algorithm
func (s *Segment) Draw(canvas *image.RGBA, color color.RGBA) {

	p1 := s.p1
	p2 := s.p2

	mirror := false
	deltaX := int(math.Abs(float64(p2.X - p1.X)))
	deltaY := int(math.Abs(float64(p2.Y - p1.Y)))

	if deltaX < deltaY {
		p1.swapCoordinates()
		p2.swapCoordinates()
		deltaX = int(math.Abs(float64(p2.X - p1.X)))
		deltaY = int(math.Abs(float64(p2.Y - p1.Y)))
		mirror = true
	}

	if p1.X > p2.X {
		swapPoints(&p1, &p2)
	}

	dirX := p2.X - p1.X
	if dirX < 0 {
		dirX = -1
	} else {
		dirX = 1
	}

	dirY := p2.Y - p1.Y
	if dirY < 0 {
		dirY = -1
	} else {
		dirY = 1
	}

	err := 0
	deltaErr := deltaY + 1
	cursor := Point{p1.X, p1.Y, p1.Z}
	for i := 0; cursor.X <= p2.X; cursor.X += dirX {
		i++
		if !mirror {
			cursor.Draw(canvas, color)
		} else {
			mirroredCursor := Point{cursor.Y, cursor.X, cursor.Z}
			mirroredCursor.Draw(canvas, color)
		}
		err += deltaErr
		if err >= (deltaX + 1) {
			cursor.Y += dirY
			err -= deltaX + 1
		}
	}
}

// Vector return coordinates of vector of line "s"
func (s *Segment) Vector() Vector {
	vectorCoordinates := Point{
		s.p1.X - s.p2.X,
		s.p1.Y - s.p2.Y,
		s.p1.Z - s.p2.Z}
	return Vector{vectorCoordinates}
}

func generateSegment() Segment {
	p1 := generatePoint()
	p2 := generatePoint()

	for p1.CheckCompare(p2) == true {
		p2 = generatePoint()
	}
	return Segment{p1, p2}
}

// CheckIntersection reports a proper crossing in XY. The original polygon
// generator also tests adjacent edges, so a shared endpoint must not count.
func (s *Segment) CheckIntersection(s2 Segment) bool {
	seg1, seg2, seg3 := Segment{s.p1, s.p2}, Segment{s.p1, s2.p1}, Segment{s.p1, s2.p2}
	v1, v2, v3 := seg1.Vector(), seg2.Vector(), seg3.Vector()
	a := sign(PseudoDotProduct(v1, v2))
	b := sign(PseudoDotProduct(v1, v3))

	seg4, seg5, seg6 := Segment{s2.p1, s2.p2}, Segment{s2.p1, s.p1}, Segment{s2.p1, s.p2}
	v4, v5, v6 := seg4.Vector(), seg5.Vector(), seg6.Vector()
	c := sign(PseudoDotProduct(v4, v5))
	d := sign(PseudoDotProduct(v4, v6))

	return a*b < 0 && c*d < 0
}

// IntersectsClosed also counts endpoint contacts and overlaps in XY.
func (s Segment) IntersectsClosed(other Segment) bool {
	contains := func(e Segment, p Point) bool {
		a, b := e.p1, e.p2
		return min(a.X, b.X) <= p.X && p.X <= max(a.X, b.X) &&
			min(a.Y, b.Y) <= p.Y && p.Y <= max(a.Y, b.Y) &&
			(b.X-a.X)*(p.Y-a.Y) == (b.Y-a.Y)*(p.X-a.X)
	}
	return s.CheckIntersection(other) ||
		contains(s, other.p1) || contains(s, other.p2) ||
		contains(other, s.p1) || contains(other, s.p2)
}
