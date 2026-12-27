package main

import (
	"encoding/json"
	"math"
	"math/big"
	"math/rand"
	"os"
	"path/filepath"
	"reflect"
	"slices"
	"testing"
)

func loadExperiment[T any](t *testing.T, name string) T {
	t.Helper()
	raw, err := os.ReadFile(filepath.Join("..", "..", "experiments", "generator", name+".json"))
	if err != nil {
		t.Fatal(err)
	}
	var data T
	if err := json.Unmarshal(raw, &data); err != nil {
		t.Fatal(err)
	}
	return data
}

func TestExperimentReplay(t *testing.T) {
	for _, test := range []struct {
		prefix string
		seed   int64
		n      int
		want   [3]int
	}{{"pilot-", 42, 1000, [3]int{9, 1, 0}}, {"", 20261227, 100000, [3]int{1142, 266, 1}}} {
		stored := loadExperiment[experimentReport](t, test.prefix+"summary")
		if stored.Seed != test.seed || stored.Attempts != test.n || len(stored.Stats) != 3 {
			t.Fatal(stored)
		}
		var all []sample
		for i, name := range []string{"A", "B", "C"} {
			got, hits := runSeries(name, test.n, test.seed)
			exp := stored.Stats[i]
			if len(hits) != test.want[i] || got.First != exp.First || !reflect.DeepEqual(got.Counts, exp.Counts) ||
				!reflect.DeepEqual(got.All, exp.All) || !reflect.DeepEqual(got.Conditional, exp.Conditional) {
				t.Fatalf("%s%s: %v vs %v", test.prefix, name, got, exp)
			}
			all = append(all, hits...)
		}
		if !slices.Equal(all, loadExperiment[[]sample](t, test.prefix+"solutions")) {
			t.Fatal("solutions changed")
		}
	}
}

func TestSamplingAndBounds(t *testing.T) {
	for _, a := range []int64{1, 2} {
		p := knownBase.lift(slopes{a, -3, -9, a, -3, -9})
		if signature(p) != signature(family(a, -1, -3)) {
			t.Fatal("changed signs")
		}
		v, _ := p.realize()
		want, _ := family(a, -1, -3).realize()
		for i := range v {
			for j := 0; j < 3; j++ {
				if compare(v[i], want[i], j) != 0 {
					t.Fatal("changed reference")
				}
			}
		}
	}
	var rng [3]*rand.Rand
	for i := range rng {
		rng[i] = rand.New(rand.NewSource(42))
	}
	for i := 1; i <= 200; i++ {
		a, _ := candidate("A", i, rng[0])
		b, _ := candidate("B", i, rng[1])
		c, status := candidate("C", i, rng[2])
		if !slices.Equal(a.Tilts[:3], a.Tilts[3:]) || !slices.Equal(a.Tilts[:3], b.Tilts[:3]) ||
			b.Tilts != c.Tilts || b.ContourSeed != c.ContourSeed {
			t.Fatal("unpaired draws")
		}
		if status == noContour {
			continue
		}
		var area int64
		for j, q := range c.Contour {
			prev := c.Contour[(j+5)%6]
			area += prev[0]*q[1] - prev[1]*q[0]
			for _, r := range [][2]int64{prev, q} {
				if c.Planes[j+1].side(point{r[0], r[1], 0, 1}) != 0 {
					t.Fatal("wrong hinge")
				}
			}
		}
		if area <= 0 {
			t.Fatal("clockwise contour")
		}
	}
	p := planes{{96, 96, 192, 1536}}
	if err := p.checkBounds(); err != nil {
		t.Fatal(err)
	}
	p[0][3]++
	if p.checkBounds() == nil {
		t.Fatal("outside proved range")
	}
	if !opposite(math.MaxInt64, math.MinInt64) || opposite(1<<45, 1<<44) || opposite(-1, 0) {
		t.Fatal("unsafe sign comparison")
	}
}

