// Command szilassi searches a symmetric family of seven planes.
package main

import (
	"bytes"
	_ "embed"
	"encoding/json"
	"flag"
	"fmt"
	"math/big"
	"os"
)

//go:embed view.html
var viewer string

//go:embed lab.js
var geometryJS string

//go:embed flow.js
var flowJS string

//go:embed viewer.js
var viewerJS string

// Rotating by 180 degrees about Z swaps faces 1↔4, 2↔5, 3↔6.
// The three free coefficients tilt these pairs around the edges of face 0.
func family(a, b, c int64) planes {
	return planes{
		{0, 0, 1, 0},
		{6, 0, a, 6}, {0, 2, b, 6}, {-2, 2, c, 6},
		{-6, 0, a, 6}, {0, -2, b, 6}, {2, -2, c, 6},
	}
}

type model struct {
	Planes planes
	Points vertices
}

func search(limit int64) (tried int, found []model) {
	// Reflection in z=0 negates all three coefficients, so a>0 suffices.
	// a=0 makes the planes at vertex 124 singular.
	for a := limit; a > 0; a-- {
		for b := -limit; b <= limit; b++ {
			for c := -limit; c <= limit; c++ {
				tried++
				p := family(a, b, c)
				if v, ok := p.realize(); ok {
					found = append(found, model{p, v})
				}
			}
		}
	}
	return tried, found
}

func (m model) html() ([]byte, error) {
	var xyz [14][3]float64
	for i, v := range m.Points {
		for k := range xyz[i] {
			xyz[i][k] = float64(v[k]) / float64(v[3])
		}
	}
	data, err := json.Marshal(struct {
		Planes   planes
		Vertices [14][3]float64
		Triples  [14][3]int
		Faces    [7][6]int
	}{m.Planes, xyz, triples, faceCycles()})
	if err != nil {
		return nil, err
	}
	// view.html also opens directly from a checkout. Package its local
	// scripts and the exact search result into one portable offline file.
	page := []byte(viewer)
	const modelTag = `<script id="model" type="application/json">`
	for _, block := range []struct{ tag, body string }{
		{modelTag, string(data)},
		{`<script src="lab.js">`, geometryJS},
		{`<script src="flow.js">`, flowJS},
		{`<script src="viewer.js">`, viewerJS},
	} {
		placeholder := []byte(block.tag + "</script>")
		if bytes.Count(page, placeholder) != 1 {
			return nil, fmt.Errorf("не найден блок модели %s", block.tag)
		}
		tag := "<script>"
		if block.tag == modelTag {
			tag = block.tag
		}
		page = bytes.Replace(page, placeholder, []byte(tag+block.body+"</script>"), 1)
	}
	return page, nil
}

func run() error {
	experiment := flag.String("experiment", "", "серия A/B/C: pilot, main, atlas или bridge")
	trial := flag.String("trial", "", "повторить одну попытку указанной серии, например B:123")
	dir := flag.String("dir", "experiments/generator", "каталог опыта A/B/C")
	limit := flag.Int64("limit", 3, "граница перебора коэффициентов (1–12)")
	index := flag.Int("index", 1, "номер найденной модели, начиная с 1")
	output := flag.String("html", "szilassi.html", "файл интерактивной модели")
	flag.Parse()
	if *experiment != "" || *trial != "" {
		return runExperiment(*dir, *experiment, *trial)
	}
	if *limit < 1 || *limit > 12 {
		return fmt.Errorf("значение -limit должно быть от 1 до 12")
	}
	tried, found := search(*limit)
	fmt.Printf("Проверено наборов плоскостей: %d. Подошло: %d.\n", tried, len(found))
	if len(found) == 0 {
		return fmt.Errorf("в этом диапазоне решений нет")
	}
	if *index < 1 || *index > len(found) {
		return fmt.Errorf("значение -index должно быть от 1 до %d", len(found))
	}
	m := found[*index-1]
	fmt.Printf("Модель %d. (a, b, c) = (%d, %d, %d)\n", *index, m.Planes[1][2], m.Planes[2][2], m.Planes[3][2])
	for i, v := range m.Points {
		t := triples[i]
		fmt.Printf("%d%d%d", t[0], t[1], t[2])
		for _, x := range v[:3] {
			fmt.Printf("%9s", big.NewRat(x, v[3]).RatString())
		}
		fmt.Println()
	}
	data, err := m.html()
	if err != nil {
		return err
	}
	if err := os.WriteFile(*output, data, 0644); err != nil {
		return err
	}
	fmt.Println("Модель сохранена в", *output)
	return nil
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
