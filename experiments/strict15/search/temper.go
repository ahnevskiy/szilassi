package main

import "math"

// A local-search heuristic with replica exchange. Proposals can depend on
// current crossings; this is not a sampler from a specified distribution.
type state struct {
	p planes
	g geometry
	c score
}

func (s *rng) movePlane(p *planes, i int) {
	r := &p[i]
	z := s.intn(100)
	switch {
	case z < 4:
		*r = row{s.coeff(), s.coeff(), s.coeff(), s.coeff()}
	case z < 10:
		r[s.intn(4)] = s.coeff()
	default:
		scale := 1 << (2 + s.intn(12))
		k := s.intn(4)
		for a := range r {
			if z < 68 && k != a {
				continue
			}
			v := r[a] + int64(s.intn(2*scale+1)-scale)
			if v > bound {
				v = 2*bound - v
			}
			if v < -bound {
				v = -2*bound - v
			}
			r[a] = v
		}
	}
}

func (j job) temper() record {
	l := j.l
	r := j.fresh()
	s := j.start(8)
	var q [8]*state
	q[0] = &state{p: l.parse(j.in.Planes)}
	var ok bool
	q[0].c, ok = l.evaluate(&q[0].g, &q[0].p)
	if !ok {
		panic("bad parent")
	}
	for h := 1; h < len(q); h++ {
		q[h] = new(state)
		*q[h] = *q[0]
	}
	r.Initial = q[0].c.Crossings
	r.keepBoundary(l, &q[0].p, q[0].c, 0)
	trial := new(state)
	factor := []float64{0, .001, -.003, .009}[(j.attempt-1)%4]
	value := func(c score) float64 { return float64(c.Crossings) + factor*float64(c.Marks) }
	temps := [8]float64{.055, .11, .155, .20, .25, .31, .39, .52}
	spacing := []int{32, 128, 512}[(j.attempt-1)/4%3]
	for round := 1; round <= j.steps; round++ {
		for h, cur := range q {
			trial.p = cur.p
			i := s.intn(l.n)
			if cur.c.Crossings > 0 && s.intn(4) < (1+(j.attempt-1)/12%2) {
				a, b, k := conflict(&cur.g, cur.c, &s)
				i = l.culprit(a, b, k, &s)
			}
			s.movePlane(&trial.p, i)
			r.Steps++
			trial.c, ok = l.evaluate(&trial.g, &trial.p)
			if !ok {
				r.Invalid++
				continue
			}
			if trial.c.Crossings <= r.Crossings {
				r.keepBoundary(l, &trial.p, trial.c, r.Steps)
			}
			change := value(trial.c) - value(cur.c)
			if change <= 0 || s.pick() < math.Exp(-change/temps[h]) {
				q[h], trial = trial, cur
				r.Accepted++
			}
		}
		if round%spacing == 0 {
			for h := (round / spacing) % 2; h < len(q)-1; h += 2 {
				cost := (value(q[h+1].c) - value(q[h].c)) * (1/temps[h] - 1/temps[h+1])
				if cost <= 0 || s.pick() < math.Exp(-cost) {
					q[h], q[h+1] = q[h+1], q[h]
				}
			}
		}
	}
	return r
}
