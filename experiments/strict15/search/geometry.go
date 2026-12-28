// Geometric search for a *fixed* gluing. All coordinates and all decisions
// about intersections of sides use signed integers, no tolerances.
package main

import (
	"fmt"
	"math/bits"
	"strings"
)

const maxF = 15
const maxV = 70
const bound = 16000

// A plane is a*x+b*y+c*z=h. A point is (X,Y,Z)/W, W>0.
// Every product for a signed distance is a sum of at most 24 products
// of four coefficients. 24*16000^4 < 2^63. No normalized division.
type row [4]int64
type planes [maxF]row
type triple [3]int
type edge struct {
	i, j, a, b int
	other      uint16
}
type layout struct {
	n, nv    int
	vertices [maxV]triple
	mask     [maxV]uint16
	edges    []edge
	ends     [maxF][maxF][2]int
	named    [maxF][]int
}
type geometry struct {
	vertices [maxV]row
	signs    [maxV]uint16
	marks    [maxF][maxF]uint16
}
type score struct {
	Crossings int       `json:"crossings"`
	Simple    int       `json:"simple"`
	Marks     int       `json:"marks"`
	PerFace   [maxF]int `json:"-"`
}

func (s score) better(t score) bool {
	if s.Crossings != t.Crossings {
		return s.Crossings < t.Crossings
	}
	if s.Simple != t.Simple {
		return s.Simple > t.Simple
	}
	return s.Marks < t.Marks
}
func generateLayout(n int, word string) *layout {
	if n != 4 && n != 7 && n != 15 {
		panic("expected K4, K7 or K15")
	}
	l := &layout{n: n}
	var ends [maxF][maxF][]int
	for v, w := range strings.Fields(word) {
		if len(w) != 3 || v >= maxV {
			panic("invalid triple")
		}
		var t triple
		for k := range t {
			i := strings.IndexByte("0123456789abcde", w[k])
			if i < 0 || i >= n || (k > 0 && i <= t[k-1]) {
				panic("noncanonical triple")
			}
			t[k] = i
			l.mask[v] |= 1 << i
			l.named[i] = append(l.named[i], v)
		}
		for a, i := range t {
			for _, j := range t[a+1:] {
				ends[i][j] = append(ends[i][j], v)
			}
		}
		l.vertices[v] = t
		l.nv++
	}
	if l.nv != n*(n-1)/3 {
		panic("incorrect vertex count")
	}
	for i := 0; i < n; i++ {
		if len(l.named[i]) != n-1 {
			panic("face size")
		}
		for j := i + 1; j < n; j++ {
			p := ends[i][j]
			if len(p) != 2 {
				panic("edge incidence")
			}
			a, b := p[0], p[1]
			m := l.mask[a] | l.mask[b]
			if bits.OnesCount16(m) != 4 {
				panic("duplicate triple")
			}
			l.edges = append(l.edges, edge{i, j, a, b, uint16((1<<n)-1) &^ m})
			l.ends[i][j] = [2]int{a, b}
			l.ends[j][i] = [2]int{a, b}
		}
	}
	return l
}
func det(a, b, c row, i, j, k int) int64 {
	return a[i]*(b[j]*c[k]-b[k]*c[j]) - a[j]*(b[i]*c[k]-b[k]*c[i]) + a[k]*(b[i]*c[j]-b[j]*c[i])
}
func rawPoint(a, b, c row) row {
	return row{det(a, b, c, 3, 1, 2), det(a, b, c, 0, 3, 2), det(a, b, c, 0, 1, 3), det(a, b, c, 0, 1, 2)}
}
func dist(x, r row) int64 { return x[0]*r[0] + x[1]*r[1] + x[2]*r[2] - x[3]*r[3] }
func (l *layout) vertex(g *geometry, p *planes, v int) bool {
	t := l.vertices[v]
	x := rawPoint(p[t[0]], p[t[1]], p[t[2]])
	if x[3] == 0 {
		return false
	}
	if x[3] < 0 {
		x = row{-x[0], -x[1], -x[2], -x[3]}
	}
	g.vertices[v] = x
	var pos uint16
	for j := 0; j < l.n; j++ {
		d := dist(x, p[j])
		if d == 0 && l.mask[v]&(1<<j) == 0 {
			return false
		}
		if d > 0 {
			pos |= 1 << j
		}
	}
	g.signs[v] = pos
	return true
}
func (l *layout) evaluate(g *geometry, p *planes) (score, bool) {
	for i := 0; i < l.n; i++ {
		for _, x := range p[i] {
			if x < -bound || x > bound {
				panic("coefficient out of range")
			}
		}
	}
	for v := 0; v < l.nv; v++ {
		if !l.vertex(g, p, v) {
			return score{}, false
		}
	}
	return l.count(g), true
}
func (l *layout) count(g *geometry) score {
	var c score
	// A non-incident plane k cuts the open edge ij iff its endpoints
	// have opposite signs against k. Don't count marks at the ends.
	for _, e := range l.edges {
		m := (g.signs[e.a] ^ g.signs[e.b]) & e.other
		g.marks[e.i][e.j] = m
		g.marks[e.j][e.i] = m
		c.Marks += bits.OnesCount16(m)
	}
	// On face i, sides j and k meet in their interiors iff both marks
	// are present. Two different noncoincident lines in the plane have
	// at most one intersection. A common line would violate vertex().
	for i := 0; i < l.n; i++ {
		hits := 0
		for j := 0; j < l.n-1; j++ {
			m := g.marks[i][j] & (uint16(0xfffe) << j)
			for m != 0 {
				k := bits.TrailingZeros16(m)
				hits += int((g.marks[i][k] >> j) & 1)
				m &= m - 1
			}
		}
		c.Crossings += hits
		c.PerFace[i] = hits
		if hits == 0 {
			c.Simple++
		}
	}
	return c
}
func (l *layout) parse(rows []row) planes {
	var p planes
	if len(rows) != l.n {
		panic(fmt.Sprint("expected ", l.n, " rows"))
	}
	copy(p[:], rows)
	return p
}
