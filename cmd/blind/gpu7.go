package main

import (
	_ "embed"
	"fmt"
	"strings"

	"github.com/ahnevskiy/szilassi/internal/opencl"
)

//go:embed prepare7.cl
var prepareKernel7 string

//go:embed join7.cl
var joinKernel7 string

// Generate the seven fixed-depth loops so the OpenCL compiler can keep
// the partial solution in registers. As faces are joined in numeric
// order, the local pairs containing an earlier face form a prefix of
// length 15-C(6-f,2). All bits in that prefix must match. The cheap
// lookup uses 0, 5 or 9 bits of it, following prefix7.
func gpuKernel7() string {
	var loops strings.Builder
	for f, ids := range tripleIDs7() {
		var known uint64
		parts := []string{"0u"}
		for k, bit := range ids[:15-(6-f)*(5-f)/2] {
			known |= uint64(1) << bit
			if k < 9 {
				slot := k + 4
				if k >= 5 {
					slot = k - 5
				}
				parts = append(parts, fmt.Sprintf("(((uint)(v%d >> %d) & 1u) << %d)", f, bit, slot))
			}
		}
		span := [...]int{512, 16, 1, 1, 1, 1, 1}[f]
		fmt.Fprintf(&loops, `{ // Face %d
        uint key = %s, varid = a[%d];
        uint lo = offsets[varid*513 + key], hi = offsets[varid*513 + key + %d];
`, f, strings.Join(parts, " | "), f, span)
		if f == 0 {
			loops.WriteString("for (uint j = lo+get_local_id(0); j < hi; j += get_local_size(0)) {\n")
		} else {
			loops.WriteString("for (uint j = lo; j < hi; ++j) {\n")
		}
		fmt.Fprintf(&loops, `
            if (++work > limit) { atomic_max(states+i, 4u); return; }
            ulong rec = records[varid*ATLAS_ROWS + j];
            __global const ulong *table = lift + %d;
            ulong v = table[rec & 32767UL];
            if (((v ^ v%d) & 0x%xUL) != 0) continue;
            ulong g = table[(rec >> 16) & 32767UL], c = table[(rec >> 32) & 32767UL];
            if ((g%d & c) | (c%d & g)) continue;
            ulong v%d = v%d | v, g%d = g%d | g, c%d = c%d | c;
`, f*localMasks7, f, known, f, f, f+1, f, f+1, f, f+1, f)
	}
	loops.WriteString("atomic_max(states+i, 2u); return;\n")
	loops.WriteString(strings.Repeat("}}\n", 7))
	header := fmt.Sprintf("#define ATLAS_SLOTS %du\n#define ATLAS_ROWS %du\n#define VARIANTS %du\n", atlasSlots7, atlasRows7, variants7)
	return header + prepareKernel7 + "\n" + strings.Replace(joinKernel7, "// DEPTH_LOOPS", loops.String(), 1)
}

type gpu7Filter struct {
	d                            *opencl.Device
	capacity                     int
	limit                        uint32
	keys, records, offsets, lift opencl.Buffer
	variants, states, coeff      opencl.Buffer
}

func newGPU7(d *opencl.Device, capacity int) (gpuFilter, error) {
	if capacity < 1 || capacity > gpuBatchSize {
		return nil, fmt.Errorf("invalid seven-plane GPU capacity %d", capacity)
	}
	if err := d.Build(gpuKernel7()); err != nil {
		return nil, err
	}
	g := &gpu7Filter{d: d, capacity: capacity, limit: 4096}
	table := buildAtlas7(warmAtlas7())
	for _, upload := range []struct {
		dst  *opencl.Buffer
		data []byte
	}{
		{&g.keys, gpuBytes(table.keys)},
		{&g.records, gpuBytes(table.records)},
		{&g.offsets, table.offsets},
		{&g.lift, gpuBytes(table.lift)},
	} {
		b, err := d.Alloc(len(upload.data))
		if err != nil {
			return nil, err
		}
		if err = d.Write(b, upload.data); err != nil {
			return nil, err
		}
		*upload.dst = b
	}
	var err error
	if g.variants, err = d.Alloc(7 * capacity * 4); err != nil {
		return nil, err
	}
	if g.states, err = d.Alloc(capacity * 4); err != nil {
		return nil, err
	}
	if g.coeff, err = d.Alloc(capacity * 28 * 4); err != nil {
		return nil, err
	}
	return g, nil
}

func (g *gpu7Filter) dispatch(seed, start uint64, n int, trace bool) ([]uint32, []int32, error) {
	if n < 1 || n > g.capacity || start < 1 || start > lastTrial || uint64(n) > lastTrial-start+1 {
		return nil, nil, fmt.Errorf("invalid seven-plane GPU range start=%d n=%d", start, n)
	}
	var mode uint32
	if trace {
		mode = 1
	}
	// Both kernels and the blocking read use the same in-order queue.
	const lanes = 128
	for stage, threads := range [...]int{(n + lanes - 1) / lanes * lanes, n * lanes} {
		err := g.d.Run(threads, lanes, seed, start, uint32(n), mode, uint32(stage), g.limit,
			g.keys, g.records, g.offsets, g.lift, g.variants, g.states, g.coeff)
		if err != nil {
			return nil, nil, fmt.Errorf("seven-plane GPU stage %d: %w", stage, err)
		}
	}
	states := make([]uint32, n)
	if err := g.d.Read(g.states, 0, gpuBytes(states)); err != nil {
		return nil, nil, err
	}
	var coeff []int32
	if trace {
		coeff = make([]int32, n*28)
		if err := g.d.Read(g.coeff, 0, gpuBytes(coeff)); err != nil {
			return nil, nil, err
		}
	}
	return states, coeff, nil
}
