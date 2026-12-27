package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"os"
	"path/filepath"
	"runtime"
	"slices"
	"strconv"
	"strings"
	"time"

	"github.com/ahnevskiy/szilassi/internal/locale"
	"github.com/ahnevskiy/szilassi/internal/polygon"
)

// Profiles are for random contours (series C). The archived A/B/C protocol
// remains a separate experiment, with the original generator and limits.
type searchProfile struct {
	Name     string `json:"profile"`
	Grid     int    `json:"grid"`
	Levels   int    `json:"tiltLevels"`
	Step     string `json:"tiltStep"`
	Random   string `json:"random"`
	Seed     int64  `json:"seed,string"`
	limits   plane
	num, den int64
}

func newProfile(name string, seed int64) (searchProfile, error) {
	p := searchProfile{Name: name, Seed: seed, Random: "counter-v1"}
	switch name {
	case "historical":
		p.Grid, p.Levels, p.Random = 17, 25, "go-math-rand"
	case "standard":
		p.Grid, p.Levels = 65, 121
	case "high":
		p.Grid, p.Levels = 257, 257
	default:
		return p, fmt.Errorf(locale.Text("unknown profile %q, choose historical, standard or high", "неизвестный профиль %q, выберите historical, standard или high"), name)
	}
	l, k := int64(p.Grid-1), int64(p.Levels/2)
	p.limits = plane{6 * l, 6 * l, k * l, 6 * l * l}
	step := big.NewRat(12, k)
	p.Step, p.num, p.den = step.RatString(), step.Num().Int64(), step.Denom().Int64()
	return p, nil
}

// SplitMix64 finalizer. Each zero-based trial starts a fresh block of 2^32
// draws. Seed 0 matches the GPU benchmark; rejection avoids modulo bias.
type trialCounter uint64

func mix64(x uint64) uint64 {
	x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9
	x = (x ^ (x >> 27)) * 0x94d049bb133111eb
	return x ^ (x >> 31)
}

func (r *trialCounter) Intn(n int) int {
	// Keep the same word, rejection threshold and remainder. Giving the
	// compiler constant divisors avoids integer division in the hot paths.
	switch n {
	case 65:
		return r.bounded(65)
	case 121:
		return r.bounded(121)
	case 257:
		return r.bounded(257)
	default:
		return r.bounded(uint32(n))
	}
}

func (r *trialCounter) bounded(d uint32) int {
	for {
		v := uint32(mix64(uint64(*r)+0x9e3779b97f4a7c15) >> 32)
		*r++
		if v >= (-d)%d {
			return int(v % d)
		}
	}
}

// Classification uses integer tilt indices and therefore a rescaled z axis.
// Restore the common [-12,12] coefficient range only on export. Multiplying
// each equation by den keeps all its coefficients integral. These larger rows
// must never go back to the bounded int64 classifier.
func (p searchProfile) export(s sample) sample {
	for i := 1; i < len(s.Planes); i++ {
		row := &s.Planes[i]
		row[0] *= p.den
		row[1] *= p.den
		row[2] *= p.num
		row[3] *= p.den
	}
	return s
}

type historicalDraw struct {
	seed int64
	k    slopes
}

type searchWorker struct {
	p       searchProfile
	counter trialCounter
	legacy  *rand.Rand
}

func (w *searchWorker) candidate(index int, legacy *historicalDraw) (sample, string) {
	var s sample
	status := w.fillCandidate(index, legacy, &s)
	return s, status
}

// Batch workers need the label for every trial, but copy the full model
// into the report only on success. Replay also returns rejected candidates.
func (w *searchWorker) fillCandidate(index int, legacy *historicalDraw, s *sample) string {
	*s = sample{Series: "C", Index: index}
	var q [6]polygon.Point
	var ok bool
	if legacy != nil {
		s.ContourSeed, s.Tilts = legacy.seed, legacy.k
		if w.legacy == nil {
			w.legacy = rand.New(rand.NewSource(legacy.seed))
		} else {
			w.legacy.Seed(legacy.seed)
		}
		q, ok = polygon.Hexagon(w.legacy, w.p.Grid)
	} else {
		w.counter = trialCounter((uint64(index-1) << 32) + mix64(uint64(w.p.Seed)))
		for i := range s.Tilts {
			s.Tilts[i] = int64(w.counter.Intn(w.p.Levels) - w.p.Levels/2)
		}
		q, ok = polygon.Hexagon(&w.counter, w.p.Grid)
	}
	if !ok {
		return noContour
	}
	s.Contour = orientedBase(q[:])
	s.Planes = s.Contour.lift(s.Tilts)
	var v vertices
	return s.Planes.classifyInto(w.p.limits, &s.Contour, &v)
}

