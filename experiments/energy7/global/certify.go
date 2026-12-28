// Finite inequality certificate for branch 07.1. No input and no
// floating point arithmetic. Run: go run certify.go [-alt].
// All upper bounds below are for NONNEGATIVE quantities.
package main

import (
	"fmt"
	"os"
)

const N int64 = 21 * 32768
const S int64 = 100000000

type span struct{ l, h int64 }
type box [5]span

var si [N/2 + 1]span

func mn(a, b int64) int64 {
	if a < b {
		return a
	}
	return b
}
func mx(a, b int64) int64 {
	if a > b {
		return a
	}
	return b
}
func ab(a int64) int64 { return mx(a, -a) }
func up(a, b int64) int64 {
	if a < 0 || b <= 0 {
		panic("ceil")
	}
	return (a + b - 1) / b
}
func low(a, b int64) int64       { return a * b / S }
func high(a, b int64) int64      { return up(a*b, S) }
func plus(a, b span) span        { return span{a.l + b.l, a.h + b.h} }
func minus(a, b span) span       { return span{a.l - b.h, a.h - b.l} }
func sym(a span) span            { return span{-a.h, -a.l} }
func twice(a span) span          { return plus(a, a) }
func meet(a, b span) span        { return span{mx(a.l, b.l), mn(a.h, b.h)} }
func point(x int64) span         { return span{x, x} }
func near(a span, k int64) int64 { v := mx(0, mx(a.l-k, k-a.h)); return v * v }

// Integer square root. Invariant: lo^2 <= x < hi^2.
func root(x int64) int64 {
	lo, hi := int64(0), 2*N
	if x < 0 || x >= hi*hi {
		panic("root")
	}
	for hi-lo > 1 {
		m := (lo + hi) / 2
		if m*m <= x {
			lo = m
		} else {
			hi = m
		}
	}
	return lo
}

// For 0<=z<=pi/2 the Taylor sums through powers 15 and 17
// enclose sin(z). Horner factors lie between zero and one.
func tables() {
	for i := int64(0); i <= N/2; i++ {
		x, y := 314159265*i/N, up(314159266*i, N)
		u, v := low(x, x), high(y, y)
		lo, hi := S, S
		// At k=8 the omitted last factor for the lower polynomial is 1.
		// Compute both nested intervals, then use the odd/even truncations.
		for k := int64(8); k >= 1; k-- {
			d := 2 * k * (2*k + 1)
			lo, hi = S-up(v*hi, d*S), S-u*lo/(d*S)
			if k == 8 {
				hi = S
			}
			if lo < 0 || hi > S || lo > hi {
				panic("Taylor")
			}
		}
		si[i] = span{low(x, lo), mn(S, high(y, hi))}
	}
}

// Sine of pi times an interval in [0,1] in units 1/N.
func sn(a span) span {
	if a.l < 0 || a.h > N || a.h < a.l {
		panic("sine")
	}
	j := mn(a.l, N-a.h)
	k := mn(N/2, mn(a.h, N-a.l))
	return span{si[j].l, si[k].h}
}

var skipped, passed, branches, deepest int64
var histogram [90]int64
var alternate bool

