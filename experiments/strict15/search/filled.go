package main

import (
	"math"
	"math/bits"
)

// Each cut of an edge ik by plane j gives a boundary mark of face i
// (and also of face k). For any pair with simple boundaries, count an
// extra contact precisely by the pair rule of 10.2. For self-intersecting
// faces this number is only a search penalty. Exclude marks lying inside
// the common edge, which already imply a boundary crossing.
type contactScore struct {
	Bad       int `json:"bad"`
	BadSimple int `json:"badSimple"`
	Loss      int `json:"loss"`
}

type mark struct {
	v row
	k int
	a bool
}

// All entries have nonzero denominators. For the common line i,j,
// sign(t_x - t_y) = sign(dist(x.v, p[y.k]) / (x.v[3]*y.v[3])).
// We store raw, not normalized, Cramer coordinates. A tie between marks
// of distinct colors is an extra contact. A same-color tie would already
// make that boundary nonsimple.
func wrong(p *planes, i, j int, a, b, signs uint16) bool {
	if a&b != 0 {
		return true
	}
	if a == 0 || b == 0 {
		return false
	}
	var rays [2][maxF]mark
	var n [2]int
	for m := a | b; m != 0; m &= m - 1 {
		k := bits.TrailingZeros16(m)
		v := rawPoint(p[i], p[j], p[k])
		if v[3] == 0 {
			panic("a transverse cut must have a unique intersection")
		}
		// Test which ray by substitution of the endpoint into plane k.
		side := 0
		if (signs&(1<<k) != 0) != (v[3] > 0) {
			side = 1
		}
		// Sort from infinity towards the edge on both sides.
		pos := n[side]
		for pos > 0 {
			prev := rays[side][pos-1]
			d := dist(v, p[prev.k])
			if d == 0 {
				return true
			}
			smaller := (d < 0) != ((v[3] < 0) != (prev.v[3] < 0))
			if smaller != (side == 0) {
				break
			}
			rays[side][pos] = prev
			pos--
		}
		rays[side][pos] = mark{v, k, a&(1<<k) != 0}
		n[side]++
	}
	for side, num := range n {
		for idx := 1; idx < num; idx += 2 {
			if rays[side][idx-1].a != rays[side][idx].a {
				return true
			}
		}
	}
	return false
}
func (l *layout) filled(g *geometry, p *planes, c score) contactScore {
	var cut [maxF][maxF]uint16
	for _, e := range l.edges {
		for m := g.marks[e.i][e.j]; m != 0; m &= m - 1 {
			k := bits.TrailingZeros16(m)
			cut[e.i][k] |= 1 << e.j
			cut[e.j][k] |= 1 << e.i
		}
	}
	var q contactScore
	for _, e := range l.edges {
		i, j := e.i, e.j
		omit := g.marks[i][j]
		a, b := cut[i][j]&^omit, cut[j][i]&^omit
		if a != 0 && b != 0 && wrong(p, i, j, a, b, g.signs[e.a]) {
			q.Bad++
			if c.PerFace[i] == 0 && c.PerFace[j] == 0 {
				q.BadSimple++
			}
		}
	}
	q.Loss = 3*c.Crossings + q.Bad
	return q
}
func (r *record) considerFull(p *planes, n int, c score, q contactScore, at int) {
	if c.Crossings == 0 {
		r.ZeroBoundaries++
		if q.Bad == 0 {
			r.Hits = append(r.Hits, witness{at, append([]row{}, p[:n]...)})
		}
	}
	if r.Contacts == nil || q.Loss < r.Contacts.Loss || q.Loss == r.Contacts.Loss && c.better(r.score) {
		if r.Contacts == nil {
			r.Contacts = new(contactScore)
		}
		*r.Contacts = q
		r.score = c
		r.BestAt = at
		r.Planes = append(r.Planes[:0], p[:n]...)
		r.Per = append(r.Per[:0], c.PerFace[:n]...)
	}
}
func (j job) contact() record {
	l := j.l
	r := j.fresh()
	s := j.start(4)
	if j.mode == "pairs" {
		s = j.start(6)
	}
	var g geometry
	p := s.cloud(l.n)
	if len(j.in.Planes) > 0 {
		p = l.parse(j.in.Planes)
	} else if j.mode == "inspect" {
		panic("inspect needs planes")
	}
	c, ok := l.evaluate(&g, &p)
	if !ok {
		r.Invalid = 1
		r.Planes = append([]row{}, p[:l.n]...)
		return r
	}
	r.Initial = c.Crossings
	q := l.filled(&g, &p, c)
	if j.mode == "pairs" {
		q.Loss = pairLoss(l.n, c, q)
	}
	r.considerFull(&p, l.n, c, q, 0)
	if j.mode == "inspect" {
		return r
	}
	for step := 1; step <= j.steps; step++ {
		trial := p
		s.mutate(&trial, l.n)
		r.Steps++
		t, ok := l.evaluate(&g, &trial)
		if !ok {
			r.Invalid++
			continue
		}
		v := l.filled(&g, &trial, t)
		if j.mode == "pairs" {
			v.Loss = pairLoss(l.n, t, v)
		}
		r.considerFull(&trial, l.n, t, v, step)
		delta := float64(v.Loss-q.Loss) + .02*float64(t.Marks-c.Marks)
		beta := 1 - float64(step)/float64(j.steps)
		temp := .18 + 5.0*beta*beta
		if delta <= 0 || s.pick() < math.Exp(-delta/temp) {
			p = trial
			c = t
			q = v
			r.Accepted++
		}
	}
	return r
}

// Each pair involving a nonsimple face is unresolved, even if its
// formal contact happens to look correct. Only count simple disks.
func pairLoss(n int, c score, q contactScore) int {
	proper := c.Simple*(c.Simple-1)/2 - q.BadSimple
	return 4*(n*(n-1)/2-proper) + c.Crossings
}
