// Command blind searches arrangements of independently sampled planes.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"runtime"
	"sync"
	"time"
)

const lastTrial = 1 << 48

type config struct {
	Seed      uint64 `json:"seed"`
	Faces     int    `json:"faces"`
	Bound     int    `json:"bound"`
	Start     uint64 `json:"start"`
	Trials    uint64 `json:"trials"`
	Genus     int    `json:"genus"`
	Workers   int    `json:"-"`
	WithTrace bool   `json:"-"`
}

type hit struct {
	Trial  uint64              `json:"trial"`
	Planes []plane             `json:"planes"`
	Faces  map[string][]string `json:"faces"`
}

type traceRow struct {
	Trial   uint64  `json:"trial"`
	Planes  []plane `json:"planes"`
	Outcome string  `json:"outcome"`
}

type batch struct {
	Counts map[string]uint64 `json:"counts"`
	Hits   []hit             `json:"hits"`
	Trace  []traceRow        `json:"trace,omitempty"`
}

type report struct {
	Algorithm string `json:"algorithm"`
	config
	batch
}

// Every trial starts at its own counter, even if a previous draw was
// degenerate. Reject low words to avoid bias when reducing modulo width.
func draw(seed, trial uint64, faces, bound int) []plane {
	const gamma = 0x9e3779b97f4a7c15
	state := seed + gamma*((trial-1)<<16)
	width := uint32(2*bound + 1)
	threshold := -width % width
	planes := make([]plane, faces)
	for i := range planes {
		for j := range planes[i] {
			for {
				state += gamma
				z := state
				z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
				z = (z ^ (z >> 27)) * 0x94d049bb133111eb
				x := uint32((z ^ (z >> 31)) >> 32)
				if x >= threshold {
					planes[i][j] = int64(x%width) - int64(bound)
					break
				}
			}
		}
	}
	return planes
}

func run(cfg config) report {
	r := emptyReport(cfg)
	r.addRange(cfg, make([]solver, min(uint64(cfg.Workers), cfg.Trials)), nil, nil)
	return r
}

func emptyReport(cfg config) report {
	r := report{Algorithm: "blind-planes-v1", config: cfg}
	r.Counts = map[string]uint64{"degenerate": 0, "empty": 0, "found": 0}
	r.Hits = []hit{}
	return r
}

// nil states is the original CPU search. With a GPU filter only definite
// rejections skip solve. Reuse each worker's scratch space across dispatches.
func (r *report) addRange(cfg config, solvers []solver, states []uint32, coeff []int32) {
	// Contiguous ranges, merged in range order. This also preserves the
	// solver's order for multiple embeddings of the same arrangement.
	workers := min(uint64(len(solvers)), cfg.Trials)
	size, extra := cfg.Trials/workers, cfg.Trials%workers
	parts := make([]batch, workers)
	var wg sync.WaitGroup
	wg.Add(len(parts))
	for i := range workers {
		first := cfg.Start + i*size + min(i, extra)
		stop := cfg.Start + (i+1)*size + min(i+1, extra)
		go func() {
			defer wg.Done()
			s := &solvers[i]
			b := &parts[i]
			b.Counts = make(map[string]uint64)
			for trial := first; trial < stop; trial++ {
				idx := trial - cfg.Start
				state := uint32(gpuCandidate)
				if states != nil {
					state = states[idx]
				}
				var planes []plane
				if coeff != nil {
					// The audit must expose what the device actually drew, even
					// for rejected trials. Never reconstruct that trace on CPU.
					planes = make([]plane, cfg.Faces)
					base := int(idx) * cfg.Faces * 4
					for f := range planes {
						for j := range planes[f] {
							planes[f][j] = int64(coeff[base+4*f+j])
						}
					}
				} else if state >= gpuCandidate {
					planes = draw(cfg.Seed, trial, cfg.Faces, cfg.Bound)
				}
				ok := state != gpuDegenerate
				var models []map[string][]string
				if state >= gpuCandidate {
					ok, models = s.solve(planes, cfg.Genus)
				}
				outcome := "empty"
				if !ok {
					outcome = "degenerate"
				} else if len(models) != 0 {
					outcome = "found"
					for _, faces := range models {
						b.Hits = append(b.Hits, hit{trial, planes, faces})
					}
				}
				b.Counts[outcome]++
				if cfg.WithTrace {
					b.Trace = append(b.Trace, traceRow{trial, planes, outcome})
				}
			}
		}()
	}
	wg.Wait()
	for _, b := range parts {
		for outcome, n := range b.Counts {
			r.Counts[outcome] += n
		}
		r.Hits = append(r.Hits, b.Hits...)
		r.Trace = append(r.Trace, b.Trace...)
	}
}

