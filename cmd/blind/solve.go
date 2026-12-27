package main

import (
	"math/bits"
	"slices"
	"strconv"
)

// Each face is represented by its subset of the arrangement's triple points.
// On a given line the sorted endpoints force a unique non-overlapping pairing.
type polygon struct {
	verts uint64
	cycle [21]uint8 // at most C(7,2)
	size  int
	next  int // next index in the same bucket, plus one (zero ends the list)
}

type solver struct {
	fast filter7
	arrangement
	sides     [maxF][maxF - 1]*line
	polys     [maxF][]polygon
	keys      [maxF]uint64
	index     [maxF]map[uint64]int
	order     [maxF]int
	chosen    [maxF]*polygon
	target    int
	solutions []map[string][]string
}

// This search uses no prescribed faces, vertex triples, symmetry or base
// polygon. Genus -1 keeps every embedding. The bool reports general position.
func (s *solver) solve(planes []plane, genus int) (bool, []map[string][]string) {
	if !s.prepare(planes) {
		return false, nil
	}
	if s.n == 7 && !s.possible7() {
		return true, nil
	}
	if s.n == 8 && !s.canBoundSurface() {
		return true, nil
	}
	return s.solvePrepared(genus)
}

// Keep the full enumerator independent of the necessary-condition filters.
// It decides every surviving arrangement and serves as a regression oracle.
func (s *solver) solvePrepared(genus int) (bool, []map[string][]string) {
	s.target = genus
	s.solutions = nil
	for f := 0; f < s.n; f++ {
		j := 0
		for g := 0; g < s.n; g++ {
			if f == g {
				continue
			}
			s.sides[f][j] = s.through[f][g]
			j++
		}
		s.polys[f] = s.polys[f][:0]
		s.polygons(f, 0, 0, 0)
		if len(s.polys[f]) == 0 {
			return true, nil
		}
		s.order[f] = f
	}
	// Try the most constrained face first. The order never discards a candidate.
	slices.SortStableFunc(s.order[:s.n], func(i, j int) int { return len(s.polys[i]) - len(s.polys[j]) })
	// At a given depth the earlier planes are fixed. Index the complete
	// list of polygons by the vertices they use on all those common lines.
	// Keep every collision, in the same order as a direct linear scan.
	for depth, f := range s.order[:s.n] {
		var known uint64
		for _, g := range s.order[:depth] {
			known |= s.through[f][g].mask
		}
		s.keys[f] = known
		if s.index[f] == nil {
			s.index[f] = make(map[uint64]int)
		}
		buckets := s.index[f]
		clear(buckets)
		for i := len(s.polys[f]) - 1; i >= 0; i-- {
			p := &s.polys[f][i]
			key := p.verts & known
			p.next, buckets[key] = buckets[key], i+1
		}
	}
	s.join(0, 0)
	return true, s.solutions
}

// Visit each line of a potential face once in label order. An intersection
// shared with an earlier line has already been selected or ruled out. The
// remaining bits are free except for even parity and at least two endpoints.
// An interior-interior crossing is the only way two nonadjacent segments can
// meet here: a corner belongs to both its lines and there is no fourth plane.
func (s *solver) polygons(f, i int, selected, occupied uint64) {
	if i == s.n-1 {
		p := polygon{verts: selected, size: bits.OnesCount64(selected)}
		if s.singleCycle(f, &p) {
			s.polys[f] = append(s.polys[f], p)
		}
		return
	}
	l := s.sides[f][i]
	prefix := 0
	for j := 0; j < i; j++ {
		prefix |= int((selected>>l.byLabel[j])&1) << j
	}
	// For i < n-2 the last bit is determined by the others. On the last
	// line, all points have been decided by the preceding lines.
	if i == s.n-2 {
		if prefix == 0 || bits.OnesCount(uint(prefix))%2 != 0 {
			return
		}
		opt := l.options[prefix]
		if opt.inside&occupied == 0 {
			s.polygons(f, i+1, selected, occupied|opt.inside)
		}
		return
	}
	last := 1 << (s.n - 3)
	for partial := prefix; partial < last; partial += 1 << i {
		mask := partial | ((bits.OnesCount(uint(partial)) & 1) << (s.n - 3))
		if mask == 0 {
			continue
		}
		opt := l.options[mask]
		if opt.inside&occupied == 0 {
			s.polygons(f, i+1, selected|opt.ends, occupied|opt.inside)
		}
	}
}

