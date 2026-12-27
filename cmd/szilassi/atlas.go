package main

import (
	"encoding/json"
	"fmt"
	"math/big"
	"os"
	"path/filepath"
	"slices"
	"strings"
)

// Permutations of the faces inducing automorphisms of the fourteen triples.
type permutation [14]int

func automorphisms() []permutation {
	indices := map[[3]int]int{}
	for i, t := range triples {
		indices[t] = i
	}
	var all []permutation
	order := [7]int{0, 1, 2, 3, 4, 5, 6}
	var walk func(int)
	walk = func(i int) {
		if i < 7 {
			for j := i; j < 7; j++ {
				order[i], order[j] = order[j], order[i]
				walk(i + 1)
				order[i], order[j] = order[j], order[i]
			}
			return
		}
		var perm permutation
		for k, v := range triples {
			t := [3]int{order[v[0]], order[v[1]], order[v[2]]}
			slices.Sort(t[:])
			n, found := indices[t]
			if !found {
				return
			}
			perm[k] = n
		}
		all = append(all, perm)
	}
	walk(0)
	return all
}

// A vertex and its three neighbors are affinely independent. Let N consist
// of the three opposite face normals. N times the edge basis is diagonal,
// with signed entries F_i(u_i). This gives orientation without large products.
func basisSign(p planes, v vertices, perm permutation) int {
	center := triples[perm[0]]
	var normals [3]plane
	sign := 1
	for i, idx := range [3]int{1, 5, 6} {
		u := perm[idx]
		for _, f := range center {
			if !slices.Contains(triples[u][:], f) {
				normals[i] = p[f]
				if p[f].side(v[u]) < 0 {
					sign = -sign
				}
			}
		}
	}
	if cramer(normals[0], normals[1], normals[2])[3] < 0 {
		sign = -sign
	}
	return sign
}

func squared(a, b point) *big.Rat {
	var sum big.Int
	for k := 0; k < 3; k++ {
		x := big.NewInt(a[k]*b[3] - b[k]*a[3])
		sum.Add(&sum, x.Mul(x, x))
	}
	den := big.NewInt(a[3] * b[3])
	return new(big.Rat).SetFrac(&sum, den.Mul(den, den))
}

// A complete squared-distance matrix up to a common positive scale
// determines the labelled shape up to similarity, including reflection.
// Minimize over relabellings. Count exact ties to find the symmetry order.
func shape(p planes, v vertices, group []permutation) (key, hand string, order int) {
	var dist [14][14]*big.Rat
	maxD := new(big.Rat)
	for i := range v {
		for j := i + 1; j < len(v); j++ {
			d := squared(v[i], v[j])
			dist[i][j] = d
			if maxD.Cmp(d) < 0 {
				maxD = d
			}
		}
	}
	var text [14][14]string
	for i := range v {
		for j := i + 1; j < len(v); j++ {
			q := new(big.Rat).Quo(dist[i][j], maxD).RatString()
			text[i][j] = q
			text[j][i] = q
		}
	}
	var best permutation
	compareMetric := func(a, b permutation) int {
		for i := range v {
			for j := i + 1; j < len(v); j++ {
				if cmp := strings.Compare(text[a[i]][a[j]], text[b[i]][b[j]]); cmp != 0 {
					return cmp
				}
			}
		}
		return 0
	}
	for i, g := range group {
		if i == 0 || compareMetric(g, best) < 0 {
			best = g
		}
	}
	for _, g := range group {
		if compareMetric(g, best) != 0 {
			continue
		}
		order++
		h := "+"
		if basisSign(p, v, g) < 0 {
			h = "-"
		}
		if hand == "" {
			hand = h
		} else if hand != h {
			hand = "both"
		}
	}
	var b strings.Builder
	for i := range v {
		for j := i + 1; j < len(v); j++ {
			b.WriteString(text[best[i]][best[j]])
			b.WriteByte(';')
		}
	}
	return b.String(), hand, order
}

