package main

import (
	"os"
	"reflect"
	"testing"

	"github.com/ahnevskiy/szilassi/internal/opencl"
)

func TestGPU8(t *testing.T) {
	if os.Getenv("BLIND_GPU_TEST") != "1" {
		t.Skip("set BLIND_GPU_TEST=1 with an OpenCL device")
	}
	d, err := opencl.New()
	if err != nil {
		t.Fatal(err)
	}
	defer d.Close()
	f, err := newGPU8(d, groupTrials8+1)
	if err != nil {
		t.Fatal(err)
	}
	g := f.(*gpu8Filter)

	// Positive controls are essential: the random pilot had no hits on
	// eight planes. Halve the offsets in the second example by uniformly
	// rescaling all coordinates; use twice the normals where d is odd.
	a := []plane{{3, -4, -2, 5}, {-3, 4, -2, 5}, {3, 4, 2, 5}, {-3, -4, 2, 5},
		{2, -5, 5, -3}, {-2, 5, 5, -3}, {2, 5, -5, -3}, {-2, -5, -5, -3}}
	b := []plane{{-21, -3, 10, 40}, {21, 3, 10, 40}, {6, 0, 2, 13}, {-6, 0, 2, 13},
		{0, 6, -2, 13}, {0, -6, -2, 13}, {-3, 21, -10, 40}, {3, -21, -10, 40}}
	var inputs []int32
	var oracle solver
	for _, p := range [][]plane{a, b} {
		for i := range 8 {
			if valid, models := oracle.solve(p, -1); !valid || len(models) == 0 {
				t.Fatalf("invalid eight-plane positive control: %v", p)
			}
			for _, h := range p {
				for _, x := range h {
					inputs = append(inputs, int32(x))
				}
			}
			p[i], p[7-i] = p[7-i], p[i]
			for j := range p[i] {
				p[i][j] *= -1
			}
		}
	}
	// A repeated plane and four distinct planes through the origin.
	for i := range 2 {
		p := momentPlanes(8)
		if i == 0 {
			p[0] = p[1]
		} else {
			for j := range 4 {
				p[j][3] = 0
			}
		}
		for _, h := range p {
			for _, x := range h {
				inputs = append(inputs, int32(x))
			}
		}
	}
	if err := d.Write(g.coeff, gpuBytes(inputs)); err != nil {
		t.Fatal(err)
	}
	states, _, err := g.execute(0, 1, len(inputs)/32, 2)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("fixture states: %v", states)
	for i, s := range states {
		if i < 16 && s != gpuCandidate || i >= 16 && s != gpuDegenerate {
			t.Fatalf("fixture %d state %d", i, s)
		}
	}

	for _, cfg := range []config{
		{Seed: 2026122718, Start: 1, Trials: groupTrials8 + 1, Faces: 8, Bound: 64, Genus: -1, Workers: 12, WithTrace: true},
		// -gamma makes the first SplitMix word zero, forcing rejection.
		{Seed: 0x61c8864680b583eb, Start: 1, Trials: 1, Faces: 8, Bound: 64, Genus: -1, Workers: 1, WithTrace: true},
		{Seed: ^uint64(0), Start: lastTrial - 1, Trials: 2, Faces: 8, Bound: 64, Genus: 3, Workers: 1, WithTrace: true},
	} {
		got, _, err := runGPU(cfg, g)
		if err != nil {
			t.Fatal(err)
		}
		want := run(cfg)
		if !reflect.DeepEqual(got, want) {
			t.Fatalf("eight-plane GPU trace mismatch at range %+v", cfg)
		}
	}
	if err := d.Write(g.coeff, gpuBytes(inputs)); err != nil {
		t.Fatal(err)
	}
	g.limit = 0
	states, _, err = g.execute(0, 1, len(inputs)/32, 2)
	if err != nil {
		t.Fatal(err)
	}
	if states[0] != gpuOverflow {
		t.Fatal("work cap did not fall back to CPU")
	}
}
