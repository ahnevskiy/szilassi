package main

import (
	"math/bits"
	"slices"
)

const (
	atlasSlots7 = 2048 // power of two, one open-addressed slot always stays empty
	atlasRows7  = 224  // per face layout, offsets have to fit in one byte
	variants7   = 120  // 5! orders on the anchor line
	localMasks7 = 1 << 15
)

// The atlas is a cache of local line arrangements, not of solutions.
// Its contents affect speed only. An unknown layout goes to the CPU in full.
// Populate the CPU cache on its own deterministic stream before any requests.
func warmAtlas7() map[canon7][]record7 {
	var s solver
	for i := uint64(1); i <= 4500; i++ {
		if !s.prepare(draw(10717, i, 7, 64)) {
			continue
		}
		for f := 0; f < 7; f++ {
			j := 0
			for g := 0; g < 7; g++ {
				if f != g {
					s.sides[f][j] = s.through[f][g]
					j++
				}
			}
			s.patterns7(f)
		}
	}
	return s.fast.catalog
}

// Map the anchor and its five crossings to numeric line labels local to
// this face. The anchor is always the least label. find_layout uses the
// lexicographic rank of exactly these permutations.
func atlasPermutations7() (all [][6]int) {
	var visit func([6]int, int, int)
	visit = func(p [6]int, at, used int) {
		if at == 6 {
			all = append(all, p)
			return
		}
		for i := 1; i <= 5; i++ {
			if used&(1<<i) == 0 {
				p[at] = i
				visit(p, at+1, used|1<<i)
			}
		}
	}
	visit([6]int{}, 1, 1)
	return
}

// Removing face f from the 15 triples containing it leaves the 15
// unordered line pairs in lexicographic order. Label triples as in prepare.
func tripleIDs7() (ids [7][15]int) {
	var next [7]int
	id := 0
	for i := 0; i < 7; i++ {
		for j := i + 1; j < 7; j++ {
			for k := j + 1; k < 7; k++ {
				for _, f := range [...]int{i, j, k} {
					ids[f][next[f]] = id
					next[f]++
				}
				id++
			}
		}
	}
	return
}

// Index by the first five endpoint bits (points on line 0), then the
// next four (remaining points on line 1). The kernel checks all known
// endpoints after this lookup, as well as both contact masks.
func prefix7(v uint16) int {
	return int((v&31)<<4 | (v>>5)&15)
}

type atlas7 struct {
	keys    []uint32
	records []uint64
	offsets []byte
	lift    []uint64
}

func buildAtlas7(catalog map[canon7][]record7) atlas7 {
	var a atlas7
	sorted := make([]canon7, 0, len(catalog))
	for k, entries := range catalog {
		// Never truncate the set of polygons for one key. Omit the
		// entire key on overflow so that the CPU will handle that trial.
		if len(entries) <= atlasRows7 {
			sorted = append(sorted, k)
		}
	}
	slices.SortFunc(sorted, func(a, b canon7) int { return slices.Compare(a.rows[:], b.rows[:]) })
	sorted = sorted[:min(len(sorted), atlasSlots7-1)]
	a.keys = make([]uint32, atlasSlots7*6)
	for i, k := range sorted {
		var h uint32
		for _, v := range k.rows {
			h = h*16777619 + uint32(v)
		}
		slot := int(h & (atlasSlots7 - 1))
		for a.keys[slot*6+5] != 0 {
			slot = (slot + 1) & (atlasSlots7 - 1)
		}
		for j, v := range k.rows {
			a.keys[slot*6+j] = uint32(v)
		}
		a.keys[slot*6+5] = uint32(i + 1)
	}

	a.records = make([]uint64, len(sorted)*variants7*atlasRows7)
	a.offsets = make([]byte, len(sorted)*variants7*513)
	var pair [6][6]int
	ix := 0
	for i := 0; i < 6; i++ {
		for j := i + 1; j < 6; j++ {
			pair[i][j], pair[j][i] = ix, ix
			ix++
		}
	}
	// Remap each mask from the canonical labels of patterns7 to local
	// numeric labels. Group records by the 9-bit prefix via counting sort.
	var lut [localMasks7]uint16
	for rank, p := range atlasPermutations7() {
		var single [15]uint16
		for i := 0; i < 6; i++ {
			for j := i + 1; j < 6; j++ {
				single[pair[i][j]] = 1 << pair[p[i]][p[j]]
			}
		}
		for m := 1; m < len(lut); m++ {
			lut[m] = lut[m&(m-1)] | single[bits.TrailingZeros(uint(m))]
		}
		for i, k := range sorted {
			variant := i*variants7 + rank
			off := a.offsets[variant*513:][:513]
			dst := a.records[variant*atlasRows7:][:atlasRows7]
			src := catalog[k]
			for _, r := range src {
				off[prefix7(lut[r.vertices])+1]++
			}
			for j := 1; j < 513; j++ {
				off[j] += off[j-1]
			}
			var cursor [512]byte
			copy(cursor[:], off[:512])
			for _, r := range src {
				v := lut[r.vertices]
				j := prefix7(v)
				dst[cursor[j]] = uint64(v) | uint64(lut[r.guard])<<16 | uint64(lut[r.contact])<<32
				cursor[j]++
			}
		}
	}

	// Expand 15-bit local masks to 35-bit global masks on the device.
	a.lift = make([]uint64, 7*localMasks7)
	for f, ids := range tripleIDs7() {
		dst := a.lift[f*localMasks7:][:localMasks7]
		for m := 1; m < len(dst); m++ {
			dst[m] = dst[m&(m-1)] | 1<<ids[bits.TrailingZeros(uint(m))]
		}
	}
	return a
}
