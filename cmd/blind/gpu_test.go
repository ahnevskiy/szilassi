package main

import (
	"bytes"
	"errors"
	"fmt"
	"io"
	"reflect"
	"slices"
	"strings"
	"testing"
)

// Exercise the host contract on machines without OpenCL.
type simulatedFilter func(uint64, uint64, int, bool) ([]uint32, []int32, error)

func (f simulatedFilter) dispatch(seed, start uint64, n int, trace bool) ([]uint32, []int32, error) {
	return f(seed, start, n, trace)
}

func TestGPUHostBatches(t *testing.T) {
	c := config{Seed: 17, Start: lastTrial - gpuBatchSize - 2, Trials: gpuBatchSize + 3,
		Faces: 7, Bound: 64, Workers: 5, Genus: -1, WithTrace: true}
	// Transplant an actual hit from a different seed. Every status, even a
	// rejected trial, must expose the coefficients the device sent us.
	hitPlanes := draw(2026122717, 285, 7, 64)
	firstHit := c.Start + gpuBatchSize - 1
	calls := 0
	fake := simulatedFilter(func(seed, start uint64, n int, trace bool) ([]uint32, []int32, error) {
		if calls > 1 || start != c.Start+uint64(calls*gpuBatchSize) ||
			n != []int{gpuBatchSize, 3}[calls] || seed != c.Seed || !trace {
			t.Fatalf("unexpected dispatch %d: seed=%d start=%d n=%d trace=%t", calls, seed, start, n, trace)
		}
		calls++
		states := make([]uint32, n)
		coeff := make([]int32, n*28)
		for i := range states {
			trial := start + uint64(i)
			if trial >= firstHit && trial < firstHit+3 {
				states[i] = gpuCandidate + uint32(trial-firstHit)
				for f, p := range hitPlanes {
					for j, v := range p {
						coeff[28*i+4*f+j] = int32(v)
					}
				}
			} else {
				states[i] = gpuEmpty
				if trial == lastTrial {
					states[i] = gpuDegenerate
				}
				coeff[28*i] = int32(trial%123) - 60
				coeff[28*i+27] = -51
			}
		}
		return states, coeff, nil
	})
	got, stats, err := runGPU(c, fake)
	if err != nil || calls != 2 || len(got.Trace) != int(c.Trials) || len(got.Hits) != 3 ||
		got.Counts["found"] != 3 || got.Counts["degenerate"] != 1 || got.Counts["empty"] != c.Trials-4 ||
		stats.counts != [5]uint64{1, c.Trials - 4, 1, 1, 1} {
		t.Fatalf("calls=%d rows=%d hits=%d counts=%v stats=%+v err=%v",
			calls, len(got.Trace), len(got.Hits), got.Counts, stats, err)
	}
	for i, row := range got.Trace {
		trial := c.Start + uint64(i)
		if row.Trial != trial || len(row.Planes) != 7 {
			t.Fatalf("wrong row for trial %d: %+v", trial, row)
		}
		if trial >= firstHit && trial < firstHit+3 {
			h := got.Hits[trial-firstHit]
			if h.Trial != trial || row.Outcome != "found" ||
				!slices.Equal(row.Planes, hitPlanes) || !slices.Equal(h.Planes, hitPlanes) {
				t.Fatalf("wrong replay for trial %d: %+v", trial, row)
			}
		} else {
			want := "empty"
			if trial == lastTrial {
				want = "degenerate"
			}
			if row.Outcome != want || row.Planes[0][0] != int64(trial%123)-60 || row.Planes[6][3] != -51 {
				t.Fatalf("wrong rejection for trial %d: %+v", trial, row)
			}
		}
	}
}

func TestGPUHostUntracedReplay(t *testing.T) {
	c := config{Seed: 2026122717, Start: 283, Trials: 45, Faces: 7, Bound: 64, Workers: 3, Genus: -1}
	want := run(c)
	if len(want.Hits) == 0 || want.Counts["degenerate"] == 0 {
		t.Fatal("missing controls for replays")
	}
	for _, state := range []uint32{gpuCandidate, gpuUnknown, gpuOverflow} {
		fake := simulatedFilter(func(_, _ uint64, n int, trace bool) ([]uint32, []int32, error) {
			if trace {
				t.Fatal("unexpected trace request")
			}
			states := make([]uint32, n)
			for i := range states {
				states[i] = state
			}
			return states, nil, nil
		})
		got, stats, err := runGPU(c, fake)
		if err != nil || stats.counts[state] != c.Trials || !reflect.DeepEqual(got, want) {
			t.Fatalf("host replay differs for GPU status %d, err=%v", state, err)
		}
	}
}

