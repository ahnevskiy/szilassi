package main

import (
	_ "embed"
	"fmt"
	"strings"
)

//go:embed search.cl
var searchKernel string

// gpuSource specializes OpenCL 1.2 for one counter-v1 profile. Generate
// constant subscripts from the same tables as classifyInto, so the OpenCL
// compiler can keep the contour, planes and signs in registers.
func gpuSource(p searchProfile) string {
	var contour, geometry strings.Builder
	for i := range len(baseHex{}) {
		var tests []string
		if i == 1 {
			tests = append(tests, "any(t != q[0])")
		}
		if i >= 2 {
			// A repeated last point also has zero turn.
			tests = append(tests, fmt.Sprintf("turn(q[%d], q[%d], t) != 0", i-2, i-1))
		}
		for j := 0; j+2 < i; j++ {
			tests = append(tests, fmt.Sprintf("!crosses(q[%d], t, q[%d], q[%d])", i-1, j, j+1))
		}
		if i == 0 {
			tests = append(tests, "1")
		}
		fmt.Fprintf(&contour, "    APPEND_POINT(%d, %s)\n", i, strings.Join(tests, " && "))
	}

	for v, t := range triples {
		fmt.Fprintf(&geometry, "    uint mask%d = 0;\n    {\n", v)
		if t[0] == 0 {
			fmt.Fprintf(&geometry, "        long4 v = (long4)(q[%d].x, q[%d].y, 0, 1);\n", v, v)
		} else {
			fmt.Fprintf(&geometry, "        long4 v = intersect3(p[%d], p[%d], p[%d]);\n", t[0], t[1], t[2])
			geometry.WriteString("        if (v.w == 0) return 1;\n")
		}
		for _, f := range externalFaces[v] {
			fmt.Fprintf(&geometry, "        RECORD_SIDE(mask%d, %d)\n", v, f)
		}
		geometry.WriteString("    }\n")
	}
	// All singular triples take priority over fourth-plane incidences.
	geometry.WriteString("    if (incidence) return 2;\n    uint crossed = 0;\n")
	// As on the CPU, the nine pairs on the simple base are already checked.
	for i, t := range crossingTests[9:] {
		a, b, c, d := t[0]/4, t[1]/4, t[2]/4, t[3]/4
		f, g := externalFaces[a][t[0]%4], externalFaces[c][t[2]%4]
		fmt.Fprintf(&geometry, "    crossed |= ((mask%d ^ mask%d) >> %d) & ((mask%d ^ mask%d) >> %d);\n", a, b, f, c, d, g)
		if i%9 == 8 {
			geometry.WriteString("    if (crossed & 1u) return 3;\n")
		}
	}
	return fmt.Sprintf("#define GRID %du\n#define LEVELS %du\n", p.Grid, p.Levels) +
		strings.NewReplacer("// CONTOUR", contour.String(), "// GEOMETRY", geometry.String()).Replace(searchKernel)
}
