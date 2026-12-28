package main

import (
	"os"
	"runtime"
	"slices"
	"testing"
	"time"
)

func TestJointIntervals(t *testing.T) {
	checkJoint(t, generateLayout(7, sz), false)
	checkJoint(t, firstLarge(t), os.Getenv("STRICT15_BENCH") == "1")
}
func checkJoint(t *testing.T, l *layout, bench bool) {
	defer runtime.GOMAXPROCS(runtime.GOMAXPROCS(1))
	s := rng(20261228103)
	p := s.cloud(l.n)
	var g geometry
	c, ok := l.evaluate(&g, &p)
	if !ok {
		t.Fatal("singular")
	}
	type result struct {
		c     score
		valid bool
	}
	type line struct {
		d          shift
		lo, hi     int
		slow, fast []result
	}
	var lines []line
	total := 0
	for k := 0; k < 8; k++ {
		d := s.group(l, &g, c)
		// Make one line cross a singularity exactly at t=1:
		// swapping two rows is also a rank-one move with a singular
		// midpoint. Instead, put one row onto another at t=1.
		if k == 0 {
			d = shift{}
			d.u[0] = 1
			for i := range d.v {
				d.v[i] = p[1][i] - p[0][i]
			}
		}
		lo, hi := d.extent(&p)
		n := hi - lo + 1
		lines = append(lines, line{d, lo, hi, make([]result, n), make([]result, n)})
		total += n
	}
	direct := func() time.Duration {
		start := time.Now()
		for _, ln := range lines {
			for i := range ln.slow {
				q := ln.d.apply(p, i+ln.lo)
				c, ok := l.evaluate(&g, &q)
				ln.slow[i] = result{c, ok}
			}
		}
		return time.Since(start)
	}
	sweep := func() time.Duration {
		start := time.Now()
		var w axisWalk
		for _, ln := range lines {
			w.jointLine(l, &p, ln.d)
			next, count := ln.lo, 0
			gap := func(u int) {
				for ; next < u; next++ {
					ln.fast[next-ln.lo] = result{}
					count++
				}
			}
			bad := w.intervals(l, func(u, v int, tally score) {
				if u < next || v < u || v > ln.hi {
					t.Fatal("order")
				}
				gap(u)
				for ; next <= v; next++ {
					ln.fast[next-ln.lo] = result{tally, true}
				}
			})
			gap(ln.hi + 1)
			if count != bad {
				t.Fatal("singular count")
			}
		}
		return time.Since(start)
	}
	verify := func() {
		for k, ln := range lines {
			for i, r := range ln.slow {
				if r != ln.fast[i] {
					t.Fatalf("joint slice=%d param=%d got=%+v expected=%+v", k, ln.lo+i, ln.fast[i], r)
				}
			}
		}
		if lines[0].slow[1-lines[0].lo].valid {
			t.Fatal("missed duplicate rows")
		}
	}
	direct()
	sweep()
	verify()
	t.Logf("K%d lines=%d positions=%d mismatches=0", l.n, len(lines), total)
	if !bench {
		return
	}
	var a, b [7]time.Duration
	for i := range a {
		if i%2 == 0 {
			a[i], b[i] = direct(), sweep()
		} else {
			b[i], a[i] = sweep(), direct()
		}
		verify()
		t.Logf("pair=%d direct_first=%t direct_ns=%d joint_ns=%d", i+1, i%2 == 0, a[i], b[i])
	}
	slices.Sort(a[:])
	slices.Sort(b[:])
	t.Logf("median direct_ns=%d joint_ns=%d speedup=%.3fx", a[3], b[3], float64(a[3])/float64(b[3]))
}
