// Package polygon generates simple planar contours on an integer grid.
// It is independent of the seven-plane search in cmd/szilassi.
package polygon

import (
	"errors"
	"fmt"
	"math"
	"math/rand"

	"github.com/ahnevskiy/szilassi/internal/locale"
)

// Polygon stores vertices in boundary order without repeating the first one.
type Polygon []Point

// Generate extends an open chain one vertex at a time, as in the original
// generator. Restart if the chain gets stuck or its closing edge is invalid.
func Generate(rng *rand.Rand, count, size, attempts int) (Polygon, error) {
	if size < 2 || size > math.MaxInt/4/size {
		return nil, fmt.Errorf(locale.Text("invalid grid size %d for an RGBA image", "недопустимый размер сетки %d для изображения RGBA"), size)
	}
	if count < 3 || count > size*size {
		return nil, fmt.Errorf(locale.Text("a %d × %d grid requires between 3 and %d vertices", "на сетке %d × %d нужно от 3 до %d вершин"), size, size, size*size)
	}
	if attempts < 1 {
		return nil, errors.New(locale.Text("the trial count must be positive", "число попыток должно быть положительным"))
	}
	var p Polygon
	for range attempts {
		var ok bool
		p, ok = attempt(rng, p[:0], count, size)
		if ok {
			return p, nil
		}
	}
	return nil, fmt.Errorf(locale.Text("failed to construct a polygon in %d attempts", "не удалось построить контур за %d попыток"), attempts)
}

// Hexagon makes one attempt, using the same draws as Generate(rng, 6, size, 1).
// Its fixed buffer avoids allocating a slice or formatting an error on rejection.
// Ignore the returned points when ok is false.
func Hexagon(rng interface{ Intn(int) int }, size int) (points [6]Point, ok bool) {
	if size < 3 || size > math.MaxInt/4/size {
		return points, false
	}
	_, ok = attempt(rng, points[:0], len(points), size)
	return points, ok
}

func attempt(rng interface{ Intn(int) int }, p Polygon, count, size int) (Polygon, bool) {
	// A partial chain may leave no legal next point, especially on small grids.
	const candidatesPerVertex = 64
	for len(p) < count {
		n := len(p)
		for range candidatesPerVertex {
			next := Point{X: rng.Intn(size), Y: rng.Intn(size)}
			if p.canAppend(next) {
				p = append(p, next)
				break
			}
		}
		if len(p) == n {
			return p, false
		}
	}
	return p, p.canClose()
}

func (p Polygon) canAppend(next Point) bool {
	n := len(p)
	if n == 0 {
		return true
	}
	if next == p[n-1] || n >= 2 && collinear(p[n-2], p[n-1], next) {
		return false
	}
	// Only the last edge of the chain may touch the new edge.
	return p.clear(Segment{p[n-1], next}, 0)
}

func (p Polygon) canClose() bool {
	n := len(p)
	return n >= 3 && !collinear(p[n-2], p[n-1], p[0]) &&
		!collinear(p[n-1], p[0], p[1]) &&
		p.clear(Segment{p[n-1], p[0]}, 1)
}

// The closing edge also shares a vertex with the first edge, so skip it.
func (p Polygon) clear(edge Segment, first int) bool {
	for i := first; i+2 < len(p); i++ {
		if edge.intersectsPoints(&p[i], &p[i+1]) {
			return false
		}
	}
	return true
}
