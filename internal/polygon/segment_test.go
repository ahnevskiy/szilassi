package polygon

import "testing"

func xy(x, y int) Point { return Point{X: x, Y: y} }

func TestIntersectsClosed(t *testing.T) {
	tests := []struct {
		name string
		a, b Segment
		want bool
	}{
		{"crossing", Segment{xy(0, 0), xy(4, 4)}, Segment{xy(0, 4), xy(4, 0)}, true},
		{"endpoint", Segment{xy(0, 0), xy(4, 0)}, Segment{xy(4, 0), xy(4, 3)}, true},
		{"T junction", Segment{xy(0, 0), xy(4, 0)}, Segment{xy(2, 0), xy(2, 3)}, true},
		{"overlap", Segment{xy(0, 0), xy(4, 0)}, Segment{xy(2, 0), xy(6, 0)}, true},
		{"vertical gap", Segment{xy(2, 0), xy(2, 1)}, Segment{xy(2, 2), xy(2, 4)}, false},
		{"parallel", Segment{xy(0, 0), xy(4, 1)}, Segment{xy(0, 1), xy(4, 2)}, false},
		{"extension", Segment{xy(0, 0), xy(4, 0)}, Segment{xy(5, 0), xy(5, 2)}, false},
		{"point on edge", Segment{xy(2, 2), xy(2, 2)}, Segment{xy(1, 1), xy(4, 4)}, true},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			for _, a := range []Segment{tt.a, {tt.a.p2, tt.a.p1}} {
				for _, b := range []Segment{tt.b, {tt.b.p2, tt.b.p1}} {
					if a.IntersectsClosed(b) != tt.want || b.IntersectsClosed(a) != tt.want {
						t.Fatalf("intersection(%v, %v) should be %t", a, b, tt.want)
					}
				}
			}
		})
	}
}

func TestAdjacentEdgesDoNotCross(t *testing.T) {
	a := Segment{xy(0, 0), xy(1, 3)}
	b := Segment{xy(1, 3), xy(0, 3)}
	if a.CheckIntersection(b) || !a.IntersectsClosed(b) {
		t.Fatal("adjacent edges touch at their shared endpoint without crossing")
	}
}

// For face 1, 6x+2z=6 uniquely determines x from z. Project onto YZ
// and multiply by 30 so the original integer Point type is sufficient.
func TestSzilassiFaceProjection(t *testing.T) {
	// 012, 016, 136, 135, 145, 124 in boundary order.
	v := []Point{xy(90, 0), xy(-60, 0), xy(50, -60), xy(-27, -126), xy(-135, 90), xy(135, 90)}
	for i := range v {
		a := Segment{v[i], v[(i+1)%len(v)]}
		for j := i + 1; j < len(v); j++ {
			b := Segment{v[j], v[(j+1)%len(v)]}
			adjacent := j == i+1 || (i == 0 && j == len(v)-1)
			if a.IntersectsClosed(b) != adjacent {
				t.Fatalf("unexpected contact result for edges %d and %d", i, j)
			}
		}
	}
}
