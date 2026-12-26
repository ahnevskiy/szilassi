package polygon

import (
	"image"
	"image/color"
	"image/draw"
	"image/png"
	"io"
)

// WritePNG draws the original blue outline and red vertex markers on black.
func (p Polygon) WritePNG(w io.Writer, size int) error {
	img := image.NewRGBA(image.Rect(0, 0, size, size))
	draw.Draw(img, img.Bounds(), image.Black, image.Point{}, draw.Src)
	for i, v := range p {
		s := Segment{v, p[(i+1)%len(p)]}
		s.Draw(img, color.RGBA{B: 255, A: 255})
	}
	for i := range p {
		p[i].Mark(img, color.RGBA{R: 255, A: 255})
	}
	return png.Encode(w, img)
}
