package main

import (
	"cmp"
	"math"
	"math/bits"
	"slices"
)

// Every moving row is a multiple of the SAME vector. All minors of
// P+t*u*v^T are affine in t by alternation, including the 4x4 determinants
// for evaluating one plane at a designated triple. At t=1 the entries
// are bounded by 16016. At either endpoint the true determinant and its
// value at zero are bounded by 24*16000^4 each, so their difference fits.
type shift struct {
	u [maxF]int64
	v row
}

func (d shift) apply(p planes, x int) planes {
	for i, z := range d.u {
		if z != 0 {
			p[i] = moved(p[i], d.v, x*int(z))
		}
	}
	return p
}
func (d shift) extent(p *planes) (int, int) {
	lo, hi := -2*bound, 2*bound
	for i, z := range d.u {
		if z != 0 {
			r := moved(row{}, d.v, int(z))
			a, b := limits(p[i], r)
			lo = max(a, lo)
			hi = min(b, hi)
		}
	}
	return lo, hi
}
func (w *axisWalk) jointLine(l *layout, p *planes, d shift) {
	w.count = 0
	w.lower, w.upper = d.extent(p)
	q := d.apply(*p, 1)
	for v := 0; v < l.nv; v++ {
		t := l.vertices[v]
		x := rawPoint(p[t[0]], p[t[1]], p[t[2]])
		y := rawPoint(q[t[0]], q[t[1]], q[t[2]])
		rest := uint16((1<<l.n)-1) &^ l.mask[v]
		positive := w.sign(x[3], y[3]-x[3], v, rest)
		w.g.signs[v] = 0
		for m := rest; m != 0; m &= m - 1 {
			h := bits.TrailingZeros16(m)
			z := dist(x, p[h])
			if w.sign(z, dist(y, q[h])-z, v, 1<<h) == positive {
				w.g.signs[v] |= 1 << h
			}
		}
	}
	slices.SortFunc(w.events[:w.count], func(a, b event) int { return cmp.Compare(a.at, b.at) })
}

func (s *rng) group(l *layout, g *geometry, c score) shift {
	i := focus(l, g, c, s)
	d := shift{v: s.direction()}
	d.u[i] = 1
	// Draw a subset containing i, with both signs of motion represented
	// in the sampling law. Always change at least two rows.
	j := (i + 1 + s.intn(l.n-1)) % l.n
	d.u[j] = int64(1 - 2*s.intn(2))
	size := []int{0, 0, 1, 2, 4, 8, 15}[s.intn(7)]
	for k := 0; k < l.n; k++ {
		if k != i && k != j && s.intn(l.n) < size {
			d.u[k] = int64(1 - 2*s.intn(2))
		}
	}
	return d
}

func (j job) joint() record {
	l := j.l
	s := j.start(9)
	r := j.fresh()
	p := l.parse(j.in.Planes)
	var g geometry
	c, ok := l.evaluate(&g, &p)
	if !ok {
		panic("bad parent")
	}
	r.Initial = c.Crossings
	r.keepBoundary(l, &p, c, 0)
	w := new(axisWalk)
	factor := []float64{0, .001, -.003, .009}[(j.attempt-1)%4]
	maxTemp := []float64{.12, .22, .33, .46}[(j.attempt-1)/4%4]
	for step := 1; step <= j.steps; step++ {
		if step%4096 == 0 && step-r.BestAt >= 2048 {
			p = l.parse(r.Planes)
			c, ok = l.evaluate(&g, &p)
			if !ok || c != r.score {
				panic("bad reset")
			}
		}
		dir := s.group(l, &g, c)
		w.jointLine(l, &p, dir)
		temp := .04 + maxTemp*float64(2047-(step-1)%2048)/2047
		var chosen score
		val := math.Inf(1)
		var x int
		r.Singular += w.intervals(l, func(u, v int, t score) {
			r.Intervals++
			r.Covered += v - u + 1
			cost := float64(t.Crossings) + factor*float64(t.Marks)
			prob := (float64(s.next()>>12) + 0.5) / (1 << 52)
			cost += temp * math.Log(-math.Log(prob))
			if cost < val {
				val = cost
				chosen = t
				x = u + s.intn(v-u+1)
			}
			if t.Crossings <= r.Crossings {
				q := dir.apply(p, u+(v-u)/2)
				r.keepBoundary(l, &q, t, step)
			}
		})
		r.Steps++
		if x != 0 {
			r.Accepted++
		}
		p = dir.apply(p, x)
		c, ok = l.evaluate(&g, &p)
		if !ok || c != chosen {
			panic("joint interval mismatch")
		}
	}
	return r
}
