package main

import (
	"crypto/sha256"
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"time"

	"github.com/ahnevskiy/szilassi/internal/locale"
)

// Write a complete file before replacing a previous result or checkpoint.
func saveSearch(path string, value any) error {
	f, err := os.CreateTemp(filepath.Dir(path), ".szilassi-*")
	if err != nil {
		return err
	}
	defer os.Remove(f.Name())
	enc := json.NewEncoder(f)
	enc.SetIndent("", "  ")
	err = enc.Encode(value)
	closeErr := f.Close()
	if err != nil {
		return err
	}
	if closeErr != nil {
		return closeErr
	}
	return os.Rename(f.Name(), path)
}

type gpuCheckpoint struct {
	Target int          `json:"target"`
	Check  bool         `json:"check"`
	Report searchReport `json:"report"`
	Digest string       `json:"digest"`
}

// Detect interrupted or accidentally edited checkpoint data. Recomputing the
// digest doesn't require the private profile fields that are omitted from JSON.
func (cp gpuCheckpoint) digest() (string, error) {
	cp.Digest = ""
	data, err := json.Marshal(cp)
	if err != nil {
		return "", err
	}
	return fmt.Sprintf("%x", sha256.Sum256(data)), nil
}

func (g *gpuSearch) checkpoint(path string, n int, r searchReport) error {
	cp := gpuCheckpoint{Target: n, Check: g.check, Report: r}
	sum, err := cp.digest()
	if err != nil {
		return err
	}
	cp.Digest = sum
	return saveSearch(path, cp)
}

func (g *gpuSearch) restore(path string, n int, r *searchReport) error {
	data, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return nil
	}
	if err != nil {
		return err
	}
	var cp gpuCheckpoint
	if err = json.Unmarshal(data, &cp); err != nil {
		return err
	}
	sum, err := cp.digest()
	if err != nil {
		return err
	}
	old := cp.Report
	if cp.Digest != sum || cp.Target != n || cp.Check != g.check || old.GPU == nil ||
		old.Name != g.p.Name || old.Random != g.p.Random || old.Seed != g.p.Seed ||
		old.Grid != g.p.Grid || old.Levels != g.p.Levels || old.Step != g.p.Step ||
		old.GPU.KernelSHA256 != g.info.KernelSHA256 || old.GPU.BinarySHA256 != g.info.BinarySHA256 || old.GPU.Device != g.info.Device ||
		old.GPU.Driver != g.info.Driver || old.GPU.Batch != g.info.Batch || old.Workers != r.Workers ||
		old.Attempts < 1 || old.Attempts >= n || old.Attempts%g.info.Batch != 0 ||
		(g.check && old.GPU.Verified != old.Attempts) || (!g.check && old.GPU.Verified != 0) {
		return fmt.Errorf(locale.Text("corrupt or incompatible checkpoint %s", "повреждённая или несовместимая контрольная точка %s"), path)
	}
	old.searchProfile = g.p
	old.GPU.InitNS += g.info.InitNS
	*r = old
	return nil
}

func reportGPUError(path string, p searchProfile, info gpuInfo, first, last int, err error) error {
	note := map[string]any{"profile": p, "gpu": info, "first": first, "last": last, "error": err.Error()}
	if e := saveSearch(path+".mismatch.json", note); e != nil {
		return fmt.Errorf(locale.Text("%w (failed to write diagnostics: %v)", "%w (ошибка записи диагностики: %v)"), err, e)
	}
	return err
}

func (g *gpuSearch) run(n, workers int, path string, resume bool) (searchReport, error) {
	info := g.info
	r := searchReport{searchProfile: g.p, Workers: workers, GPU: &info}
	r.Counts = make(map[string]int)
	for _, key := range outcomes {
		r.Counts[key] = 0
	}
	r.Solutions = []sample{}
	if resume {
		if err := g.restore(path+".partial", n, &r); err != nil {
			return r, err
		}
		if r.Attempts > 0 {
			fmt.Fprintf(os.Stderr, locale.Text("Resuming at C:%d\n", "Продолжаем с C:%d\n"), r.Attempts+1)
		}
	}
	last := time.Now()
	for r.Attempts < n {
		start := time.Now()
		base := r.Attempts
		size := min(n-base, g.info.Batch)
		block, err := g.dispatch(base, size, g.check)
		if err == nil && g.check {
			err = g.verifyBlock(base, size, block, workers)
		}
		if err == nil {
			err = g.finishBlock(block, workers, &r)
		}
		if err != nil {
			return r, reportGPUError(path, g.p, g.info, base+1, base+size, err)
		}
		r.Attempts += size
		if g.check {
			r.GPU.Verified += size
		}
		r.TotalNS += time.Since(start).Nanoseconds()
		if r.Attempts < n && (time.Since(last) >= time.Second || resume && base == 0) {
			fmt.Fprintf(os.Stderr, locale.Text("GPU · %d / %d · found %d\n", "GPU · %d / %d · найдено %d\n"), r.Attempts, n, len(r.Solutions))
			if resume {
				if err := g.checkpoint(path+".partial", n, r); err != nil {
					return r, err
				}
			}
			last = time.Now()
		}
	}
	return r, nil
}
