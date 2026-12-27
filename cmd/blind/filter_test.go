package main

import (
	"reflect"
	"testing"
)

func compareSolvers(t *testing.T, fast, full *solver, planes []plane, genus int) {
	t.Helper()
	ok, got := fast.solve(planes, genus)
	valid := full.prepare(planes)
	var want []map[string][]string
	if valid {
		_, want = full.solvePrepared(genus)
	}
	if ok != valid || !reflect.DeepEqual(got, want) {
		t.Fatalf("planes=%v genus=%d: got (%v, %v), want (%v, %v)", planes, genus, ok, got, valid, want)
	}
}

func TestSevenAgainstFullSearch(t *testing.T) {
	var fast, full solver
	for _, b := range []int{2, 64, 128} {
		for i := uint64(1); i <= 350; i++ {
			compareSolvers(t, &fast, &full, draw(2026122717, i, 7, b), -1)
		}
	}
	// Reuse a warm cache under permutations, sign reversals and different
	// genus filters, including a known hit. No template enters the search.
	p := draw(2026122717, 285, 7, 64)
	for i := 0; i < 21; i++ {
		p[0], p[1+i%6] = p[1+i%6], p[0]
		for j := range p[i%7] {
			p[i%7][j] = -p[i%7][j]
		}
		compareSolvers(t, &fast, &full, p, i%4-1)
	}
}

func TestCellsAgainstFullSearch(t *testing.T) {
	var fast, full solver
	for i := uint64(1); i <= 8; i++ {
		compareSolvers(t, &fast, &full, draw(2026122718, i, 8, 64), -1)
	}
	// Two different arrangements of a surface with repeated edges.
	// The second is taken from the Mizhaev model scaled down by 18.
	for _, p := range [][]plane{
		{{3, -4, -2, 5}, {-3, 4, -2, 5}, {3, 4, 2, 5}, {-3, -4, 2, 5},
			{2, -5, 5, -3}, {-2, 5, 5, -3}, {2, 5, -5, -3}, {-2, -5, -5, -3}},
		{{-21, -3, 10, 80}, {21, 3, 10, 80}, {3, 0, 1, 13}, {-3, 0, 1, 13},
			{0, 3, -1, 13}, {0, -3, -1, 13}, {-3, 21, -10, 80}, {3, -21, -10, 80}},
	} {
		for i := 0; i < 3; i++ {
			compareSolvers(t, &fast, &full, p, -1)
			if len(full.solutions) == 0 {
				t.Fatal("missing eight-plane positive control")
			}
			p[i], p[7-i] = p[7-i], p[i]
			for j := range p[i] {
				p[i][j] = -p[i][j]
			}
		}
	}
}
