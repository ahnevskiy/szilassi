# A/B/C protocol before the first run

**English** · [Русский](protocol.md) · [All notes](../../README.md)

27 December 2026. All three series use gluing A from Note 01. We test the construction of coordinates from different inputs. The cost of finding the gluing itself is excluded.

## Sample

1. Pilot of 1,000 attempts per series with seed 42. If the checks pass, the main experiment will use 100,000 attempts per series with seed 20261227. The pilot is excluded from the main experiment. We will neither stop early after a success nor tune the range based on the results.
2. Each series starts the same Go stream `rand.New(rand.NewSource(seed))`. For each attempt, numbered from 1, draw `Int63()` for the contour and six calls to `Intn(25)-12` for the tilts. Make all seven draws even on failure. The first number seeds a separate stream for the contour generator.
3. A and B use the contour (1,3), (0,3), (−1,2), (−1,−3), (0,−3), (1,−2). In C call `polygon.Generate(rng, 6, 17, 1)` once per attempt, with coordinates from 0 to 16. The generator tries up to 64 points per vertex. Exhausting the attempt or failing to close the contour still counts in the denominator. Orient the traversal counterclockwise, retaining the starting point.
4. In traversal order the base vertices have labels 012, 023, 034, 045, 056, 016. Count the first as vertex 1. Plane i passes through the segment from the preceding vertex to vertex i in cyclic order. For the segment vector (dx,dy) put a=dy, b=−dx, M=max(|a|,|b|). Either endpoint (x,y) gives the row (6a,6b,kᵢM,6(ax+by)) under the convention Ax+By+Cz=D. The row (0,0,1,0) specifies the base. The tilt C/max(|A|,|B|)=kᵢ/6 is normalized in a common coordinate system. This discrete grid is sensitive to rotation of the base.
5. A repeats the first three tilts on the three opposite sides. B and C use all six independent tilts. We pair the series by trial number. The reference models (1,−1,−3) and (2,−1,−3) from the earlier generator correspond to the first three k=(1,−3,−9) and (2,−3,−9), respectively, with repetition.

## Rejections and metrics

Record the first applicable outcome in the following order — planar generator failure, zero normal determinant for one of the 14 triples, an extra plane through a vertex, intersection of nonadjacent sides in any of the 7 faces, extra contact in checking the 21 face pairs, success. The fourth-plane case is excluded only for this search. The checks cover all 63 pairs of nonadjacent sides. Coordinates and signs are computed with integers. The sign comparison avoids multiplying two evaluations of the plane equation.

For each series report the count and proportion of hits both over all attempts and conditional on obtaining a contour, the two-sided 95% Wilson interval, the number and time of the first hit and the total time. If there are no hits, omit the first number and time. The intervals characterize the selected sampling method. Mirror images and repeats remain in these counts. Run the series sequentially. Timing includes generation and geometric verification, excluding output and atlas construction.

## Data and atlas

The file `solutions.json` is an array of objects with fields `series`, `index`, `planes` (7×4), `contour` (6×2), `tilts` (6), `contourSeed` (decimal string). The pilot uses the prefix `pilot-`. All unsuccessful attempts can be reconstructed from the series, seed and trial number.

Compare geometric classes using exact squared distances up to similarity, reflection and automorphisms of the scheme. To certify a path, linearly interpolate the plane rows. If the rows remain fixed outside column C, identical nonzero signs at the two endpoints suffice for the 14 triple determinants and 35 quadruple determinants. In the general case use an exact Sturm sequence to exclude roots of these polynomials over the whole interval. Within each group sharing a base and signs, a star suffices for the graph. Between different bases check group representatives with matching signs. Two earlier reference models and an additional transformed reference serve as controls outside the sample. Absence of an edge does not prove disconnectedness.
