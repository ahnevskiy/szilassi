package main

import (
	"fmt"
	"math/big"
	"math/bits"
	"strings"
)

// Ordered list of 14 vertex determinants and 35 brackets. The affine
// column in a bracket is -D, as in docs/05-four-vertices.md.
type minor struct {
	rows [4]int
	n    int
}

func pathMinors() []minor {
	var out []minor
	for _, v := range triples {
		out = append(out, minor{[4]int{v[0], v[1], v[2], 0}, 3})
	}
	for i := 0; i < 7; i++ {
		for j := i + 1; j < 7; j++ {
			for k := j + 1; k < 7; k++ {
				for l := k + 1; l < 7; l++ {
					out = append(out, minor{[4]int{i, j, k, l}, 4})
				}
			}
		}
	}
	return out
}

var minors = pathMinors()

func (m minor) label() string {
	var s strings.Builder
	for _, r := range m.rows[:m.n] {
		s.WriteByte('0' + byte(r))
	}
	return s.String()
}

func (m minor) det(p planes) int64 {
	a, b, c, d := m.rows[0], m.rows[1], m.rows[2], m.rows[3]
	v := cramer(p[a], p[b], p[c])
	if m.n == 3 {
		return v[3]
	}
	return p[d].side(v)
}

func signature(p planes) string {
	if err := p.checkBounds(); err != nil {
		panic(err)
	}
	var s strings.Builder
	for _, m := range minors {
		x := m.det(p)
		switch {
		case x > 0:
			s.WriteByte('+')
		case x < 0:
			s.WriteByte('-')
		default:
			s.WriteByte('0')
		}
	}
	return s.String()
}

// Expand by multilinearity in the rows of p + t*(q-p). The coefficient
// of t^k is a sum over k replacement rows. Even intermediate sums are
// bounded by 16*16*65,229,815,808 (16 subsets, at most four doubled rows).
func (m minor) polynomial(p, q planes) []int64 {
	coeff := make([]int64, m.n+1)
	for mask := 0; mask < 1<<m.n; mask++ {
		r := p
		for i, row := range m.rows[:m.n] {
			if mask&(1<<i) != 0 {
				for j := range r[row] {
					r[row][j] = q[row][j] - p[row][j]
				}
			}
		}
		coeff[bits.OnesCount(uint(mask))] += m.det(r)
	}
	for len(coeff) > 1 && coeff[len(coeff)-1] == 0 {
		coeff = coeff[:len(coeff)-1]
	}
	return coeff
}

// Coefficients in increasing powers. All divisions in Sturm's algorithm
// are exact rational operations. Zero entries are omitted in variations.
type polynomial []*big.Rat

func (p polynomial) trim() polynomial {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

func (p polynomial) negRemainder(q polynomial) polynomial {
	r := make(polynomial, len(p))
	for i, x := range p {
		r[i] = new(big.Rat).Set(x)
	}
	for len(r) >= len(q) {
		offset := len(r) - len(q)
		factor := new(big.Rat).Quo(r[len(r)-1], q[len(q)-1])
		for i, x := range q {
			dest := r[i+offset]
			dest.Sub(dest, new(big.Rat).Mul(x, factor))
		}
		r = r.trim()
	}
	for _, c := range r {
		c.Neg(c)
	}
	return r
}

func (p polynomial) atOne() int {
	sum := new(big.Rat)
	for _, c := range p {
		sum.Add(sum, c)
	}
	return sum.Sign()
}

func rootFree(coeff []int64) bool {
	p := make(polynomial, len(coeff))
	for i, x := range coeff {
		p[i] = new(big.Rat).SetInt64(x)
	}
	p = p.trim()
	if len(p) == 0 || p[0].Sign() == 0 || p.atOne() == 0 {
		return false
	}
	q := make(polynomial, len(p)-1)
	for i := range q {
		q[i] = new(big.Rat).Mul(p[i+1], big.NewRat(int64(i+1), 1))
	}
	var changes, last [2]int
	for {
		for i, s := range [2]int{p[0].Sign(), p.atOne()} {
			if s == 0 {
				continue
			}
			if s*last[i] < 0 {
				changes[i]++
			}
			last[i] = s
		}
		if len(q) == 0 {
			break
		}
		p, q = q, p.negRemainder(q)
	}
	return changes[0] == changes[1]
}

func onlyTilt(p, q planes) bool {
	for i := range p {
		for _, j := range []int{0, 1, 3} {
			if p[i][j] != q[i][j] {
				return false
			}
		}
	}
	return true
}

type pathEdge struct {
	From        string    `json:"from"`
	To          string    `json:"to"`
	Method      string    `json:"method"`
	Polynomials [][]int64 `json:"polynomials,omitempty"`
}

// Caller has already checked that both ends are embedded and generic.
func certify(id1, id2 string, p, q planes) (pathEdge, error) {
	out := pathEdge{From: id1, To: id2, Method: "affine-signs"}
	word := signature(p)
	if strings.ContainsRune(word, '0') || word != signature(q) {
		return out, fmt.Errorf("different or zero endpoint signs")
	}
	if onlyTilt(p, q) {
		return out, nil
	}
	out.Method = "sturm"
	for _, m := range minors {
		coeff := m.polynomial(p, q)
		if !rootFree(coeff) {
			return out, fmt.Errorf("root of %s in [0,1]", m.label())
		}
		out.Polynomials = append(out.Polynomials, coeff)
	}
	return out, nil
}
