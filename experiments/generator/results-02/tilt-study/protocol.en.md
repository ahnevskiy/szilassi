# Tilts on the 65 × 65 grid

**English** · [Русский](protocol.md) · [All notes](../../../../README.md)

In series C at revision 983c017 compare 25, 49, 128, 129 and 257 equally spaced values of k in [−12, 12], including both endpoints. The primary comparison is 128 versus 25. The 128-level grid omits zero and the 129-level grid includes it. The spacing is uniform in the plane coefficient and nonuniform in the angle.

Use Go random numbers. For each of 10 seeds from 201 to 210 we plan 2,000,000 trials without early stopping. On each trial draw a contour seed and six independent integers in [0, D), where D is the product of the five sizes. Dividing by D/n and rounding down gives an index in the ordered set of n coefficients. All five configurations share the contour and six quantiles. Count contour construction failures, repeats and all first reasons for rejection. The separate control uses 100,000 original attempts at seed 20261227.

The primary metric is the number of successful embeddings per million attempts, including contour failures. Use a 95% Wilson interval for each rate and a two-sided exact McNemar test with Holm correction for the four comparisons with 25. Check each success separately using rational arithmetic in Python. Timings cover all five modes together.

Multiplying all k by a common nonzero factor changes the scale along the z axis and preserves the outcome. For odd n use consecutive integers from −(n−1)/2 to (n−1)/2 in the calculation. For 128 use odd integers from −127 to 127. To recover coordinates in the original normalization multiply z by max|k_int|/12. For a control compare classification at two scales.
