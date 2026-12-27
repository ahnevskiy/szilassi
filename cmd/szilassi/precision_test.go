package main

import (
	"math"
	"math/big"
	"testing"
)

func TestCompareWideCoordinates(t *testing.T) {
	// Include cross products with equal signed high words, low words on
	// opposite sides of 2^63, and equal fractions in different scales.
	coords := [][2]int64{
		{0, 1}, {1, 3}, {2, 6}, {1 << 32, 1 << 31}, {1<<32 - 1, 1 << 31},
		{118747255799808, 463856467968}, {118747255799807, 463856467968},
		{math.MaxInt64, math.MaxInt64 - 1}, {math.MaxInt64 - 1, math.MaxInt64},
	}
	for _, v := range coords {
		coords = append(coords, [2]int64{-v[0], v[1]})
	}
	coords = append(coords, [2]int64{math.MinInt64, math.MaxInt64})
	for _, x := range coords {
		for _, y := range coords {
			want := big.NewRat(x[0], x[1]).Cmp(big.NewRat(y[0], y[1]))
			for axis := 0; axis < 3; axis++ {
				a, b := point{3: x[1]}, point{3: y[1]}
				a[axis], b[axis] = x[0], y[0]
				if got := compare(a, b, axis); got != want {
					t.Fatalf("axis %d: compare(%v, %v) = %d, want %d", axis, x, y, got, want)
				}
			}
		}
	}
}

func TestPlaneArithmeticLimits(t *testing.T) {
	maximum := plane{1536, 1536, 32768, 393216}
	for col, bound := range maximum {
		for _, sign := range []int64{-1, 1} {
			var p planes
			p[6][col] = sign * bound
			if err := p.checkWithin(maximum); err != nil {
				t.Fatal(err)
			}
			p[6][col] += sign
			if p.checkWithin(maximum) == nil {
				t.Fatalf("accepted out-of-range plane %v", p[6])
			}
		}
		for _, invalid := range []int64{math.MinInt64, bound + 1} {
			limits := maximum
			limits[col] = invalid
			if (planes{}).checkWithin(limits) == nil {
				t.Fatalf("accepted unsafe limits %v", limits)
			}
		}
	}
}

func TestWideScaledEmbedding(t *testing.T) {
	// Translate knownBase to the first quadrant and scale it and the
	// slopes separately. This preserves the embedding by an affine map.
	for _, tc := range []struct {
		scale, tilt int64
		limits      plane
	}{
		{10, 6, plane{384, 384, 3840, 24576}},
		{42, 14, plane{1536, 1536, 32768, 393216}},
	} {
		base := knownBase
		for j, q := range base {
			base[j] = [2]int64{(q[0] + 1) * tc.scale, (q[1] + 3) * tc.scale}
		}
		k := tc.tilt
		p := base.lift(slopes{k, -3 * k, -9 * k, k, -3 * k, -9 * k})
		if p.checkBounds() == nil {
			t.Fatal("historical bounds should still reject the scaled embedding")
		}
		if _, status := p.classifyWithin(tc.limits); status != success {
			t.Fatalf("scale %d: %s", tc.scale, status)
		}
	}
}
