package main

import (
	"bytes"
	"encoding/json"
	"slices"
	"testing"
)

func TestFaceCycles(t *testing.T) {
	directed := map[[2]int]int{}
	for f, cycle := range faceCycles() {
		seen := map[int]bool{}
		for i, v := range cycle {
			if seen[v] || !slices.Contains(triples[v][:], f) {
				t.Fatalf("face %d: invalid vertex %d in %v", f, v, cycle)
			}
			seen[v] = true
			directed[[2]int{v, cycle[(i+1)%6]}]++
		}
	}
	for i := range edge {
		for j := i + 1; j < len(edge); j++ {
			e := edge[i][j]
			if directed[e] != 1 || directed[[2]int{e[1], e[0]}] != 1 {
				t.Fatalf("faces %d and %d must traverse %v in opposite directions", i, j, e)
			}
		}
	}
}

func TestOfflineViewer(t *testing.T) {
	_, found := search(3)
	for _, m := range found {
		html, err := m.html()
		if err != nil {
			t.Fatal(err)
		}
		if bytes.Contains(html, []byte(`<script src=`)) {
			t.Fatal("external script in offline viewer")
		}
		_, rest, ok := bytes.Cut(html, []byte(`<script id="model" type="application/json">`))
		raw, _, closed := bytes.Cut(rest, []byte("</script>"))
		var data struct {
			Planes  planes
			Triples [14][3]int
			Faces   [7][6]int
		}
		if !ok || !closed || json.Unmarshal(raw, &data) != nil ||
			data.Planes != m.Planes || data.Triples != triples || data.Faces != faceCycles() {
			t.Fatal("wrong model in offline viewer")
		}
	}
}

func TestSearch(t *testing.T) {
	tried, found := search(3)
	if tried != 147 || len(found) != 2 {
		t.Fatalf("tried %d, found %d", tried, len(found))
	}
	for i, m := range found {
		if m.Planes != family(int64(2-i), -1, -3) {
			t.Fatalf("unexpected model %d: %v", i, m.Planes)
		}
		for n, v := range m.Points {
			for j, p := range m.Planes {
				if v[3] <= 0 || (p.side(v) == 0) != slices.Contains(triples[n][:], j) {
					t.Fatalf("wrong incidence at vertex %v, plane %d", triples[n], j)
				}
			}
		}
		if _, err := m.html(); err != nil {
			t.Fatal(err)
		}
	}
	// Planes 1 and 2 meet along the edge from 012 to 124.
	for n, want := range map[int]point{0: {1, 3, 0, 1}, 6: {0, 9, 6, 2}} {
		for k := 0; k < 3; k++ {
			if compare(found[0].Points[n], want, k) != 0 {
				t.Fatalf("wrong coordinates for %v", triples[n])
			}
		}
	}
}

func TestRejectInvalidModels(t *testing.T) {
	for _, tt := range []struct {
		name        string
		face        int
		replacement plane
	}{
		{"parallel adjacent faces", 1, plane{6, 0, -2, 6}},
		{"extra plane through vertex 012", 3, plane{-2, 2, -3, 4}},
		{"edge crosses shared edge", 2, plane{0, 1, -1, 6}},
		{"faces overlap beyond edge", 5, plane{0, 1, -1, 6}},
	} {
		t.Run(tt.name, func(t *testing.T) {
			p := family(2, -1, -3)
			p[tt.face] = tt.replacement
			if _, ok := p.realize(); ok {
				t.Fatal("invalid configuration accepted")
			}
		})
	}
}

// Only the z column varies, so each signed determinant is affine in a.
// Equal nonzero signs at the two ends exclude a zero anywhere in between.
// See docs/02-find-szilassi.md for why this keeps all cuts in order.
func TestDeformation(t *testing.T) {
	left, right := family(1, -1, -3), family(2, -1, -3)
	quartets := map[int]bool{}
	for _, v := range triples {
		i, j, k := v[0], v[1], v[2]
		u := cramer(left[i], left[j], left[k])
		w := cramer(right[i], right[j], right[k])
		if u[3]*w[3] <= 0 {
			t.Fatalf("vertex %v becomes singular", v)
		}
		for f := range left {
			if slices.Contains(v[:], f) {
				continue
			}
			if left[f].side(u)*right[f].side(w) <= 0 {
				t.Fatalf("vertex %v meets plane %d", v, f)
			}
			quartets[1<<i|1<<j|1<<k|1<<f] = true
		}
	}
	if len(quartets) != 35 {
		t.Fatalf("checked %d out of 35 plane quartets", len(quartets))
	}
}
