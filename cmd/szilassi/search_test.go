package main

import (
	"fmt"
	"testing"
)

// Same order as search, but stop at the first valid model. The CLI
// always completes the grid so it can report the total number of hits.
func firstHit(limit int64) int {
	tried := 0
	for a := limit; a > 0; a-- {
		for b := -limit; b <= limit; b++ {
			for c := -limit; c <= limit; c++ {
				tried++
				if _, ok := family(a, b, c).realize(); ok {
					return tried
				}
			}
		}
	}
	return 0
}

func BenchmarkSearch(b *testing.B) {
	for _, limit := range []int64{3, 12} {
		b.Run(fmt.Sprintf("first-%d", limit), func(b *testing.B) {
			var tried int
			for i := 0; i < b.N; i++ {
				tried = firstHit(limit)
			}
			b.ReportMetric(float64(tried), "candidates/op")
		})
		b.Run(fmt.Sprintf("full-%d", limit), func(b *testing.B) {
			var tried int
			var found []model
			for i := 0; i < b.N; i++ {
				tried, found = search(limit)
			}
			b.ReportMetric(float64(tried), "candidates/op")
			b.ReportMetric(float64(len(found)), "hits/op")
		})
	}
}
