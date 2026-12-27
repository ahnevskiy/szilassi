package main

import (
	"crypto/sha256"
	"encoding/binary"
	"errors"
	"fmt"
	"os"
	"slices"
	"time"

	"github.com/ahnevskiy/szilassi/internal/locale"
	"github.com/ahnevskiy/szilassi/internal/opencl"
)

const (
	gpuGroup        = 128
	gpuDefaultBatch = 1 << 21
	gpuMaxBatch     = 1 << 22
	gpuTraceBytes   = 2 * (1 + 6 + 12) // filter outcome, tilts, oriented base
	gpuKept         = 4                // the last two CPU outcomes share this bucket on the device
)

type gpuInfo struct {
	Device       string `json:"device"`
	Driver       string `json:"driver"`
	KernelSHA256 string `json:"kernelSHA256"`
	BinarySHA256 string `json:"binarySHA256"`
	InitNS       int64  `json:"initNs"`
	Batch        int    `json:"batch"`
	Verified     int    `json:"verified"`
}

type gpuSearch struct {
	p                  searchProfile
	dev                *opencl.Device
	info               gpuInfo
	counts, ids, trace opencl.Buffer
	traceData          []byte
	check              bool
}

// A failed CPU comparison must never be treated as an absent device, even
// when the caller selected automatic backend detection.
type gpuProbeError struct {
	err  error
	info gpuInfo
	n    int
}

func (e *gpuProbeError) Error() string {
	return locale.Text("GPU control run: ", "контрольный запуск GPU: ") + e.err.Error()
}

func openGPU(p searchProfile, batch int, check bool) (*gpuSearch, error) {
	if p.Random != "counter-v1" || (p.Name != "standard" && p.Name != "high") {
		return nil, fmt.Errorf(locale.Text("profile %s can only be replayed on the CPU", "профиль %s воспроизводится только на CPU"), p.Name)
	}
	if batch < 1 || batch > gpuMaxBatch {
		return nil, fmt.Errorf(locale.Text("GPU batch size must be between 1 and %d", "размер партии GPU должен быть от 1 до %d"), gpuMaxBatch)
	}
	start := time.Now()
	path, err := os.Executable()
	if err != nil {
		return nil, err
	}
	binaryData, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	dev, err := opencl.New()
	if err != nil {
		return nil, err
	}
	g := &gpuSearch{p: p, dev: dev, check: check}
	src := gpuSource(p)
	g.info = gpuInfo{Device: dev.Name, Driver: dev.Driver, Batch: batch,
		BinarySHA256: fmt.Sprintf("%x", sha256.Sum256(binaryData)),
		KernelSHA256: fmt.Sprintf("%x", sha256.Sum256([]byte(src)))}
	if err := g.prepare(src); err != nil {
		dev.Close()
		return nil, err
	}
	g.info.InitNS = time.Since(start).Nanoseconds()
	return g, nil
}

func (g *gpuSearch) prepare(src string) error {
	if err := g.dev.Build(src); err != nil {
		return err
	}
	var err error
	if g.counts, err = g.dev.Alloc(5 * 4); err != nil {
		return err
	}
	// Even if all work-items survive, the compact list still fits.
	if g.ids, err = g.dev.Alloc(g.info.Batch * 4); err != nil {
		return err
	}
	probe := min(g.info.Batch, 4099)
	rows := probe
	if g.check {
		rows = g.info.Batch
	}
	g.traceData = make([]byte, rows*gpuTraceBytes)
	if g.trace, err = g.dev.Alloc(len(g.traceData)); err != nil {
		return err
	}
	// A quick, untimed check catches device/compiler problems before a long run.
	// Probe both kernel paths. Its rows never contribute to the experiment.
	if err := g.probe(probe); err != nil {
		return &gpuProbeError{err, g.info, probe}
	}
	return nil
}

func (g *gpuSearch) probe(probe int) error {
	block, err := g.dispatch(0, probe, true)
	if err != nil {
		return err
	}
	if err = g.verifyBlock(0, probe, block, 1); err != nil {
		return err
	}
	plain, err := g.dispatch(0, probe, false)
	if err != nil {
		return err
	}
	if plain.hist != block.hist || !slices.Equal(plain.ids, block.ids) {
		return errors.New(locale.Text("GPU control results depend on the verification mode", "результаты контрольного запуска GPU зависят от режима проверки"))
	}
	return nil
}

// Device IDs start at zero. Convert to one-based Go indices only after
// widening to int, so that the last possible attempt is C:4294967296.
type gpuBlock struct {
	hist [5]int
	ids  []uint32
}

