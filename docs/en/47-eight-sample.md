# 47. All 43 hits from the eight-plane search

**English** · [Русский](../47-eight-sample.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.1](../research-map.html#9.1) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

[Interactive models](../curvature-09-report.html) · [CSV](../../experiments/curvature9/sample.csv) · [Planes and face cycles](../../experiments/curvature9/complete8.json) · [Types](../../experiments/curvature9/types8.json)

**Observation.** All 24 Mizhaev V2 and 19 Röst–Vígh hits have a tetrahedral hull. At the four extreme vertices the angular defect is positive. All 20 other vertices lie strictly inside and have negative defect. Both reference models give the same result. [Note 48](48-eight-hull.md) proves it for both entire gluing classes by a separate argument.

## Inputs and checks

The frozen sample is the complete list of successes in `blind-eight-billion-03`, algorithm `blind-planes-v1`, seed 2026122718, inclusive coefficient range −64 to 64 and inclusive trial range 10,001 to 1,000,010,000. The file records 998,301,176 empty and 1,698,781 degenerate trials. We regenerate the successful inputs and check the accounting. The other trials were not rerun.

1. [Replay](../../experiments/curvature9/measure.py) checks SHA-256 for both input files, unique matching trial numbers, the original planes, face cycles, genus and all 28 pairwise contacts. All face permutations are considered, including the induced vertex map and undirected cycles.
2. Intersect triples of planes over the rationals. For each noncollinear triple of points, test whether the other points lie in a single closed half-space. Ranks 3, 2, 1, 0 of supporting normals at a point distinguish extreme points, relative interiors of edges and facets, and the interior. All tetrahedral barycentric coordinates are checked separately.
3. For each simple face use its true interior angles, including reflex angles. Exact turn signs and outward-rounded rational intervals for angles give the same signs at all 1,080 vertices of the 45 models. Each defect interval has width below $10^{-14}$ radians. The enclosure of the sum contains $-8\pi$, as required by genus three.
4. An [independent calculation](../../experiments/curvature9/independent.py) via spherical areas at 80-digit precision checks the intervals and all 318 signs, also on [two additional rational examples](../../experiments/curvature9/witness.py), 1,128 vertices in total. This numerical cross-check supplements the exact signs.

## Defects and energy

$$
K_v=2\pi-\sum_{f\ni v}\alpha_{fv},\qquad P=\sum_v\max(K_v,0),\qquad E=\sum_v K_v^2.
$$

M denotes Mizhaev V2 and R denotes Röst–Vígh. Dashes indicate the separate reference models. For hits the hull labels are strings of three plane numbers. Values are rounded to six decimal places, with $P$ in radians and $E$ in radians squared. Sample minima occur at trials 223197036 and 981644436 respectively. The infima over whole classes are studied in [Notes 51](51-eight-identity.md)–[54](54-eight-gap.md).

| Type | Trial | Positive vertices | P | E |
|---|---:|---|---:|---:|
| M | — | 20 24 5 8 | 18.463476 | 245.529897 |
| R | — | 1 2 3 4 | 20.973625 | 268.916408 |
| M | 11450969 | 034 047 125 156 | 23.836164 | 311.793317 |
| M | 15093349 | 035 037 124 246 | 24.343508 | 355.298495 |
| M | 30031202 | 012 123 456 457 | 24.150259 | 322.504597 |
| R | 31670895 | 016 017 235 345 | 23.419903 | 317.965370 |
| M | 45525955 | 024 156 234 567 | 20.713400 | 307.019872 |
| R | 46806971 | 012 023 457 567 | 22.479052 | 304.098749 |
| M | 55914120 | 034 126 156 347 | 22.571515 | 302.474539 |
| M | 68298506 | 036 056 127 147 | 20.327474 | 280.001327 |
| R | 116289329 | 016 056 237 247 | 23.542289 | 304.800505 |
| R | 157792931 | 027 067 135 345 | 19.079373 | 262.635487 |
| R | 192508257 | 015 145 236 237 | 23.868642 | 317.531348 |
| R | 216280344 | 045 123 237 456 | 24.174014 | 323.844687 |
| M | 223197036 | 046 125 235 467 | 19.172679 | 261.250397 |
| M | 265676872 | 067 123 134 567 | 21.097367 | 285.913159 |
| M | 277924579 | 014 145 236 267 | 21.069716 | 285.895633 |
| R | 292430657 | 035 135 246 467 | 20.724340 | 271.913070 |
| R | 342712818 | 015 035 267 467 | 21.267611 | 281.201990 |
| M | 353324064 | 024 124 356 357 | 22.305873 | 287.603796 |
| R | 366368397 | 056 127 247 356 | 21.676526 | 276.973351 |
| M | 380938351 | 045 136 245 367 | 23.029975 | 301.710062 |
| R | 391156683 | 045 137 245 367 | 22.005218 | 294.274668 |
| R | 407977754 | 024 136 137 245 | 23.676104 | 313.708312 |
| M | 410534710 | 017 147 256 356 | 22.505685 | 299.298465 |
| R | 459116269 | 047 067 123 135 | 23.037278 | 321.548757 |
| M | 508275803 | 024 157 234 567 | 24.353250 | 342.239098 |
| M | 516660822 | 057 134 146 257 | 22.368604 | 290.883505 |
| M | 547621329 | 013 015 246 467 | 20.200760 | 322.486654 |
| M | 568945838 | 016 046 235 257 | 24.231174 | 329.558518 |
| M | 599338849 | 024 137 245 367 | 22.998229 | 316.496855 |
| M | 603334205 | 045 136 236 457 | 22.536280 | 311.305814 |
| M | 704973153 | 036 067 125 245 | 20.881332 | 268.186709 |
| R | 733558206 | 045 123 236 457 | 23.508169 | 297.330905 |
| R | 747821613 | 012 014 357 567 | 22.815447 | 299.580209 |
| M | 769820440 | 046 157 257 346 | 24.579644 | 334.552042 |
| R | 805445363 | 016 067 234 245 | 20.490304 | 269.635182 |
| R | 820902091 | 013 135 246 467 | 22.683408 | 295.352211 |
| M | 844300596 | 034 126 127 345 | 21.392853 | 271.836483 |
| R | 872910943 | 046 123 135 467 | 23.685477 | 324.640443 |
| R | 915288931 | 024 136 167 245 | 21.781713 | 285.256909 |
| M | 942215173 | 036 037 125 145 | 22.972714 | 323.224294 |
| M | 957668038 | 012 025 346 347 | 22.133061 | 311.096051 |
| R | 981644436 | 014 145 267 367 | 19.175619 | 250.715136 |
| M | 998121104 | 037 137 246 256 | 21.314951 | 286.450897 |
