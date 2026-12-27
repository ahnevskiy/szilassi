package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"math"
	"math/rand"
	"os"
	"path/filepath"
	"runtime"
	"slices"
	"strconv"
	"strings"
	"time"

	"github.com/ahnevskiy/szilassi/internal/polygon"
)

const (
	noContour = "contour_failed"
	singular  = "singular_triple"
	incidence = "fourth_plane"
	crossed   = "self_intersection"
	contact   = "extra_contact"
	success   = "embedded"
)

var outcomes = []string{noContour, singular, incidence, crossed, contact, success}

// The historical experiments, atlas and deformation certificates retain
// their original, tighter bounds.
var legacyPlaneLimits = plane{96, 96, 192, 1536}

func (p planes) checkBounds() error {
	return p.checkWithin(legacyPlaneLimits)
}

// For grid coordinates in [0,L] and |k| <= K, lift has column bounds
// (6L, 6L, KL, 6L²): the last column uses a 2×2 determinant of endpoints.
// At L=256, K=128 the six-term determinant bounds give |W| <= 463856467968,
// |X|, |Y| <= L·max|W| and |Z| <= 5566277615616. The four terms of side
// total at most 4·6L²·max|W| = 729583139634020352 in absolute value.
func (p planes) checkWithin(limits plane) error {
	for j, maxValue := range (plane{1536, 1536, 32768, 393216}) {
		if limits[j] < 0 || limits[j] > maxValue {
			return fmt.Errorf("unsafe plane limit for column %d: %d", j, limits[j])
		}
	}
	for i, row := range p {
		for j, x := range row {
			if x < -limits[j] || x > limits[j] {
				return fmt.Errorf("plane %d column %d exceeds exact arithmetic bounds", i, j)
			}
		}
	}
	return nil
}

// Exactly four planes are external to each vertex. Each test names the
// four external evaluations needed for two nonadjacent sides of a face.
// Build the 7 × 9 tests once, preserving the original traversal order.
var externalFaces, crossingTests = makeSideTests()

func makeSideTests() (outside [14][4]uint8, tests [63][4]uint8) {
	var slot [14][7]uint8
	for v, t := range triples {
		n := 0
		for f := range 7 {
			if !slices.Contains(t[:], f) {
				outside[v][n] = uint8(f)
				slot[v][f] = uint8(4*v + n)
				n++
			}
		}
	}
	n := 0
	for f := range edge {
		for i, ab := range edge[f] {
			if i == f {
				continue
			}
			a, b := ab[0], ab[1]
			for j := i + 1; j < len(edge); j++ {
				c, d := edge[f][j][0], edge[f][j][1]
				if j == f || a == c || a == d || b == c || b == d {
					continue
				}
				tests[n] = [4]uint8{slot[a][j], slot[b][j], slot[c][i], slot[d][i]}
				n++
			}
		}
	}
	if n != len(tests) {
		panic("incomplete set of nonadjacent edge pairs")
	}
	return outside, tests
}

func (p planes) classify() (vertices, string) {
	return p.classifyWithin(legacyPlaneLimits)
}

func (p planes) classifyWithin(limits plane) (vertices, string) {
	var v vertices
	status := p.classifyInto(limits, nil, &v)
	if status != success {
		return vertices{}, status
	}
	return v, status
}