func TestSturm(t *testing.T) {
	for _, tc := range []struct {
		p  []int64
		ok bool
	}{
		{[]int64{0}, false}, {[]int64{9}, true}, {[]int64{0, 1}, false},
		{[]int64{1, -1}, false}, {[]int64{-1, 2}, false},
		{[]int64{1, -4, 4}, false}, // double root at 1/2
		{[]int64{1, -5, 5}, false}, // positive ends, two interior roots
		{[]int64{1, -4, 6, -4, 1}, false}, {[]int64{2, -4, 6, -4, 1}, true},
		{[]int64{1, 0, 1}, true}, {[]int64{4, -4, 1}, true},
	} {
		if rootFree(tc.p) != tc.ok {
			t.Errorf("polynomial %v", tc.p)
		}
	}
}

func TestAtlasAndBridge(t *testing.T) {
	samples := loadExperiment[[]sample](t, "solutions")
	graph, err := makeAtlas(samples)
	if err != nil {
		t.Fatal(err)
	}
	if !reflect.DeepEqual(graph, loadExperiment[pathAtlas](t, "atlas")) {
		t.Fatal("atlas changed")
	}
	if graph.Automorphisms != 42 || len(graph.Edges) != 1409 || len(graph.Nodes) != 1412 || len(graph.Rejected) != 0 {
		t.Fatal("atlas size")
	}
	classes := map[int]map[string]bool{}
	for _, node := range graph.Nodes[3:] {
		want := 1
		if node.ID[0] == 'A' {
			want = 2
		}
		if node.Symmetry != want {
			t.Fatalf("symmetry of %s", node.ID)
		}
		if classes[node.Shape] == nil {
			classes[node.Shape] = map[string]bool{}
		}
		classes[node.Shape][node.Hand] = true
	}
	mirrored := 0
	for _, hands := range classes {
		if len(hands) == 2 {
			mirrored++
		}
	}
	if len(classes) != 357 || mirrored != 90 {
		t.Fatal("similarity classes")
	}
	// Independent polynomial check at m.n+1 distinct integer arguments.
	for _, e := range graph.Edges {
		if e.Method != "sturm" {
			continue
		}
		p, q := graph.Controls[e.From], graph.Controls[e.To]
		for i, m := range minors {
			for x := int64(0); x <= int64(m.n); x++ {
				r := p
				for f := range r {
					for j := range r[f] {
						r[f][j] += x * (q[f][j] - p[f][j])
					}
				}
				var value int64
				for j := len(e.Polynomials[i]) - 1; j >= 0; j-- {
					value = value*x + e.Polynomials[i][j]
				}
				if m.det(r) != value {
					t.Fatal("bad power coefficient", m.label())
				}
			}
		}
	}
	last := samples[len(samples)-1]
	if last.Series != "C" || last.Index != 65952 {
		t.Fatal("wrong random contour")
	}
	proof, err := bridge(last.Planes)
	if err != nil {
		t.Fatal(err)
	}
	// Compare serialized values. Equivalent big.Rats may differ in internal storage.
	got, err := json.Marshal(proof)
	if err != nil {
		t.Fatal(err)
	}
	want, err := json.Marshal(loadExperiment[transition](t, "bridge"))
	if err != nil || !slices.Equal(got, want) {
		t.Fatal("bridge changed")
	}
	if len(proof.Coefficients) != 49 || proof.Volumes[0].Cmp(big.NewRat(-1728, 1)) != 0 ||
		proof.Volumes[1].Cmp(big.NewRat(-25785217815, 1318538)) != 0 {
		t.Fatal("incorrect anchors")
	}
	for _, m := range minors {
		values := proof.Coefficients[m.label()]
		if len(values) != m.n+1 {
			t.Fatal("incomplete certificate")
		}
		// At t=k/(k+1), multiply the identity through by (k+1)^degree.
		for k := int64(0); k <= int64(m.n); k++ {
			var matrix [4]rationalRow
			r := big.NewRat(k, 1)
			for i, f := range m.rows[:m.n] {
				for j := 0; j < m.n; j++ {
					x := new(big.Rat).Mul(proof.Rows[1][f][j], r)
					matrix[i][j] = x.Add(x, proof.Rows[0][f][j])
				}
			}
			d := rationalDet(matrix[:m.n])
			if m.n == 4 {
				d.Neg(d)
			}
			got := new(big.Rat)
			for i := m.n; i >= 0; i-- {
				got.Mul(got, r)
				got.Add(got, values[i])
			}
			if d.Cmp(got) != 0 || d.Sign() == 0 {
				t.Fatal("bad mixed coefficient", m.label())
			}
		}
	}
}
