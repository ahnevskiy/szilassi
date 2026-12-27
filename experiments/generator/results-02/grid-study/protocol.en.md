# Comparing grids in series C

**English** · [Русский](protocol.md) · [All notes](../../../../README.md)

The main question is whether reducing the grid spacing of the base in a unit square while keeping the tilt distribution fixed helps find more embedded surfaces. Revision 983c017. Retain gluing A, the computations and the rejection rules from Note 07. The input coordinates are integers during computation. For geometric comparisons divide all three spatial coordinates by the grid width minus one.

Compare 5, 9, 17, 33, 65, 129 and 257 points on each axis. Pair the series by trial number. On each grid run a million attempts for each of the five seeds 101–105, giving 5 million per grid. Continue after a success. The random values for the contour generator and six tilts are identical for matching trial numbers. Point selection, rejection and closure can proceed differently. Count hits per attempt and also per completed contour. Keep repeats. For comparison with 17 use the count of discordant outcomes and a two-sided exact McNemar test with Holm correction for six comparisons. Use 95% Wilson intervals for individual estimates.

The previous series with seed 20261227 serves solely as an implementation check and is excluded from the statistics. On the first 100,000 numbers of this stream compare all seven grids with direct calls and verify that 17×17 matches the original archive. For every successful model additionally check the rational sections with a separate program.