func (p searchProfile) replay(index int) (sample, string) {
	w := searchWorker{p: p}
	if p.Name == "historical" {
		rng := rand.New(rand.NewSource(p.Seed))
		var d historicalDraw
		for range index {
			d.seed, d.k = draw(rng)
		}
		return w.candidate(index, &d)
	}
	return w.candidate(index, nil)
}

type searchResults struct {
	Counts    map[string]int `json:"counts"`
	Solutions []sample       `json:"solutions"`
}

type searchReport struct {
	searchProfile
	GPU      *gpuInfo `json:"gpu,omitempty"`
	Attempts int      `json:"attempts"`
	Workers  int      `json:"workers"`
	TotalNS  int64    `json:"totalNs"`
	searchResults
}

func (p searchProfile) batch(n, workers int) searchReport {
	const chunk = 512
	type block struct {
		first, count int
		legacy       []historicalDraw
	}
	start := time.Now()
	workers = min(workers, runtime.GOMAXPROCS(0), 1+(n-1)/chunk)
	jobs := make(chan block, 2*workers)
	done := make(chan searchResults, workers)
	for range workers {
		go func() {
			w := searchWorker{p: p}
			local := searchResults{Counts: make(map[string]int)}
			for b := range jobs {
				for i := range b.count {
					var d *historicalDraw
					if b.legacy != nil {
						d = &b.legacy[i]
					}
					var s sample
					status := w.fillCandidate(b.first+i, d, &s)
					local.Counts[status]++
					if status == success {
						local.Solutions = append(local.Solutions, p.export(s))
					}
				}
			}
			done <- local
		}()
	}
	// The historical stream interleaves contour seeds and tilts. Draw these
	// in order once, regardless of how blocks are assigned to workers.
	var rng *rand.Rand
	if p.Name == "historical" {
		rng = rand.New(rand.NewSource(p.Seed))
	}
	for offset := 0; offset < n; {
		b := block{first: offset + 1, count: min(chunk, n-offset)}
		if rng != nil {
			b.legacy = make([]historicalDraw, b.count)
			for i := range b.legacy {
				b.legacy[i].seed, b.legacy[i].k = draw(rng)
			}
		}
		jobs <- b
		offset += b.count
	}
	close(jobs)
	r := searchReport{searchProfile: p, Attempts: n, Workers: workers}
	r.Counts = make(map[string]int)
	r.Solutions = []sample{}
	for range workers {
		local := <-done
		for _, label := range outcomes {
			r.Counts[label] += local.Counts[label]
		}
		r.Solutions = append(r.Solutions, local.Solutions...)
	}
	slices.SortFunc(r.Solutions, func(a, b sample) int { return a.Index - b.Index })
	r.TotalNS = time.Since(start).Nanoseconds()
	return r
}

type searchOptions struct {
	backend       string
	batch         int
	check, resume bool
}

