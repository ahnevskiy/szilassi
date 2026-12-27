package main

import (
	"os"
	"reflect"
	"slices"
	"testing"

	"github.com/ahnevskiy/szilassi/internal/opencl"
)

func TestGPU7Atlas(t *testing.T) {
	// All singletons, plus overlapping prefix buckets and all three masks.
	var rows []record7
	for bit := 0; bit < 15; bit++ {
		rows = append(rows, record7{1 << bit, 1 << ((bit + 1) % 15), 1 << ((bit + 2) % 15)})
	}
	a := buildAtlas7(map[canon7][]record7{
		{}:                   rows,
		{rows: [5]uint16{1}}: make([]record7, atlasRows7+1), // must miss as a whole
	})
	if len(a.records) != variants7*atlasRows7 {
		t.Fatal("wrong number of complete keys")
	}
	perms := atlasPermutations7()
	if len(perms) != 120 {
		t.Fatal("expected 5! permutations")
	}
	for rank, p := range perms {
		if p[0] != 0 || rank > 0 && slices.Compare(p[:], perms[rank-1][:]) <= 0 {
			t.Fatalf("permutation %d is out of order: %v", rank, p)
		}
		var bitIDs []int
		for i := 0; i < 6; i++ {
			for j := i + 1; j < 6; j++ {
				x, y := min(p[i], p[j]), max(p[i], p[j])
				bitIDs = append(bitIDs, x*(11-x)/2+y-x-1)
			}
		}
		off := a.offsets[rank*513:][:513]
		rec := a.records[rank*atlasRows7:][:atlasRows7]
		if int(off[512]) != len(rows) {
			t.Fatalf("lost records for permutation %d", rank)
		}
		for i, id := range bitIDs {
			prefix := (1<<id&31)*16 + ((1 << id) >> 5 & 15)
			want := uint64(1)<<id | 1<<(16+bitIDs[(i+1)%15]) | 1<<(32+bitIDs[(i+2)%15])
			if !slices.Contains(rec[off[prefix]:off[prefix+1]], want) {
				t.Fatalf("permutation %d, record %d missing from prefix %d", rank, i, prefix)
			}
		}
	}

	var s solver
	if !s.prepare(draw(2026122717, 285, 7, 64)) {
		t.Fatal("invalid positive control")
	}
	for f := 0; f < 7; f++ {
		var bits []uint64
		for i := 0; i < 7; i++ {
			for j := i + 1; j < 7; j++ {
				if f != i && f != j {
					bits = append(bits, s.through[f][i].mask&s.through[f][j].mask)
				}
			}
		}
		for m, got := range a.lift[f*localMasks7:][:localMasks7] {
			var want uint64
			for b, bit := range bits {
				if m&(1<<b) != 0 {
					want |= bit
				}
			}
			if got != want {
				t.Fatalf("face %d mask %x: got %x want %x", f, m, got, want)
			}
		}
	}
}

func TestGPU7Device(t *testing.T) {
	if os.Getenv("BLIND_GPU_TEST") != "1" {
		t.Skip("set BLIND_GPU_TEST=1 to run on OpenCL hardware")
	}
	d, err := opencl.New()
	if err != nil {
		t.Fatal(err)
	}
	defer d.Close()
	filter, err := newGPU7(d, 969)
	if err != nil {
		t.Fatal(err)
	}
	g := filter.(*gpu7Filter)
	for _, c := range []struct {
		seed, start uint64
		n           int
	}{
		{2026122717, 1, 969},               // includes y and z sorting axes, degeneracy and a hit
		{0x61c8864680b583eb, 1, 1},         // first 32-bit draw is zero and must be rejected
		{^uint64(0), lastTrial - 128, 129}, // final legal trial and partial work group
	} {
		states, coeff, err := g.dispatch(c.seed, c.start, c.n, true)
		if err != nil || len(states) != c.n || len(coeff) != 28*c.n {
			t.Fatalf("trace sizes %d %d, err=%v", len(states), len(coeff), err)
		}
		plain, noTrace, err := g.dispatch(c.seed, c.start, c.n, false)
		if err != nil || noTrace != nil || !slices.Equal(plain, states) {
			t.Fatalf("non-traced dispatch differs, err=%v", err)
		}
		var s solver
		for i, state := range states {
			trial := c.start + uint64(i)
			planes := draw(c.seed, trial, 7, 64)
			for f, p := range planes {
				for j, v := range p {
					if got := coeff[28*i+4*f+j]; int64(got) != v {
						t.Fatalf("seed %d trial %d parameter [%d,%d] got %d want %d", c.seed, trial, f, j, got, v)
					}
				}
			}
			want := uint32(gpuDegenerate)
			if s.prepare(planes) {
				if state == gpuUnknown || state == gpuOverflow {
					continue
				}
				want = gpuEmpty
				if s.possible7() {
					want = gpuCandidate
				}
			}
			if state != want {
				t.Fatalf("seed %d trial %d GPU code %d, CPU code %d", c.seed, trial, state, want)
			}
		}
	}
	if _, _, err := g.dispatch(1, lastTrial, 2, true); err == nil {
		t.Fatal("trial outside generator stream accepted")
	}

	// Force both fallback paths on an actual hit. In each case all models
	// and coefficients must survive the transition to the CPU.
	c := config{Seed: 2026122717, Start: 285, Faces: 7, Bound: 64, Trials: 1, Workers: 1, Genus: -1, WithTrace: true}
	want := run(c)
	if len(want.Hits) == 0 {
		t.Fatal("positive control missing")
	}
	check := func(code uint32) {
		t.Helper()
		got, stats, err := runGPU(c, g)
		if err != nil || stats.counts[code] != 1 || !reflect.DeepEqual(got, want) {
			t.Fatalf("code %d: inconsistent CPU replay, stats=%+v err=%v", code, stats, err)
		}
	}
	check(gpuCandidate)
	g.limit = 0
	check(gpuOverflow)
	g.limit = 4096
	if err := d.Write(g.keys, make([]byte, 6*atlasSlots7*4)); err != nil {
		t.Fatal(err)
	}
	check(gpuUnknown)
}
