package main

import (
	"encoding/binary"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"reflect"
	"slices"
	"strconv"
	"strings"
	"testing"
)

// Exercise the host verifier on CPU-only machines too. Preserve the first
// mismatch across independent ranges, even for an attempt with no solution.
func TestGPUTrace(t *testing.T) {
	p, _ := newProfile("standard", 0)
	const n = 4099
	g := gpuSearch{p: p, traceData: make([]byte, n*gpuTraceBytes)}
	var b gpuBlock
	for i := range n {
		s, status := p.replay(i + 1)
		code := min(slices.Index(outcomes, status), gpuKept)
		b.hist[code]++
		if code == gpuKept {
			b.ids = append(b.ids, uint32(i))
		}
		row := g.traceData[i*gpuTraceBytes:]
		put := func(j int, v int64) { binary.LittleEndian.PutUint16(row[2*j:], uint16(v)) }
		put(0, int64(code))
		for j, k := range s.Tilts {
			put(j+1, k)
			put(7+2*j, s.Contour[j][0])
			put(8+2*j, s.Contour[j][1])
		}
	}
	if err := g.verifyBlock(0, n, b, 4); err != nil {
		t.Fatal(err)
	}
	bad := b
	bad.ids = nil
	if err := g.verifyBlock(0, n, bad, 4); err == nil {
		t.Fatal("missing candidate")
	}
	bad = b
	bad.hist[0]++
	bad.hist[3]--
	if err := g.verifyBlock(0, n, bad, 4); err == nil {
		t.Fatal("wrong counts")
	}
	for _, field := range []int{0, 1, 7} {
		for _, id := range []int{3002, 2} {
			g.traceData[id*gpuTraceBytes+2*field] ^= 1
		}
		if err := g.verifyBlock(0, n, b, 4); err == nil || !strings.Contains(err.Error(), "C:3,") {
			t.Fatalf("wrong first mismatch: %v", err)
		}
		for _, id := range []int{3002, 2} {
			g.traceData[id*gpuTraceBytes+2*field] ^= 1
		}
	}
	var r searchReport
	r.Counts = make(map[string]int)
	if err := g.finishBlock(b, 4, &r); err != nil {
		t.Fatal(err)
	}
	want := p.batch(n, 1)
	if !slices.Equal(r.Solutions, want.Solutions) {
		t.Fatal("different models")
	}
	for _, key := range outcomes {
		if r.Counts[key] != want.Counts[key] {
			t.Fatal("wrong count", key)
		}
	}
}

func TestGPUOptions(t *testing.T) {
	dir := t.TempDir()
	for _, opt := range []searchOptions{
		{backend: "other"}, {backend: "gpu", batch: -1}, {backend: "gpu", batch: gpuMaxBatch + 1},
	} {
		if err := runRandomSearch(dir, "standard", 10, 0, 1, "", opt); err == nil {
			t.Fatal("invalid options accepted", opt)
		}
	}
	if err := runRandomSearch(dir, "historical", 10, 0, 1, "", searchOptions{backend: "gpu", batch: 10}); err == nil {
		t.Fatal("historical accepted by the counter kernel")
	}
	if err := runRandomSearch(dir, "historical", 10, 0, 1, "", searchOptions{backend: "auto", batch: 10}); err != nil {
		t.Fatal(err)
	}
	data, err := os.ReadFile(filepath.Join(dir, "search-historical-0-10.json"))
	if err != nil {
		t.Fatal(err)
	}
	var r searchReport
	if err = json.Unmarshal(data, &r); err != nil || r.GPU != nil || r.Attempts != 10 {
		t.Fatal("invalid CPU fallback")
	}
}

func TestGPUCheckpoint(t *testing.T) {
	p, _ := newProfile("standard", 0)
	const batch = 4099
	r := p.batch(batch, 1)
	g := gpuSearch{p: p, info: gpuInfo{Batch: batch, Device: "test", KernelSHA256: "kernel", BinarySHA256: "build"}}
	r.GPU = &g.info
	file := filepath.Join(t.TempDir(), "state.partial")
	if err := g.checkpoint(file, batch+1, r); err != nil {
		t.Fatal(err)
	}
	restored := searchReport{Workers: 1}
	if err := g.restore(file, batch+1, &restored); err != nil || !reflect.DeepEqual(r, restored) {
		t.Fatal("restore failed", err)
	}
	for _, change := range []func(*gpuSearch){
		func(x *gpuSearch) { x.p.Seed++ }, func(x *gpuSearch) { x.info.BinarySHA256 = "other" },
		func(x *gpuSearch) { x.info.KernelSHA256 = "other" }, func(x *gpuSearch) { x.info.Batch++ },
		func(x *gpuSearch) { x.check = true },
	} {
		changed := g
		change(&changed)
		if err := changed.restore(file, batch+1, &restored); err == nil {
			t.Fatal("incompatible checkpoint")
		}
	}
	data, err := os.ReadFile(file)
	if err != nil {
		t.Fatal(err)
	}
	var cp gpuCheckpoint
	if err = json.Unmarshal(data, &cp); err != nil {
		t.Fatal(err)
	}
	cp.Report.Solutions[0].Tilts[0]++
	if err = saveSearch(file, cp); err != nil {
		t.Fatal(err)
	}
	if err = g.restore(file, batch+1, &restored); err == nil {
		t.Fatal("damaged checkpoint")
	}
}

func TestOpenCLSearch(t *testing.T) {
	if os.Getenv("SZILASSI_GPU_TEST") != "1" {
		t.Skip("set SZILASSI_GPU_TEST=1 to run on a GPU")
	}
	for _, tc := range []struct {
		name string
		seed int64
		n    int
	}{
		{"standard", 0, 131075}, {"high", -31, 400003}, {"standard", math.MinInt64, 8737},
	} {
		t.Run(tc.name+"/"+strconv.FormatInt(tc.seed, 10), func(t *testing.T) {
			p, _ := newProfile(tc.name, tc.seed)
			const batch = 32771
			g, err := openGPU(p, batch, true)
			if err != nil {
				t.Fatal(err)
			}
			defer g.dev.Close()
			dir := t.TempDir()
			path := filepath.Join(dir, "results")
			cpu := p.batch(tc.n, 4)
			r, err := g.run(tc.n, 4, path, false)
			if err != nil {
				t.Fatal(err)
			}
			if r.GPU.Verified != tc.n || !reflect.DeepEqual(r.searchResults, cpu.searchResults) {
				t.Fatal("full trace or CPU result differs")
			}
			g.check = false
			if tc.n > batch {
				prefix, err := g.run(batch, 4, path, false)
				if err != nil {
					t.Fatal(err)
				}
				if err = g.checkpoint(path+".partial", tc.n, prefix); err != nil {
					t.Fatal(err)
				}
			}
			normal, err := g.run(tc.n, 4, path, true)
			if err != nil || normal.GPU.Verified != 0 || !reflect.DeepEqual(normal.searchResults, cpu.searchResults) {
				t.Fatal("ordinary or resumed search differs", err)
			}
			if strconv.IntSize == 64 {
				limit := uint64(1) << 32
				for _, size := range []int{1, 127, 128, 129, 4099} {
					base := int(limit) - size
					b, err := g.dispatch(base, size, true)
					if err != nil {
						t.Fatal(err)
					}
					if err = g.verifyBlock(base, size, b, 4); err != nil {
						t.Fatal(err)
					}
					if _, err = g.dispatch(base, size+1, false); err == nil {
						t.Fatal("accepted ID wraparound")
					}
				}
			}
		})
	}
}
