# What remains of the 2020 generator?

**English** · [Русский](../../generator-results/legacy-2020.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02, step 2.2 · Series C

## Short answer

The first series C run, with a success at trial 65,952, used a new implementation of the original idea. In an additional run the original `generatePolygon(6)` function from February 2020 provided two suitable contours. In both cases the 3D component and the verifier were written in 2026. The Szilassi gluing is supplied in advance. We search for spatial coordinates.

## What Git shows

- [adb2c0d](https://github.com/ahnevskiy/szilassi/tree/adb2c0d89c7673d8df4d44352ee4474a68506402) contained seven Go files and 422 lines including comments and blank lines. Points already had X, Y and Z fields. The call `rand.Intn(1)` always returns zero for Z but consumes a random number. The program saved a planar drawing as a PNG.
- At `7ffafdc` the file `polygon.go` still matched the author's original. At `9fad58f` the implementation was revised and moved to `internal/polygon`. The previous-edge check was corrected, touching and overlapping edges were accounted for, retries were bounded and a reproducible seed was added.
- Comparing the seven old Go files with `main.go` and `internal/polygon/*.go` at [revision 983c017](https://github.com/ahnevskiy/szilassi/tree/983c0178ba59e36156ee516717aafd9b743b4e3f), excluding tests, yielded 7 matches out of 225 original lines. We discarded leading and trailing whitespace, blank lines, comment lines, package declarations, import blocks and lines consisting only of braces or `} else {`. The comparison counts multiplicity and measures literal overlap. The matches include four lines declaring Point and Segment, point formatting, the main function header and flag.Parse(). Under this rule no line of the old polygon.go survived in the new 2D component.
- The random walk with rejection survived. We add points one at a time on an integer grid, test each new edge and check closure separately. The old `CheckIntersection` already tested proper intersections using the signs of oriented areas.

## How the 3D component works

1. Obtain a contour on a 17 × 17 grid. Record it counterclockwise, keeping the first point. This is face 0 in the plane z = 0.
2. Choose an integer k from −12 to 12 for each side. For the side from the previous point to the current one put a = Δy, b = −Δx, M = max(|a|, |b|). The plane 6ax + 6by + kMz = 6(ax₀ + by₀) passes through this side. At z = 0 the equation reduces to the line of the side. The value k determines the tilt of the plane.
3. Of the 35 possible triples of seven planes, scheme A selects 14 in advance. Their intersections give the vertices. Six lie on the original contour. Triples of side planes determine the other eight. Joining vertices with two labels in common gives the face boundaries.
4. Exclude degeneracies, a fourth plane through any vertex, intersections of nonadjacent sides and extra contacts between faces. For every accepted result independently check all 21 intersections of filled faces over the rationals. The result must have 14 vertices, 21 edges, 7 faces and genus 1.

## Additional control using the original code

The first sample used Go 1.24.13 and a common seed of 20261227. Each trial number has its own contour seed and six coefficients k. We used the same numbers and coefficients in the additional experiment. A wrapper sets the seed before calling the original function. All seven old files were checked byte for byte against Git. The original code used flags `-r 17 -v 6`. The drawing step was replaced by passing the resulting coordinates through a temporary file to the current code. The two packages are built separately.

| 2D code | Trial | Contour in the adopted order | k |
|---|---:|---|---|
| 2026 | 65,952 | (11,15) (1,1) (4,0) (16,5) (15,10) (6,1) | 5, −5, −6, 11, 2, −3 |
| 2020 | 37,437 | (2,5) (3,11) (0,7) (4,2) (10,9) (5,13) | −2, 4, 1, −8, 9, 8 |
| 2020 | 94,680 | (8,2) (9,5) (6,14) (0,16) (0,13) (2,9) | 0, 1, 10, −1, 7, 11 |

The old version produced a different contour at trial 65,952. It consumes an extra random number for Z, checks degeneracies differently and retries failed closures within the call. Series C allows one chain per trial number and up to 64 candidates per vertex. The comparison of two successes against one does not determine which version is more efficient.

**Separate investigation of a hang.** Continuing the old series at trial 362,940 with seed 6131508235463418993 produced the chain (0,0) → (15,2) → (4,0) → (8,1) → (9,1) after the first restart. It has no valid continuation. Of 289 points, 5 are occupied. Grouping the others by the first edge intersected gives groups of 261, 20 and 3. The old loop has no exit condition for this case. To reproduce this check, join (9,1) to each unoccupied point and test for proper crossings with successive edges of the chain. For every candidate there is an edge such that each segment’s endpoints are on opposite sides of the line through the other. The local script `compare.py` is outside this archive. The additional search experiment was limited to the first 100,000 calls and is excluded from the original series C statistics.

## Data and verification

[Three interactive models](../../../experiments/generator/results-02/legacy-2020/models.html) · [Coordinates and verification results](../../../experiments/generator/results-02/legacy-2020/replay.json)

The 3D viewer enables affine alignment of the convex hull by default for the old models. This preserves intersections but changes angles and proportions. Clear the checkbox to see the original coordinates. The image is illustrative. Verification used exact fractions.

[Overview and verification commands](../../generator-results.md#verification)