// A non-nil base must be the simple, oriented Hexagon contour used to
// construct p via lift. Arbitrary planes always take the full path above.
// The caller may use v only on success.
func (p *planes) classifyInto(limits plane, base *baseHex, v *vertices) string {
	if err := p.checkWithin(limits); err != nil {
		panic(err)
	}
	// Each consecutive pair of contour edges has a nonzero turn, so
	// its shared endpoint uniquely solves its triple with plane 0.
	first := 0
	if base != nil {
		for i, q := range base {
			v[i] = point{q[0], q[1], 0, 1}
		}
		first = len(base)
	}
	for n := first; n < len(triples); n++ {
		t := triples[n]
		v[n] = intersect(p[t[0]], p[t[1]], p[t[2]])
		if v[n][3] == 0 {
			return singular
		}
	}
	// For nonadjacent edges neither endpoint belongs to the other edge's
	// supporting plane. All four signs are available after the incidence
	// check. Opposite signs on both segments mean a proper crossing.
	var signs [14 * 4]uint8
	for n, faces := range externalFaces {
		for k, f := range faces {
			s := p[f].side(v[n])
			if s == 0 {
				return incidence
			}
			signs[4*n+k] = uint8(uint64(s) >> 63)
		}
	}
	pairs := crossingTests[:]
	if base != nil {
		pairs = pairs[9:] // The contour already passed the nine pairs of face 0.
	}
	for _, t := range pairs {
		ab := signs[t[0]] ^ signs[t[1]]
		cd := signs[t[2]] ^ signs[t[3]]
		if ab&cd != 0 {
			return crossed
		}
	}
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if !p.validPair(v, i, j) {
				return contact
			}
		}
	}
	return success
}

type baseHex [6][2]int64
type slopes [6]int64

var knownBase = baseHex{{1, 3}, {0, 3}, {-1, 2}, {-1, -3}, {0, -3}, {1, -2}}

func (base baseHex) lift(k slopes) planes {
	p := planes{{0, 0, 1, 0}}
	for i, q := range base {
		prev := base[(i+5)%6]
		a, b := q[1]-prev[1], prev[0]-q[0]
		m := max(a, -a, b, -b)
		p[i+1] = plane{6 * a, 6 * b, k[i] * m, 6 * (a*q[0] + b*q[1])}
	}
	return p
}

type sample struct {
	Series      string  `json:"series"`
	Index       int     `json:"index"`
	Planes      planes  `json:"planes"`
	Contour     baseHex `json:"contour"`
	Tilts       slopes  `json:"tilts"`
	ContourSeed int64   `json:"contourSeed,string,omitempty"`
}

// Keep the first corner fixed when correcting the winding of face 0.
func orientedBase(q []polygon.Point) (base baseHex) {
	area := 0
	for i, v := range q {
		base[i] = [2]int64{int64(v.X), int64(v.Y)}
		u := q[(i+5)%6]
		area += u.X*v.Y - u.Y*v.X
	}
	if area < 0 {
		slices.Reverse(base[1:])
	}
	return base
}

func draw(rng *rand.Rand) (int64, slopes) {
	seed := rng.Int63()
	var k slopes
	for i := range k {
		k[i] = int64(rng.Intn(25) - 12)
	}
	return seed, k
}

func candidate(series string, index int, rng *rand.Rand) (sample, string) {
	seed, k := draw(rng)
	s := sample{Series: series, Index: index, ContourSeed: seed, Tilts: k}
	switch series {
	case "A":
		copy(s.Tilts[3:], k[:3])
		s.Contour = knownBase
	case "B":
		s.Contour = knownBase
	case "C":
		q, err := polygon.Generate(rand.New(rand.NewSource(seed)), 6, 17, 1)
		if err != nil {
			return s, noContour
		}
		s.Contour = orientedBase(q)
	default:
		panic("unknown series")
	}
	s.Planes = s.Contour.lift(s.Tilts)
	_, outcome := s.Planes.classify()
	return s, outcome
}

type proportion struct {
	Count  int     `json:"count"`
	Trials int     `json:"trials"`
	Rate   float64 `json:"rate"`
	Low    float64 `json:"low95"`
	High   float64 `json:"high95"`
}

func wilson(hits, n int) *proportion {
	if n == 0 {
		return nil
	}
	x := float64(n)
	p := float64(hits) / x
	const z = 1.959963984540054
	mid := p + z*z/(2*x)
	margin := z * math.Sqrt((p*(1-p)+z*z/(4*x))/x)
	den := 1 + z*z/x
	low, high := max(0., (mid-margin)/den), min(1., (mid+margin)/den)
	if hits == 0 {
		low = 0
	}
	if hits == n {
		high = 1
	}
	return &proportion{hits, n, p, low, high}
}

