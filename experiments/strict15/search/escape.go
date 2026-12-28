package main

import "math"

// Keep the minimum crossing count, breaking ties by the number of simple
// faces and by the number of incompatible pairs on these simple faces.
// For a crossing-free interval, check its midpoint for contacts; the order
// of line marks need not be constant throughout that interval.
func (r *record) keepBoundary(l *layout, p *planes, c score, at int) {
	if r.BestAt >= 0 && (c.Crossings > r.Crossings || c.Crossings == r.Crossings && c.Simple < r.Simple) {
		return
	}
	var g geometry
	if t, ok := l.evaluate(&g, p); !ok || t != c {
		panic("bad interval representative")
	}
	q := l.filled(&g, p, c)
	if c.Crossings == 0 {
		r.ZeroBoundaries++
		if q.Bad == 0 {
			r.Hits = append(r.Hits, witness{at, append([]row{}, p[:l.n]...)})
		}
	}
	if r.BestAt >= 0 && c.Crossings == r.Crossings && c.Simple == r.Simple {
		if q.BadSimple > r.Contacts.BadSimple || q.BadSimple == r.Contacts.BadSimple && c.Marks >= r.Marks {
			return
		}
	}
	r.score = c
	r.BestAt = at
	r.Contacts = &q
	r.Planes = append(r.Planes[:0], p[:l.n]...)
	r.Per = append(r.Per[:0], c.PerFace[:l.n]...)
}

// Choose a crossing every few iterations. A crossing that keeps returning
// occupies more slots in the recent history and costs more to retain.
func (j job) escape() record {
	l := j.l
	s := j.start(7)
	p := l.parse(j.in.Planes)
	var g geometry
	r := j.fresh()
	c, ok := l.evaluate(&g, &p)
	if !ok {
		panic("bad start")
	}
	r.Initial = c.Crossings
	r.keepBoundary(l, &p, c, 0)
	w := new(axisWalk)
	var recent [12]triple
	cursor, used := 0, 0
	period := []int{8, 32, 128, 256}[(j.attempt-1)%4]
	penalty := []float64{.1, .22, .38, .65}[((j.attempt-1)/4)%4]
	for step := 1; step <= j.steps; step++ {
		if step%4096 == 0 && step-r.BestAt >= 2048 {
			p = l.parse(r.Planes)
			c, ok = l.evaluate(&g, &p)
			if !ok || c != r.score {
				panic("bad reset")
			}
			cursor, used = 0, 0
		}
		i := s.intn(l.n)
		if c.Crossings > 0 {
			a, b, h := conflict(&g, c, &s)
			if step%period == 0 {
				recent[cursor] = triple{a, b, h}
				cursor = (cursor + 1) % len(recent)
				used = min(used+1, len(recent))
			}
			if s.intn(3) != 0 {
				i = l.culprit(a, b, h, &s)
			}
		}
		dir := s.direction()
		lo, hi := limits(p[i], dir)
		w.line(l, &p, &g, i, dir, lo, hi)
		temp := .08 + .19*float64(1023-(step-1)%1024)/1023
		var chosen score
		val := math.Inf(1)
		var x int
		r.Singular += w.intervals(l, func(u, v int, t score) {
			r.Intervals++
			r.Covered += v - u + 1
			cost := float64(t.Crossings) + .0005*float64(t.Marks)
			for _, hit := range recent[:used] {
				a, b, h := hit[0], hit[1], hit[2]
				if w.g.marks[a][b]&(1<<h) != 0 && w.g.marks[a][h]&(1<<b) != 0 {
					cost += penalty
				}
			}
			prob := (float64(s.next()>>12) + 0.5) / (1 << 52)
			cost += temp * math.Log(-math.Log(prob))
			if cost < val {
				val = cost
				chosen = t
				x = u + s.intn(v-u+1)
			}
			if t.Crossings <= r.Crossings {
				q := p
				q[i] = moved(q[i], dir, u+(v-u)/2)
				r.keepBoundary(l, &q, t, step)
			}
		})
		r.Steps++
		if x != 0 {
			r.Accepted++
		}
		p[i] = moved(p[i], dir, x)
		c, ok = l.evaluate(&g, &p)
		if !ok || c != chosen {
			panic("bad selection")
		}
	}
	return r
}
