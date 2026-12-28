package main

import (
	"crypto/sha256"
	"encoding/json"
	"fmt"
	"os"
	"runtime"
	"slices"
	"testing"
	"time"
)

// STRICT15_BENCH=1 go test -count=1 -v -run '^TestDenseSweepBenchmark$' ./experiments/strict15/search
// Both paths materialize the full table, including singular inputs, in
// (axis, value) order. This times boundary scoring only, not a search run.
func TestDenseSweepBenchmark(t *testing.T) {
	if os.Getenv("STRICT15_BENCH") != "1" {
		t.Skip("set STRICT15_BENCH=1 for the paired timing run")
	}
	defer runtime.GOMAXPROCS(runtime.GOMAXPROCS(1))
	const seed, width, repeats = 20261228103, 2*bound + 1, 7
	raw, err := os.ReadFile("../../topology/large.json")
	if err != nil {
		t.Fatal(err)
	}
	var catalog struct {
		Sample struct {
			Maps map[string]int `json:"maps"`
		} `json:"sample15"`
	}
	if err := json.Unmarshal(raw, &catalog); err != nil {
		t.Fatal(err)
	}
	word := ""
	for w := range catalog.Sample.Maps {
		if word == "" || w < word {
			word = w
		}
	}
	l := generateLayout(15, word)
	s := rng(seed)
	initial := s.cloud(l.n)
	t.Logf("%s %s/%s GOMAXPROCS=%d seed=%d axes=(k,k), k=0..3 x=[%d,%d] step=1",
		runtime.Version(), runtime.GOOS, runtime.GOARCH, runtime.GOMAXPROCS(0), seed, -bound, bound)
	t.Logf("first K15 layout SHA-256=%x planes=%v", sha256.Sum256([]byte(word)), initial)

	type outcome struct {
		score
		valid bool
	}
	direct, sweep := make([]outcome, 4*width), make([]outcome, 4*width)
	runDirect := func() time.Duration {
		start := time.Now()
		var g geometry
		for k := 0; k < 4; k++ {
			p := initial
			for x := -bound; x <= bound; x++ {
				p[k][k] = int64(x)
				c, ok := l.evaluate(&g, &p)
				direct[k*width+x+bound] = outcome{c, ok}
			}
		}
		return time.Since(start)
	}
	runSweep := func() time.Duration {
		start := time.Now()
		var g geometry
		var w axisWalk
		p := initial
		if _, ok := l.evaluate(&g, &p); !ok {
			t.Fatal("singular initial configuration")
		}
		for k := 0; k < 4; k++ {
			w.prepare(l, &p, &g, k, k)
			next, skipped := -bound, 0
			gap := func(end int) {
				for ; next < end; next++ {
					sweep[k*width+next+bound] = outcome{}
					skipped++
				}
			}
			bad := w.intervals(l, func(lo, hi int, c score) {
				if lo < next || hi < lo || hi > bound {
					t.Fatal("broken partition", k, lo, hi)
				}
				gap(lo)
				for ; next <= hi; next++ {
					sweep[k*width+next+bound] = outcome{c, true}
				}
			})
			gap(bound + 1)
			if skipped != bad || p != initial {
				t.Fatal("singular count or input mismatch", k, skipped, bad)
			}
		}
		return time.Since(start)
	}
	verify := func() {
		for i, got := range sweep {
			if got != direct[i] {
				t.Fatalf("k=%d x=%d direct=%+v sweep=%+v", i/width, i%width-bound, direct[i], got)
			}
		}
	}
	runDirect()
	runSweep()
	verify()
	var base, fast [repeats]time.Duration
	for i := range base {
		order := "direct,sweep"
		if i%2 == 0 {
			base[i], fast[i] = runDirect(), runSweep()
		} else {
			order = "sweep,direct"
			fast[i], base[i] = runSweep(), runDirect()
		}
		verify()
		t.Logf("repeat=%d order=%s direct_ns=%d sweep_ns=%d", i+1, order, base[i], fast[i])
	}
	h := sha256.New()
	singular := 0
	for _, v := range direct {
		fmt.Fprintln(h, v)
		if !v.valid {
			singular++
		}
	}
	t.Logf("positions=%d singular=%d mismatches=0 table SHA-256=%x", len(direct), singular, h.Sum(nil))
	slices.Sort(base[:])
	slices.Sort(fast[:])
	b, f := base[repeats/2], fast[repeats/2]
	t.Logf("median direct_ns=%d sweep_ns=%d speedup=%.3fx", b, f, float64(b)/float64(f))
}
