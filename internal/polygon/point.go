package polygon

import (
	"fmt"
	"image"
	"image/color"
)

// Point keeps the original three coordinates. The generator uses Z = 0.
type Point struct {
	X, Y, Z int
}

// Mark draws a cross around a vertex.
func (p Point) Mark(canvas *image.RGBA, c color.RGBA) {
	canvas.Set(p.X+1, p.Y, c)
	canvas.Set(p.X-1, p.Y, c)
	canvas.Set(p.X, p.Y+1, c)
	canvas.Set(p.X, p.Y-1, c)
}

func (p Point) String() string {
	return fmt.Sprintf("(%d, %d, %d)", p.X, p.Y, p.Z)
}
