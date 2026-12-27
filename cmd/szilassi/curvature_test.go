package main

import (
	"math/bits"
	"slices"
	"testing"
)

// Exhaustive necessary conditions for scheme A. No coordinates, floating
// point, bounds on the coefficients, or assumptions about symmetry.
// For the reduction, including non-generic configurations, see docs/05-four-vertices.md.
type bracketSigns [1 << 7]int // sign of the 4-row determinant, rows in increasing order
type planeSides [14][7]int    // sign of plane f evaluated at vertex v

// For pq fixed and a < b < c < d, the three signed products
// [pqab][pqcd], -[pqac][pqbd], [pqad][pqbc] must not all have the same sign.
// Sorting both brackets changes all three products by the same sign.
// Group relations by the last bracket assigned, to prune the recursion early.
func enumerateBrackets(t *testing.T, visit func(*bracketSigns)) {
	// The five quartets on 0..4, and 0125, 0126. Each can be fixed to +1.
	fixed := []int{15, 23, 27, 29, 30, 39, 71}
	masks := slices.Clone(fixed)
	for m := 0; m < 1<<7; m++ {
		if bits.OnesCount(uint(m)) == 4 && !slices.Contains(fixed, m) {
			masks = append(masks, m)
		}
	}
	var rank [1 << 7]int
	for i, m := range masks {
		rank[m] = i
	}
	type relation [6]int
	var ready [35][]relation
	total := 0
	for pair := 0; pair < 1<<7; pair++ {
		if bits.OnesCount(uint(pair)) != 2 {
			continue
		}
		for _, other := range masks {
			if pair&other != 0 {
				continue
			}
			var indices []int
			for i := 1; i < 1<<7; i <<= 1 {
				if i&other != 0 {
					indices = append(indices, i)
				}
			}
			a, b, c, d := indices[0], indices[1], indices[2], indices[3]
			r := relation{pair | a | b, pair | c | d, pair | a | c, pair | b | d, pair | a | d, pair | b | c}
			last := 0
			for _, m := range r {
				last = max(last, rank[m])
			}
			ready[last] = append(ready[last], r)
			total++
		}
	}
	if len(masks) != 35 || total != 105 {
		t.Fatal("incomplete bracket system")
	}
	var q bracketSigns
	var assign func(int)
	assign = func(i int) {
		if i == len(masks) {
			visit(&q)
			return
		}
		options := []int{1, -1}
		if i < len(fixed) {
			options = options[:1]
		}
	signs:
		for _, s := range options {
			q[masks[i]] = s
			for _, r := range ready[i] {
				x := q[r[0]] * q[r[1]]
				if x == -q[r[2]]*q[r[3]] && x == q[r[4]]*q[r[5]] {
					continue signs
				}
			}
			assign(i + 1)
		}
	}
	assign(0)
}

// [ijkf] = det(n_i,n_j,n_k) * F_f(v), with F_f(x)=n_f.x-d_f.
// Moving f from the last position into sorted order supplies the parity.
func (q *bracketSigns) numerators() (s planeSides) {
	for v, tri := range triples {
		for f := range 7 {
			if slices.Contains(tri[:], f) {
				continue
			}
			m, sign := 1<<f, 1
			for _, i := range tri {
				m |= 1 << i
				if i > f {
					sign = -sign
				}
			}
			s[v][f] = sign * q[m]
		}
	}
	return s
}

type hexagon struct {
	vertex [6]int
	other  [6]int // second face of the edge from vertex i to i+1
}

func hexagons() (faces [7]hexagon) {
	for i, v := range faceCycles() {
		faces[i].vertex = v
		for j, a := range v {
			b := v[(j+1)%6]
			for _, f := range triples[a] {
				if f != i && slices.Contains(triples[b][:], f) {
					faces[i].other[j] = f
				}
			}
		}
	}
	return faces
}

