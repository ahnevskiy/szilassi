package main

import "math/bits"

// A plane sign vector identifies a convex open cell. Any embedded closed
// surface bounds a finite solid. Its indicator is constant on each cell.
// Each face is one connected disk, hence its inward normal is constant.
// For a fixed choice of inward sides, going only inwards through planes can
// never leave the solid. A generic segment between two open cells crosses
// just the planes where their signs differ, once each, and misses all edges.
//
// There are at most C(7,3)=35 bounded cells. An id is one-based; id zero
// means exterior. Cell masks and triple-point masks are separate domains.
type edgeWitness struct{ plus, minus uint64 }
type gap struct{ sector [4]uint8 }
type edgeRule struct {
	n       int
	options [10]edgeWitness
}
type cellSearch struct {
	n               int
	tot             int
	clauses         [28]edgeRule
	gap             [28][5]gap
	offs            [28][2]uint8
	id              [256]uint8
	signs           [36]uint8
	corners         [36]uint64
	solver          *solver
	pairs           [8]uint32
	faces           [8]uint64
	cells           [8]uint64
	order           [8]int
	all             uint64
	nr              int
	must            [56]edgeWitness
	inward, outward [36]uint64
	ext             [36][4]uint64
}

// Unbounded cells have id zero and can never be inside.
func cellBit(id uint8) uint64 {
	if id == 0 {
		return 0
	}
	return 1 << (id - 1)
}

var extMask [64][64]uint64

func init() {
	for i := range 64 {
		for d := range 64 {
			for o := range 64 {
				if (i^o)&d == 0 {
					extMask[i][d] |= 1 << o
				}
			}
		}
	}
}

// canBoundSurface is a necessary-condition filter. A positive result always
// runs the original solver to enumerate, validate and order every embedding.
func (s *solver) canBoundSurface() bool {
	var z cellSearch
	var present, external [256]bool
	n := s.n
	z.n = n
	// Every cell has a vertex since the planes span space. At a triple,
	// all eight independent side choices occur in its neighborhood.
	for v := 0; v < n*(n-1)*(n-2)/6; v++ {
		m := s.labels[v]
		for t := m; ; t = (t - 1) & m {
			present[s.positive[v]|t] = true
			if t == 0 {
				break
			}
		}
	}
	for f := 0; f < n; f++ {
		for g := f + 1; g < n; g++ {
			line := s.through[f][g]
			bitF, bitG := uint8(1<<f), uint8(1<<g)
			both := bitF | bitG
			// A ray beyond either extreme point on a pair line has four
			// incident unbounded cells. Conversely every unbounded cell has an
			// unbounded edge, since its closure is a pointed polyhedron.
			for _, v := range []uint8{line.ordered[0], line.ordered[n-3]} {
				w := line.ordered[1]
				if v == line.ordered[n-3] {
					w = line.ordered[n-4]
				}
				t := s.labels[v] &^ both
				x := s.positive[v] | (t &^ s.positive[w])
				external[x] = true
				external[x|bitF] = true
				external[x|bitG] = true
				external[x|both] = true
			}
			z.pairs[f] |= 1 << z.tot
			z.pairs[g] |= 1 << z.tot
			z.offs[z.tot] = [2]uint8{bitF, bitG}
			for b := 0; b < n-3; b++ {
				v, w := line.ordered[b], line.ordered[b+1]
				x := s.positive[v] | (s.labels[v] & s.positive[w])
				z.gap[z.tot][b].sector = [4]uint8{x, x | bitF, x | bitG, x | both}
			}
			z.tot++
		}
	}
	var exterior [58]uint8
	ext := exterior[:0]
	var cnt uint8
	z.solver = s
	for x := 0; x < 1<<n; x++ {
		if external[x] {
			ext = append(ext, uint8(x))
			continue
		}
		if present[x] {
			cnt++
			z.id[x] = cnt
			z.signs[cnt] = uint8(x)
		}
	}
	if int(cnt) != (n-1)*(n-2)*(n-3)/6 {
		panic("bad cell count")
	}

	for v := 0; v < n*(n-1)*(n-2)/6; v++ {
		m := s.labels[v]
		for t := m; ; t = (t - 1) & m {
			z.corners[z.id[s.positive[v]|t]] |= 1 << v
			if t == 0 {
				break
			}
		}
	}

	// A bounded cell x cannot be occupied if the unbounded cell e is
	// reachable by inward moves. Accumulate forbidden orientation bits
	// in four 64-bit words. extMask handles the six low coordinates.
	for b := 1; b <= int(cnt); b++ {
		x := z.signs[b]
		for _, e := range ext {
			d := e ^ x
			// e matches the orientation on these differing coordinates.
			for r := 0; r < 4; r++ {
				if (uint8(r<<6)^e)&d&192 != 0 {
					continue
				}
				z.ext[b][r] |= extMask[e&63][d&63]
			}
		}
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i != j {
				z.faces[i] |= s.through[i][j].mask
			}
		}
		for b := 1; b <= int(cnt); b++ {
			if z.corners[b]&z.faces[i] != 0 {
				z.cells[i] |= 1 << (b - 1)
			}
		}
	}
