package main

import (
	"math/bits"
	"testing"
)

func momentPlanes(n int) []plane {
	var planes []plane
	for i := int64(-3); len(planes) < n; i++ {
		planes = append(planes, plane{1, i, i * i, i * i * i})
	}
	return planes
}

func TestEveryLineOption(t *testing.T) {
	var a arrangement
	for n := 8; n >= 4; n-- {
		if !a.prepare(momentPlanes(n)) {
			t.Fatal(n)
		}
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				l := a.through[i][j]
				if bits.OnesCount64(l.mask) != n-2 {
					t.Fatal("missing line intersections")
				}
				for mask := 1; mask < (1 << (n - 2)); mask++ {
					if bits.OnesCount(uint(mask))%2 != 0 {
						continue
					}
					var want option
					for k, v := range l.byLabel[:n-2] {
						if mask&(1<<k) != 0 {
							want.ends |= 1 << v
						}
					}
					active := false
					for _, v := range l.ordered[:n-2] {
						if want.ends&(1<<v) != 0 {
							active = !active
						} else if active {
							want.inside |= 1 << v
						}
					}
					if want != l.options[mask] {
						t.Fatalf("n=%d line=%d,%d selection=%b", n, i, j, mask)
					}
				}
			}
		}
	}
}

func TestPositionAndReuse(t *testing.T) {
	var s solver
	cells := momentPlanes(4)
	for _, p := range [][]plane{
		{{1, 0, 0, 1}, {0, 1, 0, 2}, {1, 1, 0, 0}, {0, 0, 1, 3}},
		{{1, 0, 0, 1}, {0, 1, 0, 2}, {0, 0, 1, 3}, {1, 1, 1, 6}},
	} {
		if ok, _ := s.solve(p, -1); ok {
			t.Fatal("accepted a degenerate draw")
		}
		if ok, models := s.solve(cells, -1); !ok || len(models) != 1 {
			t.Fatal("expected one tetrahedron")
		}
		if ok, models := s.solve(cells, 1); !ok || len(models) != 0 {
			t.Fatal("unexpected handle")
		}
	}
}

func BenchmarkSynthetic7(b *testing.B) { benchSynthetic(b, 7) }
func BenchmarkSynthetic8(b *testing.B) { benchSynthetic(b, 8) }
func benchSynthetic(b *testing.B, n int) {
	var s solver
	p := momentPlanes(n)
	for range b.N {
		s.solve(p, -1)
	}
}