func (g *gpuSearch) dispatch(base, n int, check bool) (gpuBlock, error) {
	var b gpuBlock
	if n < 1 || n > g.info.Batch || base < 0 || uint64(base)+uint64(n) > 1<<32 {
		return b, fmt.Errorf(locale.Text("invalid GPU range, starting at %d with length %d", "недопустимый диапазон GPU: начало %d, длина %d"), base, n)
	}
	var counts [20]byte
	if err := g.dev.Write(g.counts, counts[:]); err != nil {
		return b, err
	}
	var debug uint32
	if check {
		if n*gpuTraceBytes > len(g.traceData) {
			return b, errors.New(locale.Text("GPU batch too large to verify", "слишком большая партия для сверки GPU"))
		}
		debug = 1
	}
	global := (n + gpuGroup - 1) / gpuGroup * gpuGroup
	if err := g.dev.Run(global, gpuGroup, uint32(base), uint32(n), mix64(uint64(g.p.Seed)), debug, g.counts, g.ids, g.trace); err != nil {
		return b, err
	}
	if err := g.dev.Read(g.counts, 0, counts[:]); err != nil {
		return b, err
	}
	sum := 0
	for i := range b.hist {
		b.hist[i] = int(binary.LittleEndian.Uint32(counts[4*i:]))
		sum += b.hist[i]
	}
	if sum != n {
		return b, fmt.Errorf(locale.Text("GPU accounted for %d out of %d trials starting at C:%d", "GPU учёл %d попыток из %d, начиная с C:%d"), sum, n, base+1)
	}
	if kept := b.hist[gpuKept]; kept > 0 {
		data := make([]byte, 4*kept)
		if err := g.dev.Read(g.ids, 0, data); err != nil {
			return b, err
		}
		b.ids = make([]uint32, kept)
		for i := range b.ids {
			b.ids[i] = binary.LittleEndian.Uint32(data[4*i:])
		}
		// OpenCL gives no ordering guarantees for atomic appends.
		slices.Sort(b.ids)
		for i, id := range b.ids {
			if int(id) < base || int(id) >= base+n || (i > 0 && id == b.ids[i-1]) {
				return b, fmt.Errorf(locale.Text("duplicate or out-of-range GPU trial C:%d", "повторный или посторонний номер GPU C:%d"), int(id)+1)
			}
		}
	}
	if check {
		if err := g.dev.Read(g.trace, 0, g.traceData[:n*gpuTraceBytes]); err != nil {
			return b, err
		}
	}
	return b, nil
}

// Split a sorted range into consecutive pieces. Merge in index order even if
// a later worker finishes first, including when reporting the first mismatch.
func parallelRanges(n, workers, grain int, run func(first, last int) error) error {
	if n == 0 {
		return nil
	}
	workers = min(workers, 1+(n-1)/grain)
	if workers == 1 {
		return run(0, n)
	}
	done := make([]chan error, workers)
	for i := range done {
		done[i] = make(chan error, 1)
		go func() { done[i] <- run(i*n/workers, (i+1)*n/workers) }()
	}
	var first error
	for _, ch := range done {
		if err := <-ch; first == nil {
			first = err
		}
	}
	return first
}

func (g *gpuSearch) verifyBlock(base, n int, b gpuBlock, workers int) error {
	// Match the exact CPU draw for every ID, including failed contours.
	// Then check that the atomic counts and compacted IDs describe this trace.
	err := parallelRanges(n, workers, 1024, func(first, last int) error {
		w := searchWorker{p: g.p}
		for i := first; i < last; i++ {
			row := g.traceData[i*gpuTraceBytes : (i+1)*gpuTraceBytes]
			field := func(j int) int64 { return int64(int16(binary.LittleEndian.Uint16(row[2*j:]))) }
			var s sample
			label := w.fillCandidate(base+i+1, nil, &s)
			expected := min(slices.Index(outcomes, label), gpuKept)
			var k slopes
			var q baseHex
			for j := range k {
				k[j] = field(1 + j)
				q[j] = [2]int64{field(7 + 2*j), field(8 + 2*j)}
			}
			if expected < 0 || field(0) != int64(expected) || k != s.Tilts || q != s.Contour {
				return fmt.Errorf(locale.Text("C:%d, CPU %s (filter code %d), %v %v, GPU code %d, %v %v", "C:%d, CPU %s (код фильтра %d), %v %v, GPU код %d, %v %v"), s.Index, label, expected, s.Tilts, s.Contour, field(0), k, q)
			}
		}
		return nil
	})
	if err != nil {
		return err
	}
	var hist [5]int
	for i := 0; i < n; i++ {
		status := binary.LittleEndian.Uint16(g.traceData[i*gpuTraceBytes:])
		if status == gpuKept {
			j := hist[gpuKept]
			if j >= len(b.ids) || int(b.ids[j]) != base+i {
				return fmt.Errorf(locale.Text("GPU candidate list differs from the control record at C:%d", "список кандидатов GPU расходится с контрольной записью у C:%d"), base+i+1)
			}
		}
		hist[status]++
	}
	if hist != b.hist {
		return fmt.Errorf(locale.Text("GPU counters %v differ from control counters %v", "счётчики GPU %v не совпадают с контрольными %v"), b.hist, hist)
	}
	return nil
}

// Only the ambiguous candidates return to Go. The normal CPU classifier
// rebuilds them and tests all 21 face pairs using exact rational comparisons.
func (g *gpuSearch) finishBlock(b gpuBlock, workers int, r *searchReport) error {
	winners := make([]*sample, len(b.ids))
	err := parallelRanges(len(b.ids), workers, 32, func(first, last int) error {
		w := searchWorker{p: g.p}
		for i := first; i < last; i++ {
			var s sample
			label := w.fillCandidate(int(b.ids[i])+1, nil, &s)
			if label != contact && label != success {
				return fmt.Errorf(locale.Text("C:%d, GPU returned a candidate, CPU returned %s", "C:%d, GPU передал кандидата, CPU получил %s"), s.Index, label)
			}
			if label == success {
				exported := g.p.export(s)
				winners[i] = &exported
			}
		}
		return nil
	})
	if err != nil {
		return err
	}
	for i, key := range outcomes[:gpuKept] {
		r.Counts[key] += b.hist[i]
	}
	for _, s := range winners {
		if s == nil {
			r.Counts[contact]++
			continue
		}
		r.Solutions = append(r.Solutions, *s)
		r.Counts[success]++
	}
	return nil
}