func TestGPUHostErrors(t *testing.T) {
	deviceErr := errors.New("device failed")
	for _, tc := range []struct {
		name   string
		trace  bool
		states []uint32
		coeff  []int32
		err    error
		trial  uint64
	}{
		{"short states", false, []uint32{0}, nil, nil, 90},
		{"unknown status", false, []uint32{1, gpuOverflow + 1}, nil, nil, 91},
		{"missing trace", true, []uint32{0, 1}, nil, nil, 90},
		{"truncated trace", true, []uint32{0, 1}, make([]int32, 63), nil, 90},
		{"unsolicited trace", false, []uint32{0, 1}, make([]int32, 64), nil, 90},
		{"device error", false, nil, nil, deviceErr, 90},
	} {
		t.Run(tc.name, func(t *testing.T) {
			c := config{Start: 90, Trials: 2, Workers: 2, Faces: 8, Bound: 64, Genus: -1, WithTrace: tc.trace}
			fake := simulatedFilter(func(uint64, uint64, int, bool) ([]uint32, []int32, error) {
				return tc.states, tc.coeff, tc.err
			})
			got, _, err := runGPU(c, fake)
			if err == nil || !strings.Contains(err.Error(), fmt.Sprint(tc.trial)) ||
				(tc.err != nil && !errors.Is(err, tc.err)) || !reflect.DeepEqual(got, report{}) {
				t.Fatalf("unexpected report or error: %+v, %v", got, err)
			}
		})
	}
}

func TestBlindBackendOptions(t *testing.T) {
	plain, _ := tetraCLI(t)
	cpu, _ := tetraCLI(t, "-backend=cpu")
	if !bytes.Equal(plain, cpu) {
		t.Fatal("default backend changed the report")
	}
	for _, tc := range []struct{ args, want string }{
		{"-backend=bogus", "unknown backend"},
		{"-unknown", "flag provided but not defined"},
		{"-backend=gpu -faces=6", "GPU requires"},
		{"-backend=gpu -faces=7 -bound=63", "GPU requires"},
		{"-backend=gpu -faces=8 -bound=128", "GPU requires"},
		{"-stream -out=", "-stream"},
		{"-stream -start=1", "-stream"},
		{"-stream -trials=1000", "-stream"},
	} {
		var stdout bytes.Buffer
		err := commandIO(strings.Fields(tc.args), strings.NewReader(""), &stdout, io.Discard)
		if err == nil || !strings.Contains(err.Error(), tc.want) || stdout.Len() != 0 {
			t.Errorf("args %s: err=%v stdout=%s", tc.args, err, stdout.String())
		}
	}
}

func TestBlindStream(t *testing.T) {
	var got, want, stderr bytes.Buffer
	args := []string{"-backend=cpu", "-seed=2026122717", "-trace", "-workers=2"}
	var input strings.Builder
	for _, r := range [][2]uint64{{284, 3}, {lastTrial, 1}, {284, 3}} {
		fmt.Fprintf(&input, "{\"trials\":%d,\"start\":%d}\r\n", r[1], r[0])
		standalone := append(args, fmt.Sprintf("-start=%d", r[0]), fmt.Sprintf("-trials=%d", r[1]))
		if err := command(standalone, &want, io.Discard); err != nil {
			t.Fatal(err)
		}
	}
	err := commandIO(append(args, "-stream"), strings.NewReader(input.String()), &got, &stderr)
	if err != nil || !bytes.Equal(got.Bytes(), want.Bytes()) || strings.Count(stderr.String(), "elapsed=") != 3 {
		t.Fatalf("stream output differs from standalone commands: %v, %s", err, stderr.String())
	}
}

func TestBlindStreamErrors(t *testing.T) {
	const ok = `{"start":1,"trials":1}`
	for _, bad := range []string{
		"", "{", "null", "[]", "{}", `{"start":1}`, `{"start":0,"trials":1}`,
		`{"start":1,"trials":0}`, `{"start":1,"trials":-1}`, `{"start":1,"trials":1,"seed":5}`,
		`{"start":1,"start":2,"trials":1}`, `{"Start":1,"trials":1}`, `{"start":1,"trials":null}`,
		`{"start":281474976710656,"trials":2}`, ok + ok, ok + " junk",
	} {
		input := strings.NewReader(ok + "\n" + bad + "\n" + ok + "\n")
		var stdout bytes.Buffer
		err := commandIO([]string{"-stream", "-faces=4"}, input, &stdout, io.Discard)
		if err == nil || !strings.Contains(err.Error(), "range 2") || bytes.Count(stdout.Bytes(), []byte("\n")) != 1 {
			t.Fatalf("bad input %q did not stop at second range, err=%v stdout=%s", bad, err, stdout.String())
		}
	}
	stop := errors.New("range failed")
	calls := 0
	err := streamRanges(strings.NewReader(ok+"\n"+ok), config{}, func(config) error {
		calls++
		return stop
	})
	if !errors.Is(err, stop) || calls != 1 {
		t.Fatalf("did not propagate first range failure, err=%v calls=%d", err, calls)
	}
	if err := streamRanges(strings.NewReader(strings.Repeat("x", 100000)), config{}, nil); err == nil {
		t.Fatal("input scanner error not propagated")
	}
}