type atlasNode struct {
	ID       string `json:"id"`
	Signs    string `json:"signs"`
	Shape    int    `json:"shape"`
	Hand     string `json:"hand"`
	Symmetry int    `json:"symmetryOrder"`
}

type pathAtlas struct {
	Controls      map[string]planes `json:"controls"`
	Order         []string          `json:"minorOrder"`
	Automorphisms int               `json:"automorphisms"`
	Nodes         []atlasNode       `json:"nodes"`
	Edges         []pathEdge        `json:"edges"`
	Rejected      []string          `json:"uncertified"`
}

func controls() map[string]planes {
	one := knownBase.lift(slopes{1, -3, -9, 1, -3, -9})
	two := knownBase.lift(slopes{2, -3, -9, 2, -3, -9})
	moved := two
	// x'=2x+y+1, y'=x+2y-1, z'=z. Clearing the denominator 3
	// also changes C; the base polygon is no longer fixed.
	for i := 1; i < 7; i++ {
		a, b, c, d := two[i][0], two[i][1], two[i][2], two[i][3]
		moved[i] = plane{2*a - b, 2*b - a, 3 * c, 3 * (d + a - b)}
	}
	return map[string]planes{"ref:1": one, "ref:2": two, "ref:moved": moved}
}

func makeAtlas(samples []sample) (pathAtlas, error) {
	group := automorphisms()
	out := pathAtlas{Controls: controls(), Automorphisms: len(group), Rejected: []string{}}
	for _, m := range minors {
		out.Order = append(out.Order, m.label())
	}
	classes := map[string]int{}
	models := map[string]planes{}
	representatives := map[string][]string{}
	add := func(id string, p planes) error {
		if _, ok := models[id]; ok {
			return fmt.Errorf("duplicate id %s", id)
		}
		if err := p.checkBounds(); err != nil {
			return err
		}
		v, status := p.classify()
		if status != success {
			return fmt.Errorf("invalid model %s: %s", id, status)
		}
		signs := signature(p)
		key, hand, order := shape(p, v, group)
		if classes[key] == 0 {
			classes[key] = len(classes) + 1
		}
		out.Nodes = append(out.Nodes, atlasNode{id, signs, classes[key], hand, order})
		models[id] = p
		reps := representatives[signs]
		for _, peer := range reps {
			if onlyTilt(models[peer], p) {
				link, err := certify(peer, id, models[peer], p)
				if err != nil {
					return err
				}
				out.Edges = append(out.Edges, link)
				return nil
			}
		}
		for _, peer := range reps {
			link, err := certify(peer, id, models[peer], p)
			if err != nil {
				out.Rejected = append(out.Rejected, fmt.Sprintf("%s -> %s: %s", peer, id, err))
			} else {
				out.Edges = append(out.Edges, link)
			}
		}
		representatives[signs] = append(reps, id)
		return nil
	}
	for _, id := range []string{"ref:1", "ref:2", "ref:moved"} {
		if err := add(id, out.Controls[id]); err != nil {
			return out, err
		}
	}
	for _, s := range samples {
		if s.Contour.lift(s.Tilts) != s.Planes {
			return out, fmt.Errorf("contour and planes disagree at %s:%d", s.Series, s.Index)
		}
		if err := add(fmt.Sprintf("%s:%d", s.Series, s.Index), s.Planes); err != nil {
			return out, err
		}
	}
	return out, nil
}

func buildAtlas(dir string) error {
	raw, err := os.ReadFile(filepath.Join(dir, "solutions.json"))
	if err != nil {
		return err
	}
	var models []sample
	if err := json.Unmarshal(raw, &models); err != nil {
		return err
	}
	data, err := makeAtlas(models)
	if err != nil {
		return err
	}
	fmt.Printf("Nodes %d, certified edges %d, rejected links %d\n", len(data.Nodes), len(data.Edges), len(data.Rejected))
	return writeJSON(filepath.Join(dir, "atlas.json"), data)
}
