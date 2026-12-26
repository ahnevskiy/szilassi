// Command at the module root preserves the original 2D polygon CLI.
// For the seven-plane search, run go run ./cmd/szilassi instead.
package main

import (
	"flag"
	"fmt"
	"math/rand"
	"os"
	"time"

	"github.com/ahnevskiy/szilassi/internal/polygon"
)

func run() error {
	output := flag.String("img", "map.png", "имя файла PNG")
	size := flag.Int("r", 1000, "сторона квадратной сетки в пикселях (2–8192)")
	count := flag.Int("v", 6, "число вершин многоугольника")
	seed := flag.Int64("seed", time.Now().UnixNano(), "начальное значение для повторения опыта")
	attempts := flag.Int("attempts", 1000, "максимальное число попыток построить контур")
	flag.Parse()

	// The raster alone occupies four bytes per pixel. Check before creating
	// the output file so an oversized request cannot truncate an existing PNG.
	if *size > 8192 {
		return fmt.Errorf("сторона PNG больше 8192 пикселей, буфер RGBA превысит 256 МиБ")
	}
	fmt.Printf("Resolution: [%d]\nVertices:   [%d]\nOutput:     [%s]\nSeed:       [%d]\n", *size, *count, *output, *seed)
	rng := rand.New(rand.NewSource(*seed))
	p, err := polygon.Generate(rng, *count, *size, *attempts)
	if err != nil {
		return err
	}
	file, err := os.Create(*output)
	if err != nil {
		return err
	}
	err = p.WritePNG(file, *size)
	closeErr := file.Close()
	if err != nil {
		return err
	}
	return closeErr
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
