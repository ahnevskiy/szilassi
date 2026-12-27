// Command szilassi searches symmetric and random families of seven planes.
package main

import (
	"bytes"
	_ "embed"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"math/big"
	"os"
	"path/filepath"

	"github.com/ahnevskiy/szilassi/internal/locale"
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
			return nil, fmt.Errorf(locale.Text("missing model block %s", "не найден блок модели %s"), block.tag)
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
	experiment := flag.String("experiment", "", locale.Text("search for a new run, or archived pilot, main, atlas or bridge", "search для новых поисков, архивные pilot, main, atlas или bridge"))
	profile := flag.String("profile", "standard", locale.Text("series C search profile — historical (17×17, 25), standard (65×65, 121), high (257×257, 257)", "режим поиска C — historical (17×17, 25), standard (65×65, 121), high (257×257, 257)"))
	attempts := flag.Int("attempts", 1_000_000, locale.Text("series C trial count (historical defaults to 100,000)", "число попыток поиска C (для historical по умолчанию 100 000)"))
	seed := flag.Int64("seed", 0, locale.Text("series C seed (default 20261227 for historical and 0 otherwise)", "начальное значение поиска C (по умолчанию 20261227 для historical, 0 для остальных)"))
	workers := flag.Int("workers", 0, locale.Text("maximum parallel series C workers (0 uses GOMAXPROCS)", "максимум параллельных задач поиска C (0 — GOMAXPROCS)"))
	var opt searchOptions
	flag.StringVar(&opt.backend, "backend", "cpu", locale.Text("series C backend — cpu, gpu (OpenCL) or auto (GPU if available)", "поиск C на cpu, gpu (OpenCL) или auto (GPU при наличии)"))
	flag.IntVar(&opt.batch, "gpu-batch", gpuDefaultBatch, locale.Text("maximum trials per GPU call", "максимальное число попыток за один вызов GPU"))
	flag.BoolVar(&opt.check, "gpu-check", false, locale.Text("compare inputs and outcomes for every GPU trial against the CPU", "сверить входы и исход каждой попытки GPU с CPU"))
	flag.BoolVar(&opt.resume, "gpu-resume", false, locale.Text("save GPU progress and resume interrupted runs", "сохранять прогресс GPU и продолжать прерванный запуск"))
	trial := flag.String("trial", "", locale.Text("replay one trial in the specified series, e.g. B:123", "повторить одну попытку указанной серии, например B:123"))
	dir := flag.String("dir", "experiments/generator", locale.Text("results directory (new searches default to a replay subdirectory)", "каталог результатов (для нового поиска по умолчанию в подкаталоге replay)"))
	limit := flag.Int64("limit", 3, locale.Text("bound for coefficient enumeration (1–12)", "граница перебора коэффициентов (1–12)"))
	index := flag.Int("index", 1, locale.Text("one-based index of the model to display", "номер найденной модели, начиная с 1"))
	output := flag.String("html", "szilassi.html", locale.Text("interactive model file", "файл интерактивной модели"))
	flag.Parse()
	used := make(map[string]bool)
	flag.Visit(func(f *flag.Flag) { used[f.Name] = true })
	gpuFlags := used["gpu-batch"] || opt.check || opt.resume
	if gpuFlags && !used["backend"] {
		opt.backend = "gpu"
	}
	if gpuFlags && opt.backend != "gpu" {
		return errors.New(locale.Text("-gpu-* options require -backend gpu", "параметры -gpu-* требуют -backend gpu"))
	}
	if *experiment == "search" || used["profile"] || used["attempts"] || used["seed"] || used["workers"] || used["backend"] || gpuFlags {
		if (*experiment != "" && *experiment != "search") || used["limit"] || used["index"] || used["html"] {
			return errors.New(locale.Text("random search flags are incompatible with archived experiments and symmetric enumeration", "параметры случайного поиска несовместимы с архивными опытами и симметричным перебором"))
		}
		if !used["dir"] {
			*dir = filepath.Join(*dir, "replay")
		}
		if *profile == "historical" {
			if !used["seed"] {
				*seed = 20261227
			}
			if !used["attempts"] {
				*attempts = 100_000
			}
		}
		return runRandomSearch(*dir, *profile, *attempts, *seed, *workers, *trial, opt)
	}
	if *experiment != "" || *trial != "" {
		return runExperiment(*dir, *experiment, *trial)
	}
	if *limit < 1 || *limit > 12 {
		return errors.New(locale.Text("-limit must be between 1 and 12", "значение -limit должно быть от 1 до 12"))
	}
	tried, found := search(*limit)
	fmt.Printf(locale.Text("Plane sets checked: %d. Accepted: %d.\n", "Проверено наборов плоскостей: %d. Подошло: %d.\n"), tried, len(found))
	if len(found) == 0 {
		return errors.New(locale.Text("no solutions in this range", "в этом диапазоне решений нет"))
	}
	if *index < 1 || *index > len(found) {
		return fmt.Errorf(locale.Text("-index must be between 1 and %d", "значение -index должно быть от 1 до %d"), len(found))
	}
	m := found[*index-1]
	fmt.Printf(locale.Text("Model %d. (a, b, c) = (%d, %d, %d)\n", "Модель %d. (a, b, c) = (%d, %d, %d)\n"), *index, m.Planes[1][2], m.Planes[2][2], m.Planes[3][2])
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
	fmt.Println(locale.Text("Model saved to", "Модель сохранена в"), *output)
	return nil
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