type seriesStats struct {
	Series      string         `json:"series"`
	Counts      map[string]int `json:"counts"`
	All         *proportion    `json:"all"`
	Conditional *proportion    `json:"givenContour"`
	First       int            `json:"firstIndex,omitempty"`
	FirstNS     *int64         `json:"firstNs,omitempty"`
	TotalNS     int64          `json:"totalNs"`
}

func runSeries(name string, n int, seed int64) (seriesStats, []sample) {
	stat := seriesStats{Series: name, Counts: make(map[string]int)}
	for _, k := range outcomes {
		stat.Counts[k] = 0
	}
	var hits []sample
	rng := rand.New(rand.NewSource(seed))
	start := time.Now()
	for i := 1; i <= n; i++ {
		s, k := candidate(name, i, rng)
		stat.Counts[k]++
		if k == success {
			if len(hits) == 0 {
				stat.First = i
				elapsed := time.Since(start).Nanoseconds()
				stat.FirstNS = &elapsed
			}
			hits = append(hits, s)
		}
	}
	stat.TotalNS = time.Since(start).Nanoseconds()
	stat.All = wilson(len(hits), n)
	stat.Conditional = wilson(len(hits), n-stat.Counts[noContour])
	return stat, hits
}

type experimentReport struct {
	Seed     int64         `json:"seed"`
	Attempts int           `json:"attemptsPerSeries"`
	Go       string        `json:"go"`
	Platform string        `json:"platform"`
	Stats    []seriesStats `json:"stats"`
}

func writeJSON(path string, value any) error {
	b, err := json.MarshalIndent(value, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(b, '\n'), 0644)
}

// One object per line makes the array both streamable and easy to compare.
func writeArray[T any](path string, rows []T) error {
	file, err := os.Create(path)
	if err != nil {
		return err
	}
	defer file.Close()
	buf := bufio.NewWriter(file)
	buf.WriteString("[\n")
	for i, row := range rows {
		b, err := json.Marshal(row)
		if err != nil {
			return err
		}
		if i > 0 {
			buf.WriteString(",\n")
		}
		buf.Write(b)
	}
	buf.WriteString("\n]\n")
	return buf.Flush()
}

func runExperiment(dir, mode, trial string) error {
	n, seed, prefix := 100000, int64(20261227), ""
	switch mode {
	case "pilot":
		n, seed, prefix = 1000, 42, "pilot-"
	case "main":
	case "atlas", "bridge":
		if trial != "" {
			return fmt.Errorf("use -trial with pilot or main")
		}
		if mode == "bridge" {
			return buildBridge(dir)
		}
		return buildAtlas(dir)
	default:
		return fmt.Errorf("choose -experiment pilot, main, atlas or bridge")
	}
	if trial != "" {
		name, num, ok := strings.Cut(trial, ":")
		index, err := strconv.Atoi(num)
		if !ok || err != nil || index < 1 || index > n || !slices.Contains([]string{"A", "B", "C"}, name) {
			return fmt.Errorf("expected -trial A:1 to C:%d", n)
		}
		rng := rand.New(rand.NewSource(seed))
		for i := 1; i < index; i++ {
			draw(rng)
		}
		s, outcome := candidate(name, index, rng)
		return json.NewEncoder(os.Stdout).Encode(struct {
			Outcome string `json:"outcome"`
			Sample  sample `json:"sample"`
		}{outcome, s})
	}
	if err := os.MkdirAll(dir, 0755); err != nil {
		return err
	}
	report := experimentReport{Seed: seed, Attempts: n, Go: runtime.Version(), Platform: runtime.GOOS + "/" + runtime.GOARCH}
	var samples []sample
	for _, name := range []string{"A", "B", "C"} {
		stats, hits := runSeries(name, n, seed)
		report.Stats = append(report.Stats, stats)
		samples = append(samples, hits...)
		fmt.Printf("%s: %v, first=%d, total=%v\n", name, stats.Counts, stats.First, time.Duration(stats.TotalNS))
	}
	if err := writeArray(filepath.Join(dir, prefix+"solutions.json"), samples); err != nil {
		return err
	}
	return writeJSON(filepath.Join(dir, prefix+"summary.json"), report)
}