func (s *solver) singleCycle(f int, p *polygon) bool {
	start := uint8(bits.TrailingZeros64(p.verts))
	v := start
	g := bits.TrailingZeros8(s.labels[v] &^ (1 << f))
	for j := 0; j < p.size; j++ {
		p.cycle[j] = v
		l := s.through[f][g]
		var prev uint8
		open := false
		for _, w := range l.ordered[:s.n-2] {
			if p.verts&(1<<w) == 0 {
				continue
			}
			if open {
				if prev == v {
					v = w
					break
				}
				if w == v {
					v = prev
					break
				}
			}
			prev = w
			open = !open
		}
		if v == start {
			return j+1 == p.size
		}
		g = bits.TrailingZeros8(s.labels[v] &^ (1<<f | 1<<g))
	}
	return false
}

// A section of a face along a common line is encoded by alternating bits
// for the ordered triple points and their open gaps. Boundary is closed.
// Count crossings with one endpoint strictly positive to implement half-open
// parity, including at a corner or an entire side contained in the line.
func (s *solver) section(f, g int) (full, common uint16) {
	p, l := s.chosen[f], s.through[f][g]
	var odd, boundary uint16
	u := p.cycle[p.size-1]
	bit := uint8(1 << g)
	for _, v := range p.cycle[:p.size] {
		if s.labels[u]&s.labels[v]&bit != 0 {
			a, b := 2*l.position[u], 2*l.position[v]
			common |= (uint16(1) << (max(a, b) + 1)) - (uint16(1) << min(a, b))
		} else if (s.positive[u]^s.positive[v])&bit != 0 {
			// The common point is the unique intersection of these three planes.
			h := bits.TrailingZeros8(s.labels[u] & s.labels[v] &^ (1 << f))
			t := uint8(bits.TrailingZeros64(l.mask & s.through[f][h].mask))
			idx := 2 * l.position[t]
			boundary |= 1 << idx
			odd ^= ^uint16(0) << (idx + 1)
		}
		u = v
	}
	return odd | boundary | common, common
}

func (s *solver) join(depth int, vertices uint64) {
	if depth == s.n {
		// Every vertex has degree three. Compatible simple disks and exact
		// pairwise intersections give a connected embedded closed surface.
		count := bits.OnesCount64(vertices)
		if chi := s.n - count/2; count%2 != 0 || chi > 2 || chi%2 != 0 || (s.target >= 0 && 1-chi/2 != s.target) {
			return
		}
		for f := 0; f < s.n; f++ {
			for g := f + 1; g < s.n; g++ {
				x, shared := s.section(f, g)
				y, other := s.section(g, f)
				if shared != other || x&y != shared {
					return
				}
			}
		}
		model := make(map[string][]string, s.n)
		for f, p := range s.chosen[:s.n] {
			face := make([]string, p.size)
			for i, v := range p.cycle[:p.size] {
				name := ""
				for b := s.labels[v]; b != 0; b &= b - 1 {
					name += strconv.Itoa(bits.TrailingZeros8(b))
				}
				face[i] = name
			}
			model[strconv.Itoa(f)] = face
		}
		s.solutions = append(s.solutions, model)
		return
	}
	f := s.order[depth]
	for link := s.index[f][vertices&s.keys[f]]; link != 0; {
		p := &s.polys[f][link-1]
		s.chosen[f] = p
		s.join(depth+1, vertices|p.verts)
		link = p.next
	}
}
