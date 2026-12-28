package main

import (
	"encoding/json"
	"os"
	"testing"
)

const tetra = "012 013 023 123"
const sz = "012 016 023 034 045 056 124 135 136 145 235 246 256 346"

var control = planes{{0, 0, -1, 0}, {3, 0, 1, 3}, {0, 2, -1, 6}, {2, -2, 3, -6}, {-3, 0, 1, 3}, {0, -2, -1, 6}, {-2, 2, 3, -6}}

func TestGeometry(t *testing.T) {
	for _, test := range []struct {
		l *layout
		p planes
	}{
		{generateLayout(4, tetra), planes{{1, 1, 1, 1}, {-1, 0, 0, 0}, {0, -1, 0, 0}, {0, 0, -1, 0}}},
		{generateLayout(7, sz), control},
	} {
		var g geometry
		c, ok := test.l.evaluate(&g, &test.p)
		if !ok || c.Simple != test.l.n || c.Crossings != 0 {
			t.Fatal("reference", c, ok)
		}
		test.p[1] = test.p[0]
		if _, ok := test.l.evaluate(&g, &test.p); ok {
			t.Fatal("duplicate plane")
		}
	}
}
func TestSigns(t *testing.T) {
	var w axisWalk
	w.lower, w.upper = -bound, bound
	for _, a := range []int64{-32003, -32000, -31999, -3, -1, 0, 1, 3, 31999, 32000, 32003} {
		for _, b := range []int64{-4, -2, -1, 0, 1, 2, 4} {
			if a == 0 && b == 0 {
				continue
			}
			w.count = 0
			sign := w.sign(a, b, 0, 1)
			for x := -bound; x <= bound; x++ {
				if w.count == 1 && x == w.events[0].at {
					sign = !sign
					if w.events[0].zero {
						if a+b*int64(x) != 0 {
							t.Fatal("spurious zero")
						}
						continue
					}
				}
				if v := a + b*int64(x); v == 0 || sign != (v > 0) {
					t.Fatal(a, b, x)
				}
			}
		}
	}
}
func checkLine(t *testing.T, l *layout, p planes, i, k int) {
	var w axisWalk
	var g geometry
	_, ok := l.evaluate(&g, &p)
	if !ok {
		t.Fatal("invalid starting planes")
	}
	w.prepare(l, &p, &g, i, k)
	next := -bound
	skipped := 0
	checkGap := func(hi int) {
		for ; next < hi; next++ {
			p[i][k] = int64(next)
			if _, ok := l.evaluate(&g, &p); ok {
				t.Fatal("discarded value", next)
			}
			skipped++
		}
	}
	bad := w.intervals(l, func(lo, hi int, c score) {
		if lo < next || lo > hi || hi > bound {
			t.Fatal("bad partition")
		}
		checkGap(lo)
		for ; next <= hi; next++ {
			p[i][k] = int64(next)
			actual, ok := l.evaluate(&g, &p)
			if !ok || actual != c {
				t.Fatal(i, k, next, actual, c, ok)
			}
		}
	})
	checkGap(bound + 1)
	if skipped != bad {
		t.Fatal(skipped, bad)
	}
}
func TestEveryInteger(t *testing.T) {
	l := generateLayout(7, sz)
	for k := 0; k < 4; k++ {
		checkLine(t, l, control, k, k)
	}
	l = firstLarge(t)
	s := rng(20261228103)
	p := s.cloud(15)
	for k := 0; k < 4; k++ {
		checkLine(t, l, p, k, k)
	}
}
func firstLarge(t *testing.T) *layout {
	t.Helper()
	var sample input
	raw, err := os.ReadFile("../../topology/large.json")
	if err != nil {
		t.Fatal(err)
	}
	var catalog struct {
		Sample struct {
			Maps map[string]int `json:"maps"`
		} `json:"sample15"`
	}
	if err = json.Unmarshal(raw, &catalog); err != nil {
		t.Fatal(err)
	}
	for word := range catalog.Sample.Maps {
		if sample.Word == "" || sample.Word > word {
			sample.Word = word
		}
	}
	return generateLayout(15, sample.Word)
}
func TestStreams(t *testing.T) {
	j := job{input{Scheme: 1, N: 7, Word: sz}, generateLayout(7, sz), 1, 100, 20261228103, "anneal"}
	r := j.run()
	q := j.run()
	if r.Trace != q.Trace || r.Trace == "" {
		t.Fatal("non-reproducible")
	}
	j.attempt++
	if r.Trace == j.run().Trace {
		t.Fatal("ignored attempt")
	}
}
func TestOblique(t *testing.T) {
	checkOblique(t, generateLayout(7, sz))
	checkOblique(t, firstLarge(t))
}
func checkOblique(t *testing.T, l *layout) {
	s := rng(20261228103)
	for n := 0; n < 12; n++ {
		p := s.cloud(l.n)
		i := s.intn(l.n)
		dir := s.direction()
		old := p[i]
		lo, hi := limits(old, dir)
		var w axisWalk
		var g geometry
		if _, ok := l.evaluate(&g, &p); !ok {
			t.Fatal("bad start")
		}
		w.line(l, &p, &g, i, dir, lo, hi)
		for _, x := range []int{lo - 1, hi + 1} {
			outside := false
			for _, a := range moved(old, dir, x) {
				outside = outside || a < -bound || a > bound
			}
			if !outside {
				t.Fatal("clipped interval")
			}
		}
		next := lo
		checkGap := func(end int) {
			for ; next < end; next++ {
				p[i] = moved(old, dir, next)
				if _, ok := l.evaluate(&g, &p); ok {
					t.Fatal("valid point skipped")
				}
			}
		}
		w.intervals(l, func(u, v int, c score) {
			if u < next || u > v || v > hi {
				t.Fatal("bad interval")
			}
			checkGap(u)
			for ; next <= v; next++ {
				p[i] = moved(old, dir, next)
				if got, ok := l.evaluate(&g, &p); !ok || got != c {
					t.Fatal("incorrect oblique score")
				}
			}
		})
		checkGap(hi + 1)
	}
}
