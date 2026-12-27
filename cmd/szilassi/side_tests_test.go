package main

import (
	"math/rand"
	"slices"
	"testing"
)

// Independently walk the cyclic boundary of each face and evaluate
// the four signs directly, as in the original classifier.
func classifyDirect(p planes, faces *[7]hexagon) (vertices, string) {
	var v vertices
	for n, t := range triples {
		v[n] = intersect(p[t[0]], p[t[1]], p[t[2]])
		if v[n][3] == 0 {
			return vertices{}, singular
		}
	}
	for n, t := range triples {
		for f, row := range p {
			if !slices.Contains(t[:], f) && row.side(v[n]) == 0 {
				return vertices{}, incidence
			}
		}
	}
	for _, h := range faces {
		for i, a := range h.vertex {
			for j := i + 2; j < len(h.vertex); j++ {
				if i == 0 && j == 5 {
					continue
				}
				b, c, d := h.vertex[i+1], h.vertex[j], h.vertex[(j+1)%6]
				u, w := p[h.other[i]], p[h.other[j]]
				if opposite(w.side(v[a]), w.side(v[b])) && opposite(u.side(v[c]), u.side(v[d])) {
					return vertices{}, crossed
				}
			}
		}
	}
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if !p.validPair(&v, i, j) {
				return vertices{}, contact
			}
		}
	}
	return v, success
}

func TestCachedSideSigns(t *testing.T) {
	faces := hexagons()
	seen := map[string]bool{}
	check := func(p planes, limits plane) {
		t.Helper()
		want, label := classifyDirect(p, &faces)
		got, status := p.classifyWithin(limits)
		if got != want || status != label {
			t.Fatalf("%v: cached %s %v, direct %s %v", p, status, got, label, want)
		}
		seen[status] = true
	}
	for a := int64(-5); a <= 5; a++ {
		for b := int64(-5); b <= 5; b++ {
			for c := int64(-5); c <= 5; c++ {
				check(family(a, b, c), legacyPlaneLimits)
			}
		}
	}
	rng := rand.New(rand.NewSource(27))
	for _, limits := range []plane{legacyPlaneLimits, {384, 384, 3840, 24576}, {1536, 1536, 32768, 393216}} {
		// Arbitrary rows also exercise self-crossings in the base face.
		for range 2000 {
			var p planes
			for f := range p {
				for k, bound := range limits {
					p[f][k] = rng.Int63n(2*bound+1) - bound
				}
			}
			check(p, limits)
		}
	}
	for _, status := range []string{singular, incidence, crossed, contact, success} {
		if !seen[status] {
			t.Fatalf("missing test case for %s", status)
		}
	}
}
