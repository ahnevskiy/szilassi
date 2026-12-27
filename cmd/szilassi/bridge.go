package main

// Exploratory certificate, separate from the predeclared atlas.
// The two endpoints are in the same affine chart after a change of
// face labels. Use exact rational determinants in this larger chart.
import (
	"encoding/json"
	"fmt"
	"math/big"
	"math/bits"
	"os"
	"path/filepath"
	"slices"
)

type rationalRow [4]*big.Rat
type chart [7]rationalRow
type transition struct {
	Start         string                `json:"start"`
	End           string                `json:"end"`
	OldFaceForNew [7]int                `json:"oldFaceForNew"`
	Negate        int                   `json:"negate"`
	Vertices      [4]string             `json:"vertices"`
	Volumes       [2]*big.Rat           `json:"signedSixVolumes"`
	Rows          [2]chart              `json:"chartRows"`
	Coefficients  map[string][]*big.Rat `json:"coefficients"`
}

// Determinants of the first n rows and columns, n <= 4.
func rationalDet(matrix []rationalRow) *big.Rat {
	if len(matrix) == 1 {
		return new(big.Rat).Set(matrix[0][0])
	}
	d := new(big.Rat)
	for i, row := range matrix {
		var rest [3]rationalRow
		copy(rest[:], matrix[:i])
		copy(rest[i:], matrix[i+1:])
		q := rationalDet(rest[:len(matrix)-1])
		q.Mul(q, row[len(matrix)-1])
		if (i+len(matrix)-1)%2 == 0 {
			d.Add(d, q)
		} else {
			d.Sub(d, q)
		}
	}
	return d
}

// Coordinates relative to the tetrahedron. Divide each plane equation by
// the maximum absolute value it takes at the four anchors (a positive scale).
func inChart(p planes, indices [4]int) (chart, *big.Rat, error) {
	var result chart
	if err := p.checkBounds(); err != nil {
		return result, nil, err
	}
	v, outcome := p.classify()
	if outcome != success {
		return result, nil, fmt.Errorf("endpoint: %s", outcome)
	}
	var vectors [3]rationalRow
	for i, idx := range indices[1:] {
		a, b := v[idx], v[indices[0]]
		for j := 0; j < 3; j++ {
			vectors[i][j] = big.NewRat(a[j]*b[3]-b[j]*a[3], a[3]*b[3])
		}
	}
	volume := rationalDet(vectors[:])
	if volume.Sign() == 0 {
		return result, nil, fmt.Errorf("coplanar anchors")
	}
	for f, row := range p {
		var values rationalRow
		scale := new(big.Rat)
		for j, idx := range indices {
			values[j] = big.NewRat(row.side(v[idx]), v[idx][3])
			if a := new(big.Rat).Abs(values[j]); a.Cmp(scale) > 0 {
				scale = a
			}
		}
		for j := 0; j < 3; j++ {
			diff := new(big.Rat).Sub(values[j+1], values[0])
			result[f][j] = diff.Quo(diff, scale)
		}
		result[f][3] = new(big.Rat).Neg(values[0])
		result[f][3].Quo(result[f][3], scale)
	}
	return result, volume, nil
}

// Coefficients of t^k(1-t)^(d-k), including the binomial factors.
func mixedSigns(m minor, left, right chart) ([]*big.Rat, error) {
	terms := make([]*big.Rat, m.n+1)
	for i := range terms {
		terms[i] = new(big.Rat)
	}
	for mask := 0; mask < 1<<m.n; mask++ {
		var matrix [4]rationalRow
		for i, idx := range m.rows[:m.n] {
			matrix[i] = left[idx]
			if mask&(1<<i) != 0 {
				matrix[i] = right[idx]
			}
		}
		value := rationalDet(matrix[:m.n])
		if m.n == 4 {
			value.Neg(value)
		} // (A,B,C,-D)
		k := bits.OnesCount(uint(mask))
		terms[k].Add(terms[k], value)
	}
	for _, c := range terms {
		if c.Sign()*terms[0].Sign() != 1 {
			return nil, fmt.Errorf("inconclusive mixed coefficients for %s", m.label())
		}
	}
	return terms, nil
}

func bridge(p planes) (transition, error) {
	result := transition{Start: "ref:1", End: "C:65952",
		OldFaceForNew: [7]int{3, 2, 5, 1, 6, 4, 0}, Negate: 4,
		Vertices:     [4]string{"124", "145", "235", "256"},
		Coefficients: map[string][]*big.Rat{}}
	perm := result.OldFaceForNew
	for _, v := range triples {
		w := [3]int{perm[v[0]], perm[v[1]], perm[v[2]]}
		slices.Sort(w[:])
		if !slices.Contains(triples[:], w) {
			return result, fmt.Errorf("not a scheme automorphism")
		}
	}
	var q planes
	for i, idx := range perm {
		q[i] = p[idx]
	}
	for j, c := range q[result.Negate] {
		q[result.Negate][j] = -c
	}
	var anchors [4]int
	for i, label := range result.Vertices {
		idx := slices.IndexFunc(triples[:], func(t [3]int) bool { return fmt.Sprintf("%d%d%d", t[0], t[1], t[2]) == label })
		if idx < 0 {
			return result, fmt.Errorf("unknown anchor %s", label)
		}
		anchors[i] = idx
	}
	for i, endpoint := range []planes{controls()["ref:1"], q} {
		c, d, err := inChart(endpoint, anchors)
		if err != nil {
			return result, err
		}
		result.Rows[i] = c
		result.Volumes[i] = d
	}
	if result.Volumes[0].Sign() != result.Volumes[1].Sign() {
		return result, fmt.Errorf("orientation mismatch")
	}
	for _, m := range minors {
		values, err := mixedSigns(m, result.Rows[0], result.Rows[1])
		if err != nil {
			return result, err
		}
		result.Coefficients[m.label()] = values
	}
	return result, nil
}

func buildBridge(dir string) error {
	raw, err := os.ReadFile(filepath.Join(dir, "solutions.json"))
	if err != nil {
		return err
	}
	var models []sample
	if err := json.Unmarshal(raw, &models); err != nil {
		return err
	}
	for _, s := range models {
		if s.Series != "C" || s.Index != 65952 {
			continue
		}
		proof, err := bridge(s.Planes)
		if err != nil {
			return err
		}
		fmt.Printf("Bridge %s -> %s: %d certified polynomials\n", proof.Start, proof.End, len(proof.Coefficients))
		return writeJSON(filepath.Join(dir, "bridge.json"), proof)
	}
	return fmt.Errorf("C:65952 missing from solutions")
}
