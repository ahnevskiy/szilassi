package main

import (
	"fmt"
	"time"
	"unsafe"

	"github.com/ahnevskiy/szilassi/internal/opencl"
)

// Keep dispatches bounded independently of the size of the user's range.
const gpuBatchSize = 65536

// Shared with both OpenCL programs. Only the first two are terminal.
const (
	gpuDegenerate = iota
	gpuEmpty
	gpuCandidate
	gpuUnknown
	gpuOverflow
)

type gpuFilter interface {
	dispatch(seed, start uint64, n int, trace bool) (states []uint32, coeff []int32, err error)
}

type gpuStats struct {
	dispatch time.Duration
	counts   [gpuOverflow + 1]uint64
}

// The OpenCL adapter only selects little-endian devices on Windows amd64.
// The slices contain no pointers and all transfers are blocking.
func gpuBytes[T int32 | uint32 | uint64](v []T) []byte {
	return unsafe.Slice((*byte)(unsafe.Pointer(unsafe.SliceData(v))), len(v)*int(unsafe.Sizeof(*new(T))))
}

func openGPU(c config) (*opencl.Device, gpuFilter, error) {
	if (c.Faces != 7 && c.Faces != 8) || c.Bound != 64 {
		return nil, nil, fmt.Errorf("GPU requires -faces 7 or 8 and -bound 64")
	}
	d, err := opencl.New()
	if err != nil {
		return nil, nil, err
	}
	build := newGPU7
	if c.Faces == 8 {
		build = newGPU8
	}
	f, err := build(d, gpuBatchSize)
	if err != nil {
		d.Close()
		return nil, nil, fmt.Errorf("initialize GPU for %d planes: %w", c.Faces, err)
	}
	return d, f, nil
}

func runGPU(c config, filter gpuFilter) (report, gpuStats, error) {
	r := emptyReport(c)
	var stats gpuStats
	solvers := make([]solver, min(uint64(c.Workers), c.Trials, gpuBatchSize))
	for start, stop := c.Start, c.Start+c.Trials; start < stop; {
		n := int(min(stop-start, gpuBatchSize))
		t := time.Now()
		states, coeff, err := filter.dispatch(c.Seed, start, n, c.WithTrace)
		stats.dispatch += time.Since(t)
		if err != nil {
			return report{}, stats, fmt.Errorf("GPU at trial %d: %w", start, err)
		}
		if len(states) != n || (c.WithTrace && len(coeff) != n*c.Faces*4) || (!c.WithTrace && coeff != nil) {
			return report{}, stats, fmt.Errorf("invalid GPU buffers at trial %d: %d states, %d coefficients", start, len(states), len(coeff))
		}
		for i, state := range states {
			if state > gpuOverflow {
				return report{}, stats, fmt.Errorf("invalid GPU status %d at trial %d", state, start+uint64(i))
			}
			stats.counts[state]++
		}
		part := c
		part.Start, part.Trials = start, uint64(n)
		r.addRange(part, solvers, states, coeff)
		start += uint64(n)
	}
	return r, stats, nil
}