func save(path string, r report) error {
	// A hard link publishes a complete file and atomically refuses a race
	// with an existing destination. Other filesystems can still use O_EXCL.
	tmp, err := os.CreateTemp(filepath.Dir(path), ".blind-*.tmp")
	if err != nil {
		return err
	}
	defer os.Remove(tmp.Name())
	err = json.NewEncoder(tmp).Encode(r)
	if closeErr := tmp.Close(); err == nil {
		err = closeErr
	}
	if err != nil {
		return err
	}
	if err = os.Link(tmp.Name(), path); err == nil || errors.Is(err, os.ErrExist) {
		return err
	}
	dst, err := os.OpenFile(path, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0600)
	if err != nil {
		return err
	}
	err = json.NewEncoder(dst).Encode(r)
	if closeErr := dst.Close(); err == nil {
		err = closeErr
	}
	if err != nil {
		os.Remove(path)
	}
	return err
}

func command(args []string, stdout, stderr io.Writer) error {
	return commandIO(args, os.Stdin, stdout, stderr)
}

func commandIO(args []string, stdin io.Reader, stdout, stderr io.Writer) error {
	var c config
	flags := flag.NewFlagSet("blind", flag.ContinueOnError)
	flags.SetOutput(stderr)
	flags.IntVar(&c.Faces, "faces", 7, "number of planes (4..8)")
	flags.IntVar(&c.Genus, "genus", -1, "required genus (-1 for all)")
	flags.Uint64Var(&c.Seed, "seed", 0, "unsigned 64-bit seed")
	flags.Uint64Var(&c.Start, "start", 1, "first trial (1..2^48)")
	flags.Uint64Var(&c.Trials, "trials", 1000, "number of consecutive trials")
	flags.IntVar(&c.Bound, "bound", 64, "inclusive bound on absolute coefficients (1..128)")
	flags.IntVar(&c.Workers, "workers", runtime.GOMAXPROCS(0), "number of parallel workers")
	flags.BoolVar(&c.WithTrace, "trace", false, "include every draw and outcome (small runs only)")
	backend := flags.String("backend", "cpu", "cpu or gpu (OpenCL, 7 or 8 planes, bound 64)")
	stream := flags.Bool("stream", false, "read one JSON {start,trials} per line from stdin and emit one report per line")
	out := flags.String("out", "", "new JSON file (default stdout)")
	if err := flags.Parse(args); err != nil {
		return err
	}
	if flags.NArg() != 0 {
		return fmt.Errorf("unexpected arguments: %v", flags.Args())
	}
	if c.Faces < 4 || c.Faces > maxF || c.Genus < -1 || c.Bound < 1 || c.Bound > 128 || c.Workers < 1 {
		return fmt.Errorf("expected 4..8 faces, genus >= -1, bound 1..128 and positive workers")
	}
	if err := c.validateRange(); err != nil {
		return err
	}
	if *stream {
		var conflict bool
		flags.Visit(func(f *flag.Flag) {
			if f.Name == "out" || f.Name == "start" || f.Name == "trials" {
				conflict = true
			}
		})
		if conflict {
			return errors.New("-stream receives ranges on stdin and cannot use -out, -start or -trials")
		}
	}
	if *out != "" {
		if _, err := os.Lstat(*out); err == nil {
			return fmt.Errorf("%s: %w", *out, os.ErrExist)
		} else if !errors.Is(err, os.ErrNotExist) {
			return err
		}
	}
	start := time.Now()
	var filter gpuFilter
	switch *backend {
	case "gpu":
		d, f, err := openGPU(c)
		if err != nil {
			return err
		}
		defer d.Close()
		filter = f
		fmt.Fprintf(stderr, "gpu=%q driver=%q init=%s\n", d.Name, d.Driver, time.Since(start))
	case "cpu":
	default:
		return fmt.Errorf("unknown backend %q (expected cpu or gpu)", *backend)
	}
	one := func(c config) error {
		t := time.Now()
		var r report
		var stats gpuStats
		if filter == nil {
			r = run(c)
		} else {
			var err error
			r, stats, err = runGPU(c, filter)
			if err != nil {
				return err
			}
		}
		elapsed := time.Since(t)
		fmt.Fprintf(stderr, "elapsed=%s degenerate=%d empty=%d found=%d hits=%d",
			elapsed, r.Counts["degenerate"], r.Counts["empty"], r.Counts["found"], len(r.Hits))
		if filter != nil {
			fmt.Fprintf(stderr, " dispatch=%s candidates=%d unknown=%d overflow=%d",
				stats.dispatch, stats.counts[gpuCandidate], stats.counts[gpuUnknown], stats.counts[gpuOverflow])
		}
		fmt.Fprintln(stderr)
		if *out != "" {
			return save(*out, r)
		}
		return json.NewEncoder(stdout).Encode(r)
	}
	if *stream {
		return streamRanges(stdin, c, one)
	}
	return one(c)
}

func main() {
	if err := command(os.Args[1:], os.Stdout, os.Stderr); err != nil && !errors.Is(err, flag.ErrHelp) {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
