package main

import (
	"cmp"
	"math"
	"math/bits"
	"slices"
)

// Every sign used in the boundary test is decided by linear forms in
// one moving coefficient. Walk the full integer line in constant-sign
// intervals. Nonintegral breakpoints are rounded UP. At integral zeros,
// skip precisely the singular value and apply the flip to its right.
type event struct {
	at, v int
	flip  uint16
	zero  bool
}
type axisWalk struct {
	lower, upper int
	// At most one denominator and n-3 distance signs per designated vertex.
	events [maxV * (maxF - 2)]event
	count  int
	g      geometry
}

func (w *axisWalk) sign(a, b int64, v int, mask uint16) bool {
	left, right := a+int64(w.lower)*b, a+int64(w.upper)*b
	if b != 0 && (left <= 0 && right >= 0 || left >= 0 && right <= 0) {
		q, r := -a/b, -a%b
		if r != 0 && (r > 0) == (b > 0) {
			q++
		}
		w.events[w.count] = event{int(q), v, mask, r == 0}
		w.count++
	} else if b == 0 && a == 0 {
		panic("singular start")
	}
	return left > 0 || left == 0 && b < 0
}
func (w *axisWalk) prepare(l *layout, p *planes, g *geometry, i, k int) {
	old := p[i][k]
	p[i][k] = 0
	var dir row
	dir[k] = 1
	w.line(l, p, g, i, dir, -bound, bound)
	p[i][k] = old
}
func (w *axisWalk) line(l *layout, p *planes, g *geometry, i int, dir row, lower, upper int) {
	w.count = 0
	w.lower, w.upper = lower, upper
	old := p[i]
	for v := 0; v < l.nv; v++ {
		if l.mask[v]&(1<<i) == 0 {
			x := g.vertices[v]
			a := dist(x, p[i])
			b := dist(x, dir)
			w.g.signs[v] = g.signs[v] &^ (1 << i)
			if w.sign(a, b, v, 1<<i) {
				w.g.signs[v] |= 1 << i
			}
		} else {
			t := l.vertices[v]
			x := rawPoint(p[t[0]], p[t[1]], p[t[2]])
			p[i] = dir
			y := rawPoint(p[t[0]], p[t[1]], p[t[2]])
			p[i] = old
			rest := uint16((1<<l.n)-1) &^ l.mask[v]
			positive := w.sign(x[3], y[3], v, rest)
			pos := uint16(0)
			for m := rest; m != 0; m &= m - 1 {
				h := bits.TrailingZeros16(m)
				if w.sign(dist(x, p[h]), dist(y, p[h]), v, 1<<h) == positive {
					pos |= 1 << h
				}
			}
			w.g.signs[v] = pos
		}
	}
	slices.SortFunc(w.events[:w.count], func(a, b event) int { return cmp.Compare(a.at, b.at) })
}
func change(c *score, i, inc int) {
	if c.PerFace[i] == 0 {
		c.Simple--
	}
	c.PerFace[i] += inc
	if c.PerFace[i] == 0 {
		c.Simple++
	}
	c.Crossings += inc
}
func (w *axisWalk) flip(l *layout, c *score, e event) {
	t := l.vertices[e.v]
	for h, i := range t {
		j := t[(h+1)%3]
		ends := l.ends[i][j]
		// A cut by the remaining face of either endpoint is not an open mark.
		mask := e.flip &^ (l.mask[ends[0]] | l.mask[ends[1]])
		for m := mask; m != 0; m &= m - 1 {
			k := bits.TrailingZeros16(m)
			d := 1 - 2*int((w.g.marks[i][j]>>k)&1)
			c.Marks += d
			if w.g.marks[i][k]&(1<<j) != 0 {
				change(c, i, d)
			}
			if w.g.marks[j][k]&(1<<i) != 0 {
				change(c, j, d)
			}
		}
		w.g.marks[i][j] ^= mask
		w.g.marks[j][i] ^= mask
	}
}

// Each visit covers every integer value in [lo,hi]. A zero length
// interval never reaches the caller. Invalid counts distinct singular points.
func (w *axisWalk) intervals(l *layout, visit func(lo, hi int, c score)) (invalid int) {
	c := l.count(&w.g)
	lo := w.lower
	for j := 0; j < w.count; {
		x := w.events[j].at
		if lo < x {
			visit(lo, x-1, c)
		}
		bad := false
		for j < w.count && w.events[j].at == x {
			e := w.events[j]
			w.flip(l, &c, e)
			bad = bad || e.zero
			j++
		}
		lo = x
		if bad {
			invalid++
			lo++
		}
	}
	if lo <= w.upper {
		visit(lo, w.upper, c)
	}
	return
}

// Sample a face involved in a crossing or one of its four endpoint
// planes. Some moves target arbitrary planes to escape local traps.
func focus(l *layout, g *geometry, c score, s *rng) int {
	if c.Crossings == 0 || s.intn(4) == 0 {
		return s.intn(l.n)
	}
	r := s.intn(c.Crossings)
	for i := 0; i < l.n; i++ {
		if r >= c.PerFace[i] {
			r -= c.PerFace[i]
			continue
		}
		for j := 0; j < l.n-1; j++ {
			for m := g.marks[i][j] & (uint16(0xfffe) << j); m != 0; m &= m - 1 {
				k := bits.TrailingZeros16(m)
				if g.marks[i][k]&(1<<j) == 0 {
					continue
				}
				if r > 0 {
					r--
					continue
				}
				z := s.intn(7)
				if z < 3 {
					return [3]int{i, j, k}[z]
				}
				other := j
				if z >= 5 {
					other = k
				}
				v := l.ends[i][other][z%2]
				return bits.TrailingZeros16(l.mask[v] &^ ((1 << i) | (1 << other)))
			}
		}
	}
	panic("missing crossing")
}
func (j job) sweep() record {
	l := j.l
	s := j.start(3)
	p := s.cloud(l.n)
	if len(j.in.Planes) > 0 {
		p = l.parse(j.in.Planes)
	}
	var g geometry
	r := j.fresh()
	c, ok := l.evaluate(&g, &p)
	if !ok {
		r.Invalid = 1
		r.Planes = append([]row{}, p[:l.n]...)
		return r
	}
	r.Initial = c.Crossings
	r.consider(&p, l.n, c, 0)
	w := new(axisWalk)
	for step := 1; step <= j.steps; step++ {
		i := focus(l, &g, c, &s)
		k := s.intn(4)
		w.prepare(l, &p, &g, i, k)
		temp := .07 + .80*math.Pow(1-float64(step)/float64(j.steps), 2)
		val := math.Inf(1)
		var chosen score
		var x int64
		bad := w.intervals(l, func(lo, hi int, t score) {
			r.Intervals++
			r.Covered += hi - lo + 1
			cost := float64(t.Crossings) + .007*float64(t.Marks)
			u := (float64(s.next()>>12) + 0.5) / (1 << 52)
			cost += temp * math.Log(-math.Log(u))
			if cost < val {
				val = cost
				chosen = t
				x = int64(lo + s.intn(hi-lo+1))
			}
			if r.BestAt < 0 || t.better(r.score) || t.Crossings == 0 {
				q := p
				q[i][k] = int64(lo + (hi-lo)/2)
				r.consider(&q, l.n, t, step)
			}
		})
		r.Singular += bad
		r.Steps++
		if x != p[i][k] {
			r.Accepted++
		}
		p[i][k] = x
		c, ok = l.evaluate(&g, &p)
		if !ok || c != chosen {
			panic("interval score mismatch")
		}
	}
	return r
}