Orient:
	for o := 0; o < 1<<n; o++ {
		var possible uint64
		for b := 1; b <= int(cnt); b++ {
			if z.ext[b][o>>6]>>(o&63)&1 == 0 {
				possible |= 1 << (b - 1)
			}
		}
		if possible == 0 {
			continue
		}
		// Every shared edge contains some open gap. Both for a convex
		// and a reflex dihedral angle the inward-inward quadrant is inside.
		var imin [28]int
		for i := 0; i < z.tot; i++ {
			f, g := z.offs[i][0], z.offs[i][1]
			a := 0
			if uint8(o)&f != 0 {
				a++
			}
			if uint8(o)&g != 0 {
				a += 2
			}
			index := -1
			for b := 0; b < n-3; b++ {
				p := z.id[z.gap[i][b].sector[a]]
				if p != 0 && possible&cellBit(p) != 0 {
					index = b
					break
				}
			}
			if index < 0 {
				continue Orient
			}
			imin[i] = index
		}
		// Propagate occupancy to all cells reachable inwards, and
		// non-occupancy to those reachable outwards.
		for pool := possible; pool != 0; pool &= pool - 1 {
			j := 1 + bits.TrailingZeros64(pool)
			x := z.signs[j]
			var small, big uint64
			for avail := possible; avail != 0; avail &= avail - 1 {
				b := bits.TrailingZeros64(avail)
				y := z.signs[1+b]
				if ((y ^ x) & (y ^ uint8(o))) == 0 {
					small |= 1 << b
				}
				if ((y ^ x) & (x ^ uint8(o))) == 0 {
					big |= 1 << b
				}
			}
			z.inward[j], z.outward[j] = small, big
		}
		// Each gap can witness an edge in two ways. Of its four sectors,
		// either just the inward-inward sector is occupied, or only the
		// outward-outward one is empty. The fourth sector follows by
		// monotonicity. A pair needs at least one witness, with no upper bound.
		for i := 0; i < z.tot; i++ {
			f, g := z.offs[i][0], z.offs[i][1]
			a := 0
			if uint8(o)&f != 0 {
				a++
			}
			if uint8(o)&g != 0 {
				a += 2
			}
			c := &z.clauses[i]
			c.n = 0
			for b := imin[i]; b < n-3; b++ {
				seg := z.gap[i][b].sector
				p := z.id[seg[a]]
				if p == 0 || possible&cellBit(p) == 0 {
					continue
				}
				u, v, r := z.id[seg[a^1]], z.id[seg[a^2]], z.id[seg[a^3]]
				neg := uint64(0)
				if possible&cellBit(u) != 0 {
					neg |= z.outward[u]
				}
				if possible&cellBit(v) != 0 {
					neg |= z.outward[v]
				}
				c.options[c.n] = edgeWitness{z.inward[p], neg}
				c.n++
				if possible&cellBit(u) != 0 && possible&cellBit(v) != 0 {
					neg = 0
					if possible&cellBit(r) != 0 {
						neg = z.outward[r]
					}
					c.options[c.n] = edgeWitness{z.inward[u] | z.inward[v], neg}
					c.n++
				}
			}
		}
		// The majority pattern (at least two inward coordinates occupied)
		// would place boundary edges on all six rays at a triple point.
		// That is not a trivalent vertex. Its two extreme octants follow
		// from the six middle octants by monotonicity.
		z.nr = 0
		for v := 0; v < n*(n-1)*(n-2)/6; v++ {
			m := s.labels[v]
			top := s.positive[v] | (uint8(o) & m)
			var p, q uint64
			for t := m; t != 0; t &= t - 1 {
				b := t & -t
				p |= cellBit(z.id[top^b])
				q |= cellBit(z.id[top^m^b])
			}
			if bits.OnesCount64(p&possible) == 3 {
				z.must[z.nr] = edgeWitness{p, q & possible}
				z.nr++
			}
		}
		for i := 0; i < n; i++ {
			u := i
			for u > 0 && bits.OnesCount64(z.cells[z.order[u-1]]&possible) > bits.OnesCount64(z.cells[i]&possible) {
				z.order[u] = z.order[u-1]
				u--
			}
			z.order[u] = i
		}

		z.all = possible
		if z.test(1<<z.tot-1, 0, 0, 0) {
			return true
		}
	}
	return false
}

