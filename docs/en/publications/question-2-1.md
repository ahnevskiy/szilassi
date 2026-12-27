# From a random outline to seven planes

**Open** · [Branch 2.1](../../research-map.html#2.1) · [Русский](../../publications/question-2-1.md) · [Index](README.md)

## Research question

Repeat the planar experiment with `go run . -v 6 -r 1000 -seed 42 -img map.png`. The generator rejects repeated vertices, collinear consecutive triples, and contacts or crossings of nonadjacent sides. It also checks the closing edge.

Replay the outline and tilts by seed and trial number. With seed 20261227, the only hit among 100,000 trials in series C was trial 65,952.

For each side `Ax + By = D` of the base, construct the plane `Ax + By + Cz = D`. Normalize the coefficients consistently. Use the gluing triples to compute the eight remaining vertices.

The seed 20261227 and trial number 65,952 suffice to repeat the hit in series C. See the [original protocol](../../../experiments/generator/protocol.en.md).
