package main

import (
	"math"
	"math/bits"
)

// lo and hi are the extreme integer steps keeping all four coefficients
// within the box. All divisions below have a nonnegative dividend.
func limits(r, d row) (int, int) {
	lo, hi := 2*bound, 2*bound
	if d == (row{}) {
		panic("zero direction")
	}
	for i, x := range r {
		b := d[i]
		if b == 0 {
			continue
		}
		if b < 0 {
			x = -x
			b = -b
		}
		lo = min(lo, int((bound+x)/b))
		hi = min(hi, int((bound-x)/b))
	}
	return -lo, hi
}
func moved(r, d row, x int) row {
	for i, c := range d {
		r[i] += c * int64(x)
	}
	return r
}
func (s *rng) direction() row {
	var d row
	if s.intn(4) == 0 {
		d[s.intn(4)] = 1
		return d
	}
	scale := 1 << s.intn(5)
	for d == (row{}) {
		for i := range d {
			d[i] = int64(s.intn(2*scale+1) - scale)
		}
	}
	return d
}
func conflict(g *geometry, c score, s *rng) (int, int, int) {
	target := s.intn(c.Crossings)
	for i, a := range c.PerFace {
		if target >= a {
			target -= a
			continue
		}
		for j, m := range g.marks[i] {
			for m &= uint16(0xfffe) << j; m != 0; m &= m - 1 {
				k := bits.TrailingZeros16(m)
				if g.marks[i][k]&(1<<j) == 0 {
					continue
				}
				if target == 0 {
					return i, j, k
				}
				target--
			}
		}
	}
	panic("missing target")
}
func (l *layout) culprit(a, b, c int, s *rng) int {
	z := s.intn(7)
	if z < 3 {
		return [3]int{a, b, c}[z]
	}
	if z > 4 {
		b = c
	}
	v := l.ends[a][b][z&1]
	return bits.TrailingZeros16(l.mask[v] &^ ((1 << a) | (1 << b)))
}
func (j job) repair() record {
	l := j.l
	s := j.start(5)
	p := l.parse(j.in.Planes)
	var g geometry
	r := j.fresh()
	c, ok := l.evaluate(&g, &p)
	if !ok {
		panic("bad parent")
	}
	r.Initial = c.Crossings
	r.consider(&p, l.n, c, 0)
	w := new(axisWalk)
	// Penalize one chosen crossing on most moves. The original C is
	// always used to keep the record, regardless of temporary weights.
	for step := 1; step <= j.steps; step++ {
		if step%512 == 0 && step-r.BestAt >= 512 {
			p = l.parse(r.Planes)
			c, ok = l.evaluate(&g, &p)
			if !ok || c != r.score {
				panic("corrupt restart")
			}
		}
		var a, b, h int
		i := s.intn(l.n)
		target := c.Crossings > 0 && s.intn(5) != 0
		if target {
			a, b, h = conflict(&g, c, &s)
			i = l.culprit(a, b, h, &s)
		}
		dir := s.direction()
		lo, hi := limits(p[i], dir)
		w.line(l, &p, &g, i, dir, lo, hi)
		temp := .05 + .19*float64(511-(step-1)%512)/511
		bias := []float64{0, .65, 1.1, 1.6}[(j.attempt-1)%4]
		if j.attempt%8 >= 5 {
			temp *= 1.5
		}
		var chosen score
		val := math.Inf(1)
		var x int
		r.Singular += w.intervals(l, func(u, v int, t score) {
			r.Intervals++
			r.Covered += v - u + 1
			cost := float64(t.Crossings) + .004*float64(t.Marks)
			if target && w.g.marks[a][b]&(1<<h) != 0 && w.g.marks[a][h]&(1<<b) != 0 {
				cost += bias
			}
			prob := (float64(s.next()>>12) + 0.5) / (1 << 52)
			cost += temp * math.Log(-math.Log(prob))
			if cost < val {
				val = cost
				chosen = t
				x = u + s.intn(v-u+1)
			}
			if t.better(r.score) || t.Crossings == 0 {
				q := p
				q[i] = moved(q[i], dir, u+(v-u)/2)
				r.consider(&q, l.n, t, step)
			}
		})
		r.Steps++
		if x != 0 {
			r.Accepted++
		}
		p[i] = moved(p[i], dir, x)
		c, ok = l.evaluate(&g, &p)
		if !ok || c != chosen {
			panic("directional score mismatch")
		}
	}
	return r
}