func (h *hexagon) simple(s *planeSides) bool {
	v := &h.vertex
	for i, a := range v {
		for j := i + 2; j < 6; j++ {
			if i == 0 && j == 5 {
				continue
			}
			f, g := h.other[i], h.other[j]
			if s[a][g] != s[v[(i+1)%6]][g] && s[v[j]][f] != s[v[(j+1)%6]][f] {
				return false // both segments straddle the other supporting line
			}
		}
	}
	return true
}

// Try both denominator signs once per new vertex. Fix the first sign:
// reversing all signs simultaneously leaves every comparison unchanged.
func enumerateSimple(faces *[7]hexagon, q *bracketSigns, visit func(*planeSides)) {
	base := q.numerators()
	var s planeSides
	s[0] = base[0]
	var walk func(int, int)
	walk = func(i, j int) {
		if i == len(faces) {
			visit(&s)
			return
		}
		if j == 6 {
			if faces[i].simple(&s) {
				walk(i+1, 0)
			}
			return
		}
		v := faces[i].vertex[j]
		if s[v] != [7]int{} {
			walk(i, j+1)
			return
		}
		s[v] = base[v]
		walk(i, j+1)
		for f := range s[v] {
			s[v][f] = -s[v][f]
		}
		walk(i, j+1)
		s[v] = [7]int{}
	}
	walk(0, 0)
}

// Along an edge the two endpoint turns agree iff the preceding and
// following vertices are on the same side of its line. A simple hexagon
// has at least three convex corners, so the smaller group is reflex.
// In a tie only the count is used. No tie survives the bound R <= 10.
func (h *hexagon) turns(s *planeSides) (int, uint) {
	var plus, minus uint
	sign := 1
	for j, v := range h.vertex {
		if sign == 1 {
			plus |= 1 << v
		} else {
			minus |= 1 << v
		}
		f := h.other[j]
		sign *= s[h.vertex[(j+5)%6]][f] * s[h.vertex[(j+2)%6]][f]
	}
	if sign != 1 {
		panic("inconsistent turns around hexagon")
	}
	if bits.OnesCount(plus) < bits.OnesCount(minus) {
		minus = plus
	}
	return bits.OnesCount(minus), minus
}

// In a generic configuration, an edge lies on the planar convex hull
// exactly when the other four corners lie strictly on one side of its line.
func (h *hexagon) supportingEdges(s *planeSides) int {
	count := 0
	for i, f := range h.other {
		side := s[h.vertex[(i+2)%6]][f]
		if side != 0 && side == s[h.vertex[(i+3)%6]][f] &&
			side == s[h.vertex[(i+4)%6]][f] && side == s[h.vertex[(i+5)%6]][f] {
			count++
		}
	}
	return count
}

// Coordinates in the three outgoing edge directions at v. If another
// vertex lies in the opposite closed octant, v is a convex combination
// of that vertex and some neighbours. Hence v cannot be extreme.
func (s *planeSides) opposite(v int) bool {
	t := triples[v]
	var toward [3]int
	for i, f := range t {
		ends := edge[t[(i+1)%3]][t[(i+2)%3]]
		w := ends[0]
		if w == v {
			w = ends[1]
		}
		toward[i] = s[w][f]
	}
	for w := range triples {
		if w != v && s[w][t[0]]*toward[0] <= 0 &&
			s[w][t[1]]*toward[1] <= 0 && s[w][t[2]]*toward[2] <= 0 {
			return true
		}
	}
	return false
}

