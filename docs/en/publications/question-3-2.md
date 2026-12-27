# Verify continuous paths

**Open** · [Branch 3.2](../../research-map.html#3.2) · [Русский](../../publications/question-3-2.md) · [Index](README.md)

## Research question

Build a graph of verified models. Link two models whenever the entire segment in coefficient space is certified admissible.

With a fixed base, only the z column changes. The determinants used in sign checks are linear along the segment. Repeat the `TestDeformation` check for 14 triples and 35 quadruples.

If a sign changes, examine the critical position. Moving the base requires other checks. A missing edge in a finite graph does not establish disconnectedness.

A relabelling and coordinate alignment were found for trial 65,952 and the a = 1 reference model. See the [path certificate](../../../experiments/generator/bridge.json).
