package main

import (
	"bufio"
	"crypto/sha256"
	"encoding/binary"
	"encoding/json"
	"flag"
	"fmt"
	"math"
	"math/bits"
	"os"
	"strconv"
	"sync"
)

type input struct {
	Scheme any    `json:"scheme"`
	N      int    `json:"n"`
	Word   string `json:"word"`
	Planes []row  `json:"planes,omitempty"`
}
type record struct {
	Contacts       *contactScore `json:"contactScore,omitempty"`
	ZeroBoundaries int           `json:"zeroBoundaries,omitempty"`
	Intervals      int           `json:"intervals,omitempty"`
	Covered        int           `json:"covered,omitempty"`
	Singular       int           `json:"singular,omitempty"`
	Scheme         any           `json:"scheme"`
	Mode           string        `json:"mode"`
	Seed           uint64        `json:"seed"`
	Attempt        int           `json:"attempt"`
	Steps          int           `json:"steps"`
	Invalid        int           `json:"invalid"`
	Accepted       int           `json:"accepted"`
	Initial        int           `json:"initial"`
	BestAt         int           `json:"bestAt"`
	Trace          string        `json:"trace,omitempty"`
	score
	Planes []row     `json:"planes"`
	Per    []int     `json:"perFace,omitempty"`
	Hits   []witness `json:"hits,omitempty"`
}
type witness struct {
	At     int   `json:"at"`
	Planes []row `json:"planes"`
}

// SplitMix64. Draws are local to (mode, scheme, attempt); worker count
// and queue order never affect a trajectory.
type rng uint64

func (s *rng) next() uint64 {
	*s += 0x9e3779b97f4a7c15
	z := uint64(*s)
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}
func (s *rng) intn(n int) int {
	// Lemire multiply-high with rejection.
	for {
		hi, lo := bits.Mul64(s.next(), uint64(n))
		if lo >= uint64(n) || lo >= -uint64(n)%uint64(n) {
			return int(hi)
		}
	}
}
func (s *rng) coeff() int64 { return int64(s.intn(16385)) - 8192 }
func (s *rng) cloud(n int) (p planes) {
	for j := 0; j < n; j++ {
		p[j] = row{s.coeff(), s.coeff(), s.coeff(), s.coeff()}
	}
	return
}
func (s *rng) pick() float64 { return float64(s.next()>>11) * (1.0 / (1 << 53)) }
func (s *rng) mutate(p *planes, n int) {
	i := s.intn(n)
	r := &p[i]
	switch z := s.intn(100); {
	case z < 4:
		j := (i + 1 + s.intn(n-1)) % n
		p[i], p[j] = p[j], p[i]
	case z < 10:
		*r = row{s.coeff(), s.coeff(), s.coeff(), s.coeff()}
	case z < 18:
		r[s.intn(4)] = s.coeff()
	default:
		d := 1 << (4 + s.intn(10))
		k := s.intn(4)
		for j := 0; j < 4; j++ {
			if z < 76 && j != k {
				continue
			}
			v := r[j] + int64(s.intn(2*d+1)-d)
			if v > bound {
				v = 2*bound - v
			}
			if v < -bound {
				v = -2*bound - v
			}
			r[j] = v
		}
	}
}

type job struct {
	in             input
	l              *layout
	attempt, steps int
	seed           uint64
	mode           string
}

