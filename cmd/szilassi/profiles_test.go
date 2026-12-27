package main

import (
	"encoding/json"
	"maps"
	"os"
	"path/filepath"
	"reflect"
	"slices"
	"testing"
)

func TestHistoricalSearchMatchesArchive(t *testing.T) {
	archive := loadExperiment[experimentReport](t, "summary")
	p, err := newProfile("historical", archive.Seed)
	if err != nil {
		t.Fatal(err)
	}
	got := p.batch(archive.Attempts, 4)
	want := archive.Stats[2]
	if p.Grid != 17 || p.Levels != 25 || p.Step != "1" || p.limits != legacyPlaneLimits || !maps.Equal(got.Counts, want.Counts) {
		t.Fatalf("historical profile changed: %+v, %v", p, got.Counts)
	}
	var expected []sample
	for _, s := range loadExperiment[[]sample](t, "solutions") {
		if s.Series == "C" {
			expected = append(expected, s)
		}
	}
	if len(expected) == 0 || !slices.Equal(got.Solutions, expected) {
		t.Fatal("historical samples changed")
	}
	s, status := p.replay(want.First)
	if status != success || p.export(s) != expected[0] {
		t.Fatal("historical trial changed")
	}
}

func TestCounterProfiles(t *testing.T) {
	for _, tc := range []struct {
		name         string
		grid, levels int
		step         string
		num, den     int64
		first        int
		counts       []int
	}{
		{"standard", 65, 121, "1/5", 1, 5, 3493, []int{48922, 24, 1020, 50008, 23, 3}},
		{"high", 257, 257, "3/32", 3, 32, 384356, []int{48934, 1, 111, 50912, 42, 0}},
	} {
		t.Run(tc.name, func(t *testing.T) {
			p, err := newProfile(tc.name, 0)
			if err != nil {
				t.Fatal(err)
			}
			if p.Grid != tc.grid || p.Levels != tc.levels || p.Step != tc.step || p.Random != "counter-v1" {
				t.Fatalf("profile changed: %+v", p)
			}
			got := p.batch(100000, 4)
			for i, key := range outcomes {
				if got.Counts[key] != tc.counts[i] {
					t.Fatalf("unexpected %s count: %v", key, got.Counts)
				}
			}
			// Compare the single-trial path with a parallel search and check
			// the public equations at the requested physical tilt step.
			s, status := p.replay(tc.first)
			if status != success {
				t.Fatalf("C:%d: %s", tc.first, status)
			}
			out := p.export(s)
			if tc.first <= got.Attempts && got.Solutions[0] != out {
				t.Fatal("replay changed")
			}
			for i, q := range out.Contour {
				prev := out.Contour[(i+5)%6]
				a, b := q[1]-prev[1], prev[0]-q[0]
				z := tc.num * out.Tilts[i] * max(a, -a, b, -b)
				d := 6 * tc.den
				want := plane{d * a, d * b, z, d * (a*q[0] + b*q[1])}
				if out.Planes[i+1] != want {
					t.Fatalf("plane %d: %v != %v", i+1, out.Planes[i+1], want)
				}
			}
			alt, err := newProfile(tc.name, -25)
			if err != nil {
				t.Fatal(err)
			}
			other, _ := alt.replay(tc.first)
			if s.Tilts == other.Tilts {
				t.Fatal("seed ignored")
			}
		})
	}
}

func TestProfileWorkersAndOutput(t *testing.T) {
	for _, name := range []string{"standard", "high", "historical"} {
		p, err := newProfile(name, 0)
		if err != nil {
			t.Fatal(err)
		}
		// Incomplete final block, plus multiple full ones.
		const n = 4099
		a, b := p.batch(n, 1), p.batch(n, 4)
		if !reflect.DeepEqual(a.searchResults, b.searchResults) {
			t.Fatalf("%s depends on worker count", name)
		}
		if name == "standard" && (len(a.Solutions) != 1 || a.Solutions[0].Index != 3493) {
			t.Fatal("unexpected standard results")
		}
	}
	dir := t.TempDir()
	if err := runRandomSearch(dir, "high", 1, 123, 0, "", searchOptions{backend: "cpu"}); err != nil {
		t.Fatal(err)
	}
	b, err := os.ReadFile(filepath.Join(dir, "search-high-123-1.json"))
	if err != nil {
		t.Fatal(err)
	}
	var r searchReport
	if err := json.Unmarshal(b, &r); err != nil {
		t.Fatal(err)
	}
	if r.Name != "high" || r.Seed != 123 || r.Attempts != 1 || len(r.Counts) != len(outcomes) || r.Solutions == nil || len(r.Solutions) != 0 {
		t.Fatalf("incomplete empty report: %s", b)
	}
}

func TestSearchInvalidOptions(t *testing.T) {
	dir := t.TempDir()
	for _, tc := range []struct {
		name       string
		n, workers int
		trial      string
	}{
		{"other", 1, 1, ""}, {"standard", 0, 1, ""}, {"historical", 1, -1, ""},
		{"high", 1, 0, "A:1"}, {"high", 1, 0, "C:0"}, {"standard", 1, 0, "C:4294967297"},
	} {
		if err := runRandomSearch(dir, tc.name, tc.n, 0, tc.workers, tc.trial, searchOptions{backend: "cpu"}); err == nil {
			t.Fatalf("accepted %+v", tc)
		}
	}
	files, err := os.ReadDir(dir)
	if err != nil || len(files) != 0 {
		t.Fatalf("invalid input wrote files: %v, %v", files, err)
	}
}
