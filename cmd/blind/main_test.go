package main

import (
	"bytes"
	"encoding/json"
	"errors"
	"io"
	"os"
	"path/filepath"
	"slices"
	"strings"
	"testing"
)

func TestBlindCLIDraw(t *testing.T) {
	// Independent vectors from experiments.blind.verify, including a
	// counter wrap and a rejected zero word before the first coefficient.
	first := []plane{{-1, -7, 5, 0}, {-4, 7, 0, 7}, {3, 2, -4, -4}, {8, -7, -1, -2}}
	for _, v := range []struct {
		seed, trial uint64
		bound       int
		want        []plane
	}{
		{0, 1, 8, first},
		{0x61c8864680b583eb, 1, 8, first},
		{^uint64(0), 1234567, 8, []plane{{7, -5, -1, -4}, {6, 8, 6, -5}, {-1, -5, 5, 6}, {-7, 3, 6, -6}}},
		{0, lastTrial, 128, []plane{{-87, -10, 85, 0}, {-99, 17, 97, -12}, {92, -98, -72, -8}, {22, -34, -55, -124}}},
	} {
		if got := draw(v.seed, v.trial, 4, v.bound); !slices.Equal(got, v.want) {
			t.Fatalf("seed=%d trial=%d: %v", v.seed, v.trial, got)
		}
	}
}

func tetraCLI(t *testing.T, args ...string) ([]byte, report) {
	t.Helper()
	var stdout, stderr bytes.Buffer
	if err := command(append([]string{"-faces=4", "-trials=1", "-bound=8"}, args...), &stdout, &stderr); err != nil {
		t.Fatal(err)
	}
	var r report
	if err := json.Unmarshal(stdout.Bytes(), &r); err != nil {
		t.Fatal(err)
	}
	if r.Algorithm != "blind-planes-v1" || r.Faces != 4 || r.Hits == nil || len(r.Counts) != 3 ||
		!strings.Contains(stderr.String(), "elapsed=") || !strings.Contains(stderr.String(), "found=") {
		t.Fatalf("invalid CLI output: %s %s", stdout.String(), stderr.String())
	}
	return stdout.Bytes(), r
}

func TestBlindCLIWorkers(t *testing.T) {
	args := []string{"-trace", "-bound=3", "-trials=23", "-workers=1"}
	raw, r := tetraCLI(t, args...)
	parallel, _ := tetraCLI(t, append(args, "-workers=5")...)
	if !bytes.Equal(raw, parallel) {
		t.Fatal("worker count changed the JSON")
	}
	if len(r.Trace) != 23 || len(r.Hits) == 0 || r.Counts["degenerate"] == 0 ||
		r.Counts["found"] != uint64(len(r.Hits)) || r.Counts["found"]+r.Counts["degenerate"] != 23 {
		t.Fatalf("unexpected trials: %v", r.Counts)
	}
	next := 0
	for i, row := range r.Trace {
		trial := uint64(i + 1)
		if row.Trial != trial || !slices.Equal(row.Planes, draw(0, trial, 4, 3)) {
			t.Fatalf("bad trace for trial %d", trial)
		}
		if row.Outcome == "degenerate" {
			continue
		}
		if row.Outcome != "found" || next >= len(r.Hits) || r.Hits[next].Trial != trial ||
			!slices.Equal(row.Planes, r.Hits[next].Planes) || len(r.Hits[next].Faces) != 4 {
			t.Fatalf("inconsistent hit for trial %d", trial)
		}
		next++
	}
	if next != len(r.Hits) {
		t.Fatal("unaccounted hits")
	}
}

func TestBlindCLIBoundaries(t *testing.T) {
	raw, r := tetraCLI(t, "-workers=3", "-genus=1")
	if len(r.Hits) != 0 || r.Counts["empty"] != 1 || bytes.Contains(raw, []byte(`"trace"`)) {
		t.Fatalf("expected an empty result without a trace: %s", raw)
	}
	_, r = tetraCLI(t, "-start=281474976710656", "-trace", "-seed=18446744073709551615", "-bound=128")
	if len(r.Trace) != 1 || r.Trace[0].Trial != lastTrial || r.Seed != ^uint64(0) {
		t.Fatal("last trial or seed truncated")
	}
	for _, bad := range []string{"-start=0", "-trials=0", "-trials=18446744073709551615", "-workers=0",
		"-genus=-2", "-bound=0", "-bound=129", "-faces=3", "-faces=9", "extra"} {
		if command([]string{"-faces=4", "-start=281474976710656", "-trials=1", bad}, io.Discard, io.Discard) == nil {
			t.Errorf("accepted %s", bad)
		}
	}
}

func TestBlindCLIOutput(t *testing.T) {
	path := filepath.Join(t.TempDir(), "control.json")
	args := []string{"-faces=4", "-trials=1", "-bound=8", "-out", path}
	var stdout bytes.Buffer
	if err := command(args, &stdout, io.Discard); err != nil || stdout.Len() != 0 {
		t.Fatalf("file output: %v, stdout=%s", err, stdout.String())
	}
	if err := command(args, io.Discard, io.Discard); !errors.Is(err, os.ErrExist) {
		t.Fatalf("expected existing file error, got %v", err)
	}
	if err := save(path, report{}); !errors.Is(err, os.ErrExist) {
		t.Fatalf("publish should not overwrite a racing file: %v", err)
	}
	got, err := os.ReadFile(path)
	want, _ := tetraCLI(t)
	if err != nil || !bytes.Equal(got, want) {
		t.Fatalf("file differs from stdout: %v", err)
	}
}
