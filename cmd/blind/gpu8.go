package main

import (
	_ "embed"
	"fmt"

	"github.com/ahnevskiy/szilassi/internal/opencl"
)

//go:embed cells8.cl
var cellsKernel8 string

// Bound the duration of a dispatch on a display GPU. The search for each
// orientation is also bounded. Exhausting it sends the entire trial to Go.
const (
	groupTrials8   = 512
	geometryBytes8 = 6144
)

type gpu8Filter struct {
	d                   *opencl.Device
	capacity            int
	limit               uint32
	geom, states, coeff opencl.Buffer
}

func newGPU8(d *opencl.Device, capacity int) (gpuFilter, error) {
	if capacity < 1 || capacity > gpuBatchSize {
		return nil, fmt.Errorf("invalid eight-plane GPU capacity %d", capacity)
	}
	if err := d.Build(fmt.Sprintf("#define GEOM_BYTES %d\n", geometryBytes8) + cellsKernel8); err != nil {
		return nil, err
	}
	g := &gpu8Filter{d: d, capacity: capacity, limit: 32768}
	var err error
	if g.geom, err = d.Alloc(min(capacity, groupTrials8) * geometryBytes8); err != nil {
		return nil, err
	}
	if g.states, err = d.Alloc(capacity * 4); err != nil {
		return nil, err
	}
	if g.coeff, err = d.Alloc(capacity * 32 * 4); err != nil {
		return nil, err
	}
	return g, nil
}

func (g *gpu8Filter) dispatch(seed, start uint64, n int, trace bool) ([]uint32, []int32, error) {
	var mode uint32
	if trace {
		mode = 1
	}
	return g.execute(seed, start, n, mode)
}

func (g *gpu8Filter) execute(seed, start uint64, n int, mode uint32) ([]uint32, []int32, error) {
	if n < 1 || n > g.capacity || start < 1 || start > lastTrial || uint64(n) > lastTrial-start+1 {
		return nil, nil, fmt.Errorf("invalid eight-plane GPU range start=%d n=%d", start, n)
	}
	for offset := 0; offset < n; offset += groupTrials8 {
		size := min(n-offset, groupTrials8)
		for stage, lanes := range [...]int{256, 32} {
			groups := size
			if stage == 1 {
				groups *= 256
			}
			err := g.d.Run(groups*lanes, lanes, seed, start, uint32(offset), mode, uint32(stage), g.limit, g.geom, g.states, g.coeff)
			if err != nil {
				return nil, nil, fmt.Errorf("eight-plane GPU stage %d: %w", stage, err)
			}
		}
	}
	states := make([]uint32, n)
	if err := g.d.Read(g.states, 0, gpuBytes(states)); err != nil {
		return nil, nil, err
	}
	var coeff []int32
	if mode == 1 {
		coeff = make([]int32, n*32)
		if err := g.d.Read(g.coeff, 0, gpuBytes(coeff)); err != nil {
			return nil, nil, err
		}
	}
	return states, coeff, nil
}