func (j job) start(profile uint64) rng {
	id := 0
	switch x := j.in.Scheme.(type) {
	case float64:
		id = int(x)
	case int:
		id = x
	case string:
		id = j.in.N + 32
	default:
		panic("missing scheme")
	}
	return rng(j.seed ^ (profile << 56) ^ (uint64(id) << 40) ^ uint64(j.attempt))
}
func (j job) fresh() record {
	return record{Scheme: j.in.Scheme, Mode: j.mode, Seed: j.seed, Attempt: j.attempt, Initial: -1, BestAt: -1, score: score{Crossings: -1}}
}
func (r *record) consider(p *planes, n int, c score, step int) {
	if c.Crossings == 0 {
		r.Hits = append(r.Hits, witness{step, append([]row{}, p[:n]...)})
	}
	if r.BestAt < 0 || c.better(r.score) {
		r.score = c
		r.BestAt = step
		r.Planes = append(r.Planes[:0], p[:n]...)
		r.Per = append(r.Per[:0], c.PerFace[:n]...)
	}
}
func (j job) run() record {
	if j.mode == "joint" {
		return j.joint()
	}
	if j.mode == "temper" {
		return j.temper()
	}
	if j.mode == "escape" {
		return j.escape()
	}
	if j.mode == "repair" {
		return j.repair()
	}
	if j.mode == "contact" || j.mode == "inspect" || j.mode == "pairs" {
		return j.contact()
	}
	if j.mode == "sweep" {
		return j.sweep()
	}
	r := j.fresh()
	n := j.l.n
	var g geometry
	s := j.start(1)
	if j.mode == "anneal" {
		s = j.start(2)
	}
	var p planes
	if len(j.in.Planes) > 0 {
		p = j.l.parse(j.in.Planes)
	} else {
		p = s.cloud(n)
	}
	cur, valid := j.l.evaluate(&g, &p)
	if !valid {
		r.Invalid = 1
		r.Planes = append([]row{}, p[:n]...)
	} else {
		r.Initial = cur.Crossings
		r.consider(&p, n, cur, 0)
	}
	if j.mode != "anneal" || !valid {
		return r
	}
	h := sha256.New()
	var buf [8]byte
	for step := 1; step <= j.steps; step++ {
		trial := p
		s.mutate(&trial, n)
		c, ok := j.l.evaluate(&g, &trial)
		r.Steps++
		code := uint64(0)
		if ok {
			r.consider(&trial, n, c, step)
			delta := float64(c.Crossings-cur.Crossings) + 0.01*float64(c.Marks-cur.Marks)
			take := delta <= 0
			if !take {
				// One long cooling schedule, with an explicit positive floor.
				t := 1 - float64(step)/float64(j.steps)
				temp := .085 + 1.6*t*t
				take = s.pick() < math.Exp(-delta/temp)
			}
			code = 1 + uint64(c.Crossings)<<1 + uint64(c.Marks)<<16
			if take {
				p = trial
				cur = c
				r.Accepted++
				code++
			}
		} else {
			r.Invalid++
		}
		binary.LittleEndian.PutUint64(buf[:], code)
		h.Write(buf[:])
	}
	r.Trace = fmt.Sprintf("%x", h.Sum(nil))
	return r
}
func main() {
	mode := flag.String("mode", "score", "score, base, anneal, sweep, inspect, contact, pairs, escape, temper, joint or repair")
	src := flag.String("in", "", "JSON input from fixtures.py")
	first := flag.Int("first", 1, "first trajectory ID, inclusive")
	count := flag.Int("count", 1, "trajectory count per scheme")
	steps := flag.Int("steps", 32768, "proposals for annealing or lines for sweep")
	seed := flag.Uint64("seed", 20261228103, "root seed")
	workers := flag.Int("workers", 1, "number of independent workers")
	flag.Parse()
	switch *mode {
	case "score", "base", "anneal", "sweep", "inspect", "contact", "repair", "pairs", "escape", "temper", "joint":
	default:
		panic("mode")
	}
	if *first < 1 || *count < 1 || *steps < 1 || *workers < 1 || *workers > 64 || *first+*count > 1<<32 {
		panic("limits")
	}
	raw, err := os.ReadFile(*src)
	if err != nil {
		panic(err)
	}
	var data []input
	if err = json.Unmarshal(raw, &data); err != nil {
		panic(err)
	}
	if len(data) == 0 {
		panic("empty input")
	}
	jobs := make([]job, 0, len(data))
	for _, in := range data {
		if *mode == "score" && len(in.Planes) == 0 {
			panic("score needs planes")
		}
		if *mode == "base" && len(in.Planes) != 0 {
			panic("base needs empty input")
		}
		if *mode != "score" {
			if id, ok := in.Scheme.(float64); ok && (id != float64(int(id)) || id < 1 || id > 16) {
				panic("number " + strconv.Itoa(int(id)))
			}
		}
		jobs = append(jobs, job{in: in, l: generateLayout(in.N, in.Word), steps: *steps, seed: *seed, mode: *mode})
	}
	writer := bufio.NewWriterSize(os.Stdout, 1<<18)
	enc := json.NewEncoder(writer)
	// Emit records in ordinal order, flushing each batch. Independent jobs
	// own their scratch geometry and state.
	type task struct {
		j   job
		out *record
		wg  *sync.WaitGroup
	}
	queue := make(chan task, *workers)
	for worker := 0; worker < *workers; worker++ {
		go func() {
			for t := range queue {
				*t.out = t.j.run()
				t.wg.Done()
			}
		}()
	}
	batch := *workers
	if *mode == "base" || *mode == "score" {
		batch = 256
	}
	total := len(jobs) * (*count)
	for a := 0; a < total; a += batch {
		block := make([]record, min(batch, total-a))
		var wg sync.WaitGroup
		wg.Add(len(block))
		for k := range block {
			t := jobs[(a+k)%len(jobs)]
			t.attempt = *first + (a+k)/len(jobs)
			queue <- task{t, &block[k], &wg}
		}
		wg.Wait()
		for k := range block {
			if err = enc.Encode(&block[k]); err != nil {
				panic(err)
			}
		}
		if err = writer.Flush(); err != nil {
			panic(err)
		}
	}
	close(queue)
}
