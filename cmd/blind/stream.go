package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"io"
)

func (c config) validateRange() error {
	if c.Start < 1 || c.Start > lastTrial || c.Trials < 1 || c.Trials > lastTrial-c.Start+1 {
		return errors.New("trial range must be nonempty and within 1..2^48")
	}
	return nil
}

func decodeRange(line []byte, c config) (config, error) {
	// A repeated field could silently redirect a checkpoint to another
	// range. Require each of the two exact keys once, in either order.
	dec := json.NewDecoder(bytes.NewReader(line))
	open, err := dec.Token()
	if err != nil || open != json.Delim('{') {
		return c, errors.New("expected a JSON object with start and trials")
	}
	fields := map[string]*uint64{"start": &c.Start, "trials": &c.Trials}
	for dec.More() {
		key, err := dec.Token()
		if err != nil {
			return c, err
		}
		name, _ := key.(string)
		dst := fields[name]
		if dst == nil {
			return c, fmt.Errorf("unknown or repeated field %q", name)
		}
		*dst = 0 // decoding null into a number leaves its value unchanged
		if err := dec.Decode(dst); err != nil {
			return c, err
		}
		delete(fields, name)
	}
	if _, err := dec.Token(); err != nil {
		return c, err
	}
	if len(fields) != 0 || dec.Decode(new(any)) != io.EOF {
		return c, errors.New("expected exactly one object with start and trials")
	}
	return c, c.validateRange()
}

// One request per line keeps the GPU context alive across independently
// checkpointed blocks. A malformed request stops the process at that block.
func streamRanges(in io.Reader, c config, one func(config) error) error {
	lines := bufio.NewScanner(in)
	for line := 1; lines.Scan(); line++ {
		block, err := decodeRange(lines.Bytes(), c)
		if err != nil {
			return fmt.Errorf("range %d: %w", line, err)
		}
		if err := one(block); err != nil {
			return fmt.Errorf("range %d: %w", line, err)
		}
	}
	return lines.Err()
}
