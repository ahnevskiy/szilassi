package main

import (
	"math/bits"
	"slices"
)

// The cache uses a line of the face as an anchor. Number the other five
// lines by where they cross the anchor. Every vertex is the intersection
// of one pair of lines. The order of crossings on each of the five lines,
// up to reversal, determines all possible endpoint sets and cycles.
// It also fixes the side of any given line L up to a global flip: along
// each other line the sign changes at L, and the intersections off L make
// these choices agree. Thus it determines point containment and reflex
// corners. The cache belongs to one worker and is populated by the original
// enumerator, with no information about previously discovered polyhedra.
type canon7 struct{ rows [5]uint16 }
type record7 struct{ vertices, guard, contact uint16 }
type actual7 struct {
	vertices, guard, contact uint64
	next                     uint16 // at most 2^15 distinct endpoint sets
}
type local7 struct {
	low  [128]uint64
	high [256]uint64
}
type layers7 struct {
	pkgs  []actual7
	known uint64
	head  [512]uint16
}
type filter7 struct {
	catalog map[canon7][]record7
	layers  [7]layers7
}

func (s *solver) patterns7(f int) {
	var row [6]uint8
	var reverse [7]uint8
	if f == 0 {
		row[0] = 1
	}
	base := s.through[f][row[0]]
	for i, v := range base.ordered[:5] {
		x := uint8(bits.TrailingZeros8(s.labels[v] &^ (1<<f | 1<<row[0])))
		row[i+1] = x
		reverse[x] = uint8(i + 1)
	}
	var key canon7
	var ids [15]uint8
	n := 0
	for i, g := range row {
		l := s.through[f][g]
		if i != 0 {
			var a, b uint16
			for _, v := range l.ordered[:5] {
				x := reverse[bits.TrailingZeros8(s.labels[v]&^(1<<f|1<<g))]
				a = a<<3 | uint16(x)
				b = b>>3 | uint16(x)<<12
			}
			key.rows[i-1] = min(a, b)
		}
		for _, h := range row[i+1:] {
			ids[n] = uint8(bits.TrailingZeros64(l.mask & s.through[f][h].mask))
			n++
		}
	}
	if s.fast.catalog == nil {
		s.fast.catalog = make(map[canon7][]record7)
	}
	records, ok := s.fast.catalog[key]
	if !ok {
		pack := func(m uint64) uint16 {
			var c uint16
			for i, v := range ids {
				c |= uint16((m>>v)&1) << i
			}
			return c
		}
		s.polys[f] = s.polys[f][:0]
		s.polygons(f, 0, 0, 0)
		records = make([]record7, len(s.polys[f]))
		for i := range s.polys[f] {
			p := &s.polys[f][i]
			s.chosen[f] = p
			var touched, boundary, reflex uint64
			for _, g := range row {
				full, edge := s.section(f, int(g))
				extra := full &^ edge
				for j, v := range s.through[f][g].ordered[:5] {
					k := uint16(1) << (2 * j)
					if full&k != 0 {
						touched |= 1 << v
					}
					if edge&k != 0 {
						boundary |= 1 << v
					}
					if p.verts&(1<<v) != 0 && (k<<1|k>>1)&extra != 0 {
						reflex |= 1 << v
					}
				}
			}
			// At an unselected triple point a strict interior may not
			// touch any other face. At a selected point two reflex
			// corners would both cover the extension of their common
			// edge beyond its endpoint. Either contact is forbidden.
			records[i] = record7{pack(p.verts), pack(touched&^boundary | reflex), pack(touched&^p.verts | reflex)}
		}
		s.fast.catalog[key] = records
	}
	var lut local7
	for i := 1; i < 128; i++ {
		lut.low[i] = lut.low[i&(i-1)] | 1<<ids[bits.TrailingZeros(uint(i))]
	}
	for i := 1; i < 256; i++ {
		lut.high[i] = lut.high[i&(i-1)] | 1<<ids[7+bits.TrailingZeros(uint(i))]
	}
	unpack := func(k uint16) uint64 { return lut.low[k&127] | lut.high[k>>7] }
	L := &s.fast.layers[f]
	if cap(L.pkgs) < len(records) {
		L.pkgs = make([]actual7, len(records))
	} else {
		L.pkgs = L.pkgs[:len(records)]
	}
	for i, r := range records {
		L.pkgs[i] = actual7{vertices: unpack(r.vertices), guard: unpack(r.guard), contact: unpack(r.contact)}
	}
}

// Overflow is intentional. Keep all collisions and test the full key.
func fastHash7(key uint64) uint64 { return (key * 0x9E3779B97F4A7C15) >> 55 }

func (s *solver) possible7() bool {
	for f := 0; f < 7; f++ {
		j := 0
		for g := 0; g < 7; g++ {
			if g != f {
				s.sides[f][j] = s.through[f][g]
				j++
			}
		}
		s.patterns7(f)
		s.order[f] = f
	}
	slices.SortStableFunc(s.order[:7], func(i, j int) int { return len(s.fast.layers[i].pkgs) - len(s.fast.layers[j].pkgs) })
	for depth, f := range s.order[:7] {
		var known uint64
		for _, g := range s.order[:depth] {
			known |= s.through[f][g].mask
		}
		L := &s.fast.layers[f]
		L.known = known
		clear(L.head[:])
		for i := range L.pkgs {
			p := &L.pkgs[i]
			k := fastHash7(p.vertices & known)
			p.next, L.head[k] = L.head[k], uint16(i+1)
		}
	}
	return s.test7(0, 0, 0, 0)
}

// A single compatible tuple is enough to dispatch to solvePrepared,
// which still enumerates every embedding in the original order.
func (s *solver) test7(depth int, verts, guard, contact uint64) bool {
	if depth == 7 {
		return true
	}
	L := &s.fast.layers[s.order[depth]]
	key := verts & L.known
	for j := L.head[fastHash7(key)]; j != 0; {
		p := &L.pkgs[j-1]
		if p.vertices&L.known == key && (p.guard&contact|p.contact&guard) == 0 && s.test7(depth+1, verts|p.vertices, guard|p.guard, contact|p.contact) {
			return true
		}
		j = p.next
	}
	return false
}
