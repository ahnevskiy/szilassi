package polygon

import (
	"bytes"
	"errors"
	"image/png"
	"math"
	"math/rand"
	"slices"
	"testing"
)

func TestGenerate(t *testing.T) {
	for seed := int64(0); seed < 100; seed++ {
		generate := func() Polygon {
			p, err := Generate(rand.New(rand.NewSource(seed)), 6, 12, 1000)
			if err != nil {
				t.Fatalf("seed %d: %v", seed, err)
			}
			return p
		}
		p := generate()
		if len(p) != 6 || !slices.Equal(p, generate()) {
			t.Fatalf("seed %d: expected the same six vertices", seed)
		}
		for i, a := range p {
			b, c := p[(i+1)%len(p)], p[(i+2)%len(p)]
			if a.X < 0 || a.Y < 0 || a.X >= 12 || a.Y >= 12 || a.Z != 0 || collinear(a, b, c) {
				t.Fatalf("seed %d: invalid vertex or straight angle in %v", seed, p)
			}
			for j := i + 2; j < len(p); j++ {
				if i == 0 && j == len(p)-1 {
					continue
				}
				if (Segment{a, b}).IntersectsClosed(Segment{p[j], p[(j+1)%len(p)]}) {
					t.Fatalf("seed %d: edges %d and %d touch in %v", seed, i, j, p)
				}
			}
		}
	}
}

func TestHexagonMatchesGenerate(t *testing.T) {
	for _, size := range []int{17, 65, 257} {
		a := rand.New(rand.NewSource(20261227))
		b := rand.New(rand.NewSource(20261227))
		for i := 0; i < 1000; i++ {
			got, ok := Hexagon(a, size)
			want, err := Generate(b, 6, size, 1)
			if ok != (err == nil) || ok && !slices.Equal(got[:], want) {
				t.Fatalf("size %d trial %d: got %v, %v; want %v, %v", size, i, got, ok, want, err)
			}
			if a.Int63() != b.Int63() {
				t.Fatalf("size %d trial %d consumed a different number of draws", size, i)
			}
		}
	}
}

func TestHexagonRejection(t *testing.T) {
	for _, size := range []int{-1, 0, 1, 2, math.MaxInt} {
		if _, ok := Hexagon(nil, size); ok {
			t.Fatalf("accepted invalid size %d", size)
		}
	}
	rng := rand.New(constantSource{})
	if n := testing.AllocsPerRun(100, func() {
		if _, ok := Hexagon(rng, 65); ok {
			t.Fatal("accepted repeated point")
		}
	}); n != 0 {
		t.Fatalf("rejected hexagon allocated %g objects", n)
	}
}

func TestAppendAndClose(t *testing.T) {
	chain := Polygon{xy(0, 0), xy(4, 0), xy(4, 4)}
	for _, q := range []Point{xy(4, 4), xy(4, 3), xy(0, 0), xy(2, 0), xy(2, -1)} {
		if chain.canAppend(q) {
			t.Fatalf("invalid extension to %v", q)
		}
	}
	for _, tt := range []struct {
		name string
		p    Polygon
		want bool
	}{
		{"triangle", chain, true},
		{"concave", Polygon{xy(0, 0), xy(4, 0), xy(1, 1), xy(0, 4)}, true},
		{"straight at last", Polygon{xy(0, 0), xy(4, 0), xy(4, 4), xy(2, 2)}, false},
		{"straight at first", Polygon{xy(0, 0), xy(4, 0), xy(4, 4), xy(-1, 0)}, false},
		{"crossing", Polygon{xy(0, 0), xy(4, 0), xy(0, 4), xy(4, 4)}, false},
		{"touch", Polygon{xy(0, 0), xy(0, 4), xy(2, 2), xy(2, 4), xy(4, 4)}, false},
	} {
		t.Run(tt.name, func(t *testing.T) {
			if tt.p.canClose() != tt.want {
				t.Fatalf("unexpected closure result for %v", tt.p)
			}
		})
	}
}

func TestGenerateRejectsInvalidInput(t *testing.T) {
	for _, tt := range []struct{ count, size, attempts int }{
		{0, 10, 1}, {2, 10, 1}, {6, 1, 1}, {6, 0, 1}, {6, -1, 1}, {5, 2, 1}, {6, 10, 0},
	} {
		if _, err := Generate(rand.New(rand.NewSource(42)), tt.count, tt.size, tt.attempts); err == nil {
			t.Errorf("accepted invalid parameters %+v", tt)
		}
	}
}

// A constant source keeps proposing the first vertex. Retries must stop.
type constantSource struct{}

func (constantSource) Int63() int64 { return 0 }
func (constantSource) Seed(int64)   {}

func TestGenerateStopsRetrying(t *testing.T) {
	if _, err := Generate(rand.New(constantSource{}), 3, 10, 2); err == nil {
		t.Fatal("expected to exhaust the attempt budget")
	}
}

type failingWriter struct{ err error }

func (w failingWriter) Write([]byte) (int, error) { return 0, w.err }

func TestWritePNG(t *testing.T) {
	p := Polygon{xy(1, 1), xy(7, 1), xy(7, 7)}
	var data bytes.Buffer
	if err := p.WritePNG(&data, 10); err != nil {
		t.Fatal(err)
	}
	img, err := png.Decode(&data)
	if err != nil {
		t.Fatal(err)
	}
	if img.Bounds().Dx() != 10 || img.Bounds().Dy() != 10 {
		t.Fatalf("unexpected image bounds: %v", img.Bounds())
	}
	if r, g, b, _ := img.At(4, 4).RGBA(); r != 0 || g != 0 || b != 65535 {
		t.Fatal("missing blue closing edge")
	}
	want := errors.New("write failure")
	if err := p.WritePNG(failingWriter{want}, 10); !errors.Is(err, want) {
		t.Fatalf("expected writer error, got %v", err)
	}
}
