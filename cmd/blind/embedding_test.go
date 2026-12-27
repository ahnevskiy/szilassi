package main

import (
	"math/bits"
	"testing"
)

// Regression for a success in the first random seven-plane run. No
// incidence data or coordinates are supplied, even in this test.
func TestRediscover(t *testing.T) {
	var s solver
	planes := draw(2026122717, 285, 7, 64)
	for _, genus := range []int{-1, 1, 2} {
		ok, models := s.solve(planes, genus)
		want := 1
		if genus == 2 {
			want = 0
		}
		if !ok || len(models) != want {
			t.Fatalf("g=%d: %v", genus, models)
		}
	}
}

// Two independent polygons share [0,1] and [4,7] along the x axis.
// Only one initially covers the gap. Reversing two slopes also fills
// the gap in the other, producing a forbidden extra contact.
func TestSectionWithTwoSharedEdges(t *testing.T) {
	var s solver
	planes := []plane{{0, 0, 1, 0}, {0, 1, 0, 0}, {10, 15, 6, 0}, {2, -1, 2, 2}, {1, 1, -2, 4}, {5, -10, -4, 35}}
	for _, overlap := range []bool{false, true} {
		if overlap {
			planes[3][2] *= -1
			planes[4][2] *= -1
		}
		if !s.prepare(planes) {
			t.Fatal("degenerate input")
		}
		for f, labels := range [][]string{{"012", "013", "034", "014", "015", "025"}, {"012", "013", "134", "014", "015", "125"}} {
			p := &polygon{size: len(labels)}
			for i, label := range labels {
				a, b, c := label[0]-'0', label[1]-'0', label[2]-'0'
				p.cycle[i] = uint8(bits.TrailingZeros64(s.through[a][b].mask & s.through[b][c].mask))
			}
			s.chosen[f] = p
		}
		x, left := s.section(0, 1)
		y, right := s.section(1, 0)
		if left != 119 || right != 119 || x != 127 || (x&y != left) != overlap {
			t.Fatalf("overlap=%v: full=%b/%b, required=%b/%b", overlap, x, y, left, right)
		}
	}
}

// Positive control after the blind run. Only the eight planes of the
// Röst–Vígh example are provided, no gluing, vertices or other hints.
// The production program never loads a fixture.
func TestRepeatedEdgesOnEightPlanes(t *testing.T) {
	planes := []plane{{3, -4, -2, 5}, {-3, 4, -2, 5}, {3, 4, 2, 5}, {-3, -4, 2, 5},
		{2, -5, 5, -3}, {-2, 5, 5, -3}, {2, 5, -5, -3}, {-2, -5, -5, -3}}
	var s solver
	ok, models := s.solve(planes, 3)
	if !ok {
		t.Fatal("degenerate arrangement")
	}
	for _, model := range models {
		arity := 0
		pairs := make(map[[2]string]int)
		for _, face := range model {
			if len(face) == 9 {
				arity++
			}
			for i, v := range face {
				w := face[(i+1)%len(face)]
				pairs[[2]string{min(v, w), max(v, w)}]++
			}
		}
		if arity == 8 && len(pairs) == 36 {
			for _, n := range pairs {
				if n != 2 {
					t.Fatal("edge not shared twice")
				}
			}
			return
		}
	}
	t.Fatal("missing eight-face embedding with multiple edges")
}