func TestCurvatureSigns(t *testing.T) {
	faces := hexagons()
	brackets, simple, survivors := 0, 0, 0
	profiles := map[[7]int]int{}
	assignments := map[[7]int]bool{}
	enumerateBrackets(t, func(q *bracketSigns) {
		brackets++
		enumerateSimple(&faces, q, func(s *planeSides) {
			simple++
			var profile [7]int
			var saddle uint
			reflex := 0
			for i := range faces {
				n, mask := faces[i].turns(s)
				profile[i] = n
				reflex += n
				saddle |= mask
			}
			roles := profile
			slices.Sort(profile[:])
			profiles[profile]++
			if reflex > 10 {
				return // one reflex corner per saddle, at least four extreme points
			}
			survivors++
			if profile != [7]int{0, 1, 1, 1, 1, 2, 2} || reflex != 8 || bits.OnesCount(saddle) != 8 {
				t.Fatalf("unexpected reflex corners %v, vertices %014b", profile, saddle)
			}
			// The two doubly notched faces meet opposite edges of the convex face.
			assignments[roles] = true
			around := faces[slices.Index(roles[:], 0)].other
			for j := range 3 {
				if roles[around[j]] != roles[around[j+3]] {
					t.Fatalf("roles %v do not match on opposite edges %v", roles, around)
				}
			}
			for i, h := range faces {
				n, mask := h.turns(s)
				if n == 2 {
					for j, v := range h.vertex {
						if mask&(1<<v) != 0 && mask&(1<<h.vertex[(j+3)%6]) == 0 {
							t.Fatalf("face %d: non-opposite reflex corners %014b", i, mask)
						}
					}
				}
				if got, want := h.supportingEdges(s), [3]int{6, 4, 1}[n]; got != want {
					t.Fatalf("face %d with %d reflex corners: %d supporting edges, want %d", i, n, got, want)
				}
			}
			possible := 0
			for v := range triples {
				if saddle&(1<<v) == 0 && !s.opposite(v) {
					possible++
				}
			}
			if possible != 4 {
				t.Fatalf("%d possible extreme vertices for sides %v", possible, *s)
			}
		})
	})
	t.Logf("brackets %d, simple %d, R <= 10: %d", brackets, simple, survivors)
	t.Logf("reflex counts per face: %v", profiles)
	t.Logf("distinct labelled face profiles: %d", len(assignments))
	if brackets != 27240 || simple != 2758 || survivors != 21 || len(assignments) != 21 {
		t.Fatal("unexpected enumeration totals")
	}
}

// Check the sign conventions against all 98 vertex-plane incidences of
// the reference model, without normalising or permuting any planes.
func TestCurvatureReference(t *testing.T) {
	p := family(2, -1, -3)
	v, ok := p.realize()
	if !ok {
		t.Fatal("invalid reference")
	}
	sign := func(x int64) int {
		switch {
		case x < 0:
			return -1
		case x > 0:
			return 1
		}
		return 0
	}
	var q bracketSigns
	for a := 0; a < 4; a++ {
		for b := a + 1; b < 5; b++ {
			for c := b + 1; c < 6; c++ {
				for d := c + 1; d < 7; d++ {
					q[1<<a|1<<b|1<<c|1<<d] = sign(p[d].side(cramer(p[a], p[b], p[c])))
				}
			}
		}
	}
	s := q.numerators()
	for u, tri := range triples {
		d := sign(cramer(p[tri[0]], p[tri[1]], p[tri[2]])[3])
		for f := range p {
			s[u][f] *= d
			if s[u][f] != sign(p[f].side(v[u])) {
				t.Fatalf("side mismatch at %v and plane %d", tri, f)
			}
		}
	}
	var saddle uint
	for i, h := range hexagons() {
		if !h.simple(&s) {
			t.Fatalf("face %d rejected", i)
		}
		_, mask := h.turns(&s)
		saddle |= mask
	}
	var positive, extreme [][3]int
	for u, tri := range triples {
		if saddle&(1<<u) == 0 {
			positive = append(positive, tri)
			if !s.opposite(u) {
				extreme = append(extreme, tri)
			}
		}
	}
	if !slices.Equal(positive, [][3]int{{0, 1, 2}, {0, 4, 5}, {1, 2, 4}, {1, 4, 5}, {2, 3, 5}, {2, 5, 6}}) ||
		!slices.Equal(positive[2:], extreme) {
		t.Fatalf("unexpected positive %v or extreme %v", positive, extreme)
	}
}
