package main

import (
	"slices"
	"testing"
)

// Compare all 98 incidences, allowing one reversal per plane. A column's
// six zeros identify the plane uniquely, so column order is immaterial.
func samePlaneSides(s, ref *planeSides, perm permutation) bool {
	for f, face := range hexagons() {
		first := triples[perm[face.vertex[0]]]
		found := false
		for _, g := range first {
			sign, consistent := 0, true
			for i, j := range perm {
				a, b := ref[i][f], s[j][g]
				if (a == 0) != (b == 0) || a*b != 0 && sign != 0 && a*b != sign {
					consistent = false
					break
				}
				if a != 0 {
					sign = a * b
				}
			}
			if consistent {
				found = true
				break
			}
		}
		if !found {
			return false
		}
	}
	return true
}

// The metric bound in docs/13-curvature-gap.md uses the signs at the
// reference labelling. Counting convex corners alone would not justify it.
func TestCurvatureCanonicalSides(t *testing.T) {
	p := family(2, -1, -3)
	v, ok := p.realize()
	if !ok {
		t.Fatal("reference")
	}
	var reference planeSides
	for i, tri := range triples {
		for f := range p {
			n := p[f].side(v[i])
			if (n == 0) != slices.Contains(tri[:], f) {
				t.Fatal("extra incidence", tri, f)
			}
			if n < 0 {
				reference[i][f] = -1
			} else if n > 0 {
				reference[i][f] = 1
			}
		}
	}
	group, faces := automorphisms(), hexagons()
	if len(group) != 42 {
		t.Fatal("unexpected group size", len(group))
	}
	cases := 0
	enumerateBrackets(t, func(q *bracketSigns) {
		enumerateSimple(&faces, q, func(s *planeSides) {
			reflex := 0
			for _, h := range faces {
				n, _ := h.turns(s)
				reflex += n
			}
			if reflex > 10 {
				return
			}
			cases++
			matches := 0
			for _, perm := range group {
				if samePlaneSides(s, &reference, perm) {
					matches++
				}
			}
			if matches != 2 {
				t.Fatalf("case %d: %d canonical labellings, want 2", cases, matches)
			}
		})
	})
	if cases != 21 {
		t.Fatal("unexpected number of tables", cases)
	}
	t.Logf("%d tables, %d relabellings each, 2 matches per table", cases, len(group))
}