// Every variable has scale N. Code 1 for outside, 2 for strict success.
func check(q box) int {
	m, x, h, d, e := q[0], q[1], q[2], q[3], q[4]
	z := 8*(near(x, 0)+near(d, 0)+near(e, 0)) + 16*near(h, 0)
	r4 := 4*N*N/21 - 3*near(m, N/3) - z
	if r4 <= 0 {
		return 1
	}
	del := root(7*near(m, N/7)+z) / 2
	mu := mn(N/7, mn(m.h-del, up(r4, 4*(m.l+del))))
	if mu <= 0 {
		panic("mu")
	}
	L := span{(N - m.h) / 2, (N - m.l + 1) / 2}
	D := span{(N + m.l) / 4, (N + m.h + 3) / 4}
	core := span{N * 134 / 1000, (N*533 + 999) / 1000}
	pair := span{N * 414 / 1000, (N*919 + 999) / 1000}
	a := meet(plus(plus(D, h), d), core)
	t := meet(minus(plus(D, h), d), core)
	u := meet(plus(minus(D, h), e), core)
	b := meet(minus(minus(D, h), e), core)
	X := meet(plus(L, x), core)
	Y := meet(minus(L, x), core)
	au := meet(plus(twice(D), plus(d, e)), pair)
	for _, v := range [...]span{a, t, u, b, X, Y, au} {
		if v.h < v.l {
			return 1
		}
	}
	p := up(r4, 8*a.l)
	R := span{a.l, mn(a.h+p, N*552/1000+1)}
	sa, st, su, sb, sx, sau, sr := sn(a), sn(t), sn(u), sn(b), sn(X), sn(au), sn(R)
	sm := sn(m)
	omega := plus(twice(h), x)
	co := si[N/2-mn(N*268/1000+1, mx(ab(omega.l), ab(omega.h)))].l
	// C < 8a/(9 mu) and C p < 2/9.
	good := func(num, den int64) bool {
		return 9*num*mu < 8*a.l*den && 9*num*p < 2*N*den
	}
	for endpoint := 0; endpoint < 2; endpoint++ {
		l, j, s0 := X, Y, meet(plus(t, X), pair)
		if endpoint == 1 {
			l = meet(minus(L, twice(h)), span{N * 81 / 1000, N*586/1000 + 1})
			j = meet(plus(L, twice(h)), span{N * 81 / 1000, N*586/1000 + 1})
			s0 = minus(point(N), a)
		}
		if l.h < l.l || j.h < j.l || s0.h < s0.l {
			return 1
		}
		sl, sj := sn(l), sn(j)
		num0 := high(high(sx.h, su.h), sm.h)
		den0 := low(low(sl.l, sj.l), low(sau.l, sr.l))
		if !good(num0, den0) {
			return 0
		}
		sr2 := sn(span{s0.l - p, s0.h})
		z := up(sa.h*sb.h, sj.l) + up(su.h*st.h, sl.l) - low(co, sau.l)
		if z > 0 {
			num1 := high(sx.h, z)
			den1 := low(sa.l, low(sau.l, sr2.l))
			if !good(num1, den1) {
				return 0
			}
		}
	}
	return 2
}
func visit(q box, depth int64) {
	if depth > deepest {
		deepest = depth
	}
	switch check(q) {
	case 1:
		skipped++
		return
	case 2:
		passed++
		histogram[depth]++
		return
	}
	weights := [5]int64{4, 5, 8, 4, 4}
	if alternate {
		weights = [5]int64{5, 4, 7, 5, 3}
	}
	idx := -1
	var width int64
	for i, v := range q {
		w := (v.h - v.l) * weights[i]
		if w > width {
			width = w
			idx = i
		}
	}
	if idx < 0 || q[idx].h-q[idx].l <= 1 {
		panic(fmt.Sprint("unresolved ", q))
	}
	m := (q[idx].l + q[idx].h) / 2
	a, b := q, q
	a[idx].h = m
	b[idx].l = m
	branches++
	visit(a, depth+1)
	visit(b, depth+1)
}
func main() {
	alternate = len(os.Args) == 2 && os.Args[1] == "-alt"
	tables()
	full := func(k int64) span { return span{-k, k} }
	q := box{{N * 8 / 100, N * 59 / 100}, full(N * 16 / 100), full(N * 11 / 100), full(N * 16 / 100), full(N * 16 / 100)}
	if alternate {
		q = box{{N * 7 / 100, N * 60 / 100}, full(N / 6), full(N / 8), full(N / 6), full(N / 6)}
	}
	visit(q, 0)
	fmt.Println("success  outside", skipped, "certified", passed, "splits", branches, "depth", deepest)
	fmt.Println(histogram[:deepest+1])
}
