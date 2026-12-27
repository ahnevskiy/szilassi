package main

import (
	"math/rand"
	"runtime"
	"testing"

	"github.com/ahnevskiy/szilassi/internal/polygon"
)

// Keep the original variable-divisor draw as an oracle, including rejections.
type referenceCounter uint64

func (r *referenceCounter) Intn(n int) int {
	d := uint32(n)
	for {
		v := uint32(mix64(uint64(*r)+0x9e3779b97f4a7c15) >> 32)
		*r++
		if v >= (-d)%d {
			return int(v % d)
		}
	}
}

func TestCounterReduction(t *testing.T) {
	// mix64(0) = 0. Force the first word below the cutoff for the three
	// production divisors, a rare case that a random test can easily miss.
	const zeroWord = uint64(1<<64 - 0x9e3779b97f4a7c15)
	for _, n := range []int{65, 121, 257, 17, 1, 256} {
		a, b := trialCounter(zeroWord), referenceCounter(zeroWord)
		for i := range 10000 {
			got, want := a.Intn(n), b.Intn(n)
			if got != want || uint64(a) != uint64(b) {
				t.Fatalf("n=%d draw=%d: %d / %d, state %d / %d", n, i, got, want, a, b)
			}
			if i == 0 && n%2 == 1 && n != 1 && uint64(a) != zeroWord+2 {
				t.Fatalf("n=%d: rejection did not consume exactly two words", n)
			}
		}
	}
}

// Replay whole samples with the previous draw order, reference counter,
// all fourteen Cramer intersections, and uncached edge tests.
func TestSearchEquivalentToDirect(t *testing.T) {
	for _, name := range []string{"historical", "standard", "high"} {
		p, err := newProfile(name, -31)
		if err != nil {
			t.Fatal(err)
		}
		w := searchWorker{p: p}
		rng := rand.New(rand.NewSource(p.Seed))
		faces := hexagons()
		for i := 1; i <= 3000; i++ {
			want := sample{Series: "C", Index: i}
			var q [6]polygon.Point
			var ok bool
			var d *historicalDraw
			if name == "historical" {
				want.ContourSeed, want.Tilts = draw(rng)
				d = &historicalDraw{want.ContourSeed, want.Tilts}
				q, ok = polygon.Hexagon(rand.New(rand.NewSource(want.ContourSeed)), p.Grid)
			} else {
				r := referenceCounter((uint64(i-1) << 32) + mix64(uint64(p.Seed)))
				for j := range want.Tilts {
					want.Tilts[j] = int64(r.Intn(p.Levels) - p.Levels/2)
				}
				q, ok = polygon.Hexagon(&r, p.Grid)
			}
			expected := noContour
			if ok {
				want.Contour = orientedBase(q[:])
				want.Planes = want.Contour.lift(want.Tilts)
				_, expected = classifyDirect(want.Planes, &faces)
			}
			got, status := w.candidate(i, d)
			if status != expected || got != want {
				t.Fatalf("%s C:%d: %s vs %s or sample changed", name, i, status, expected)
			}
		}
	}
}

func BenchmarkProfileBatch(b *testing.B) {
	for _, name := range []string{"historical", "standard", "high"} {
		b.Run(name, func(b *testing.B) {
			p, err := newProfile(name, 0)
			if err != nil {
				b.Fatal(err)
			}
			const n = 100000
			for range b.N {
				p.batch(n, runtime.GOMAXPROCS(0))
			}
			b.ReportMetric(float64(n)*float64(b.N)/b.Elapsed().Seconds(), "trials/s")
		})
	}
}
