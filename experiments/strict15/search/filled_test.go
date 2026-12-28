package main

import "testing"

// Both have seven simple boundaries. The second example comes from
// K7 anneal trajectory 9, step 255, starting at random. Python's exact
// line sections find ten pairs of disks with extra contacts.
func TestSimpleBoundariesDoNotImplyEmbedding(t *testing.T) {
	overlap := planes{
		{-3091, 305, 3886, 3886}, {-1434, -513, 6384, -4704},
		{6196, -8882, 4455, 4998}, {3118, -7983, -8733, -2778},
		{3183, 7323, -5716, 776}, {-216, -1742, -10760, 3258},
		{-654, 357, -7138, 9822},
	}
	l := generateLayout(7, sz)
	for _, test := range []struct {
		p   planes
		bad int
	}{{control, 0}, {overlap, 10}} {
		j := job{mode: "inspect", l: l, in: input{Scheme: "szilassi", N: 7, Word: sz, Planes: test.p[:7]}, attempt: 1, seed: 20261228103}
		r := j.run()
		if r.Invalid != 0 || r.Crossings != 0 || r.Simple != 7 || r.ZeroBoundaries != 1 ||
			r.Contacts == nil || r.Contacts.Bad != test.bad || r.Contacts.BadSimple != test.bad ||
			(len(r.Hits) == 1) != (test.bad == 0) {
			t.Fatalf("unexpected result for %d improper pairs: %+v", test.bad, r)
		}
	}
}

// Recompute the final contacts from the stored planes and check that
// every search kept the strict parent.
func TestStrictParent(t *testing.T) {
	l := generateLayout(7, sz)
	for _, mode := range []string{"escape", "temper", "joint", "pairs"} {
		j := job{mode: mode, l: l, in: input{Scheme: "szilassi", N: 7, Word: sz, Planes: control[:7]}, attempt: 2, steps: 32, seed: 20261228103}
		r := j.run()
		if len(r.Hits) == 0 || r.Hits[0].At != 0 || r.Crossings != 0 || r.Contacts == nil || r.Contacts.Bad != 0 {
			t.Fatal(mode, "lost control")
		}
		j.mode = "inspect"
		j.in.Planes = r.Planes
		recheck := j.run()
		if recheck.score != r.score || recheck.Contacts.BadSimple != 0 || len(recheck.Hits) != 1 {
			t.Fatal(mode, "replay")
		}
	}
}