func runRandomSearch(dir, name string, n int, seed int64, workers int, trial string, opt searchOptions) error {
	p, err := newProfile(name, seed)
	if err != nil {
		return err
	}
	if n < 1 || uint64(n) > math.MaxUint32+1 || workers < 0 {
		return errors.New(locale.Text("expected 1 to 2^32 trials and a nonnegative worker count", "ожидается от 1 до 2^32 попыток и неотрицательное число исполнителей"))
	}
	if opt.backend != "cpu" && opt.backend != "gpu" && opt.backend != "auto" {
		return errors.New(locale.Text("choose -backend cpu, gpu or auto", "выберите -backend cpu, gpu или auto"))
	}
	if opt.backend != "cpu" && (opt.batch < 1 || opt.batch > gpuMaxBatch) {
		return fmt.Errorf(locale.Text("GPU batch size must be between 1 and %d", "размер партии GPU должен быть от 1 до %d"), gpuMaxBatch)
	}
	if trial != "" {
		if opt.backend != "cpu" {
			return errors.New(locale.Text("use -trial without GPU options to replay one trial on the CPU", "для повтора одного номера на CPU укажите -trial без параметров GPU"))
		}
		series, num, ok := strings.Cut(trial, ":")
		index, err := strconv.Atoi(num)
		if !ok || series != "C" || err != nil || index < 1 || uint64(index) > math.MaxUint32+1 {
			return errors.New(locale.Text("for random search specify -trial C:number, from 1 to 2^32", "для случайного поиска укажите -trial C:номер, от 1 до 2^32"))
		}
		s, status := p.replay(index)
		return json.NewEncoder(os.Stdout).Encode(struct {
			searchProfile
			Outcome string `json:"outcome"`
			Sample  sample `json:"sample"`
		}{p, status, p.export(s)})
	}
	if workers == 0 {
		workers = runtime.GOMAXPROCS(0)
	}
	if err := os.MkdirAll(dir, 0755); err != nil {
		return err
	}
	path := filepath.Join(dir, fmt.Sprintf("search-%s-%d-%d", p.Name, p.Seed, n))
	var g *gpuSearch
	if opt.backend != "cpu" {
		g, err = openGPU(p, min(n, opt.batch), opt.check)
		if err != nil {
			if probe, ok := err.(*gpuProbeError); ok {
				return reportGPUError(path+"-gpu-probe", p, probe.info, 1, probe.n, probe)
			}
			if opt.backend == "gpu" {
				return fmt.Errorf(locale.Text("GPU search is unavailable: %w", "поиск на GPU недоступен: %w"), err)
			}
			fmt.Fprintln(os.Stderr, locale.Text("Running on the CPU. Reason:", "Запуск на CPU. Причина:"), err)
		}
	}
	var r searchReport
	if g == nil {
		r = p.batch(n, workers)
	} else {
		defer g.dev.Close()
		path += "-gpu"
		if opt.check {
			path += "-check"
		}
		fmt.Printf(locale.Text("OpenCL · %s · driver %s · setup %s\n", "OpenCL · %s · драйвер %s · подготовка %s\n"), g.info.Device, g.info.Driver, time.Duration(g.info.InitNS))
		r, err = g.run(n, min(workers, runtime.GOMAXPROCS(0)), path, opt.resume)
		if err != nil {
			return err
		}
		if opt.check {
			fmt.Printf(locale.Text("Compared %d trials against the CPU · 0 mismatches\n", "Сверено с CPU %d попыток · расхождений 0\n"), r.GPU.Verified)
		}
	}
	if err := saveSearch(path+".json", r); err != nil {
		return err
	}
	if opt.resume {
		if err := os.Remove(path + ".partial"); err != nil && !os.IsNotExist(err) {
			return err
		}
	}
	fmt.Printf(locale.Text("%s · %d×%d · tilts %d · step %s · seed %d · workers %d\n", "%s · %d×%d · наклонов %d · шаг %s · seed %d · потоков %d\n"), p.Name, p.Grid, p.Grid, p.Levels, p.Step, p.Seed, r.Workers)
	fmt.Printf(locale.Text("Checked %d · found %d · time %s\n", "Проверено %d · найдено %d · время %s\n"), n, len(r.Solutions), time.Duration(r.TotalNS))
	if len(r.Solutions) > 0 {
		fmt.Printf(locale.Text("Replay the first hit with go run ./cmd/szilassi -profile %s -seed %d -trial C:%d\n", "Повторить первую находку — go run ./cmd/szilassi -profile %s -seed %d -trial C:%d\n"), p.Name, p.Seed, r.Solutions[0].Index)
	}
	fmt.Println(locale.Text("Results saved to", "Результаты сохранены в"), path+".json")
	return nil
}
