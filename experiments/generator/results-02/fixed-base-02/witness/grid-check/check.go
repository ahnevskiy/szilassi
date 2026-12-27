// Exact maximization of the four constraints at C:15634. No tests on
// other contours or random trials. Run grid-check/runner.py for the report.
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"
)

type Vec [6]int64
type Scan struct {
	N         int64    `json:"N"`
	Relaxed   bool     `json:"relaxedAB"`
	Triples   int64    `json:"triples"`
	RejectD   int64    `json:"infeasibleD"`
	RejectC   int64    `json:"infeasibleCafterD"`
	RejectA   int64    `json:"infeasibleAafterDC"`
	Evaluated int64    `json:"evaluatedB"`
	Feasible  int64    `json:"feasibleTriples"`
	Max       int64    `json:"maxB"`
	At        Vec      `json:"maximizer"`
	Values    [4]int64 `json:"ABCD"`
	First     *Vec     `json:"firstFeasible,omitempty"`
	MinB      int64    `json:"requiredB"`
}

func floorDiv(n, d int64) int64 {
	if d <= 0 {
		panic("expected positive divisor")
	}
	q := n / d
	if n%d < 0 {
		q--
	}
	return q
}
func ceilDiv(n, d int64) int64 { return -floorDiv(-n, d) }

func evaluate(k Vec) [4]int64 {
	x, y, z, l, m, n := k[0], k[1], k[2], k[3], k[4], k[5]
	return [4]int64{-23040*x + 58448*y - 75308*z + 1407*n,
		156*z - 2496*l + 2664*m - 259*n, 5*x + 3*l + 2*m, -22*y + 28*z - 9*m}
}

func scan(N int64, relaxed bool) Scan {
	need := int64(1)
	if relaxed {
		need = 0
	}
	out := Scan{N: N, Relaxed: relaxed, MinB: need}
	// Bounds are tiny relative to int64. Avoid accidental oversized invocations.
	if N < 1 || N > 10000 {
		panic("unsupported N")
	}
	for y := -N; y <= N; y++ {
		for z := -N; z <= N; z++ {
			m := min(N, floorDiv(-22*y+28*z-1, 9)) // largest k5 allowed by D
			for x := -N; x <= N; x++ {
				out.Triples++
				if m < -N {
					out.RejectD++
					continue
				}
				l := max(-N, ceilDiv(1-5*x-2*m, 3)) // smallest k4 allowed by C
				if l > N {
					out.RejectC++
					continue
				}
				n := max(-N, ceilDiv(need+23040*x-58448*y+75308*z, 1407))
				if n > N {
					out.RejectA++
					continue
				}
				b := 156*z - 2496*l + 2664*m - 259*n
				out.Evaluated++
				if out.Evaluated == 1 || b > out.Max {
					out.At = Vec{x, y, z, l, m, n}
					out.Max = b
				}
				if b >= need {
					out.Feasible++
					if out.First == nil {
						out.First = &Vec{x, y, z, l, m, n}
					}
				}
			}
		}
	}
	out.Values = evaluate(out.At)
	size := 2*N + 1
	if out.Triples != size*size*size || out.Triples != out.RejectD+out.RejectC+out.RejectA+out.Evaluated ||
		out.Evaluated == 0 || out.Values[1] != out.Max || out.Values[0] < need || out.Values[2] <= 0 || out.Values[3] <= 0 ||
		(out.Max >= need) != (out.Feasible > 0) {
		panic("invalid scan")
	}
	return out
}

func checkArithmetic() {
	for _, d := range []int64{3, 9, 1407} {
		for n := int64(-10000); n <= 10000; n++ {
			a, b := floorDiv(n, d), ceilDiv(n, d)
			if !(a*d <= n && n < (a+1)*d && (b-1)*d < n && n <= b*d) {
				panic("rounded division")
			}
		}
	}
	// Independent six-dimensional exhaustive checks on small symmetric boxes.
	for N := int64(1); N <= 4; N++ {
		for _, relaxed := range []bool{false, true} {
			report := scan(N, relaxed)
			var k Vec
			best, seen := int64(0), false
			count := map[[3]int64]bool{}
			var visit func(int)
			visit = func(pos int) {
				if pos != 6 {
					for i := -N; i <= N; i++ {
						k[pos] = i
						visit(pos + 1)
					}
					return
				}
				f := evaluate(k)
				if f[0] < report.MinB || f[2] <= 0 || f[3] <= 0 {
					return
				}
				if !seen || f[1] > best {
					best = f[1]
					seen = true
				}
				if f[1] >= report.MinB {
					count[[3]int64{k[0], k[1], k[2]}] = true
				}
			}
			visit(0)
			if !seen || best != report.Max || int64(len(count)) != report.Feasible {
				panic("direct cross-check")
			}
		}
	}
}

func main() {
	checkArithmetic()
	rows := []Scan{}
	for _, s := range os.Args[1:] {
		n, err := strconv.ParseInt(s, 10, 64)
		if err != nil || n == 0 {
			panic(fmt.Sprintf("use N for strict, -N for relaxed, got %q", s))
		}
		relaxed := n < 0
		if relaxed {
			n = -n
		}
		rows = append(rows, scan(n, relaxed))
	}
	if err := json.NewEncoder(os.Stdout).Encode(rows); err != nil {
		panic(err)
	}
}