func (z *cellSearch) test(rem uint32, yes, no uint64, depth int) bool {
	for _, r := range z.must[:z.nr] {
		if r.plus&^yes|r.minus&^no == 0 {
			return false
		}
	}

	// Finish a face only once all its pair constraints hold. Around a
	// triple point, the XOR of eight occupancies is the parity of the
	// number of boundary-edge rays along any one incident line: each
	// ray has odd parity exactly on an edge. Thus XOR selects precisely
	// the actual vertices in any admissible solution. Reuse singleCycle.
	for depth < z.n {
		i := z.order[depth]
		if z.pairs[i]&rem != 0 {
			break
		}
		pool := z.cells[i] & z.all &^ (yes | no)
		if pool != 0 {
			j := bits.TrailingZeros64(pool) + 1
			return z.test(rem, yes|z.inward[j], no, depth) || z.test(rem, yes, no|z.outward[j], depth)
		}
		var verts uint64
		for y := yes & z.cells[i]; y != 0; y &= y - 1 {
			verts ^= z.corners[1+bits.TrailingZeros64(y)]
		}
		verts &= z.faces[i]
		if bits.OnesCount64(verts) < z.n-1 {
			return false
		}
		p := polygon{verts: verts, size: bits.OnesCount64(verts)}
		if !z.solver.singleCycle(i, &p) {
			return false
		}
		depth++
	}
	if depth == z.n {
		return true
	}
	// Remove witnessed pairs. A sole remaining witness is compulsory.
	// Otherwise split on an undecided cell in a surviving witness and
	// explore both assignments. No ordering choice eliminates solutions.
	fewest := 11
	pick := 0
	var list uint16
Next:
	for a := rem; a != 0; a &= a - 1 {
		i := bits.TrailingZeros32(a)
		c := &z.clauses[i]
		var m uint16
		for b, x := range c.options[:c.n] {
			if x.plus&no|x.minus&yes != 0 {
				continue
			}
			if x.plus&^yes|x.minus&^no == 0 {
				rem &^= 1 << i
				continue Next
			}
			m |= 1 << b
		}
		if m == 0 {
			return false
		}
		if k := bits.OnesCount16(m); k < fewest {
			fewest = k
			list = m
			pick = i
			if k == 1 {
				break
			}
		}
	}

	if list == 0 {
		return z.test(rem, yes, no, depth)
	}

	w := z.clauses[pick].options[bits.TrailingZeros16(list)]
	if fewest == 1 {
		return z.test(rem&^(1<<pick), yes|w.plus, no|w.minus, depth)
	}
	x := (w.plus | w.minus) &^ (yes | no)
	j := 1 + bits.TrailingZeros64(x)
	return z.test(rem, yes|z.inward[j], no, depth) || z.test(rem, yes, no|z.outward[j], depth)
}
