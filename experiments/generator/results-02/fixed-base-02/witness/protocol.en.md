# 02 · When a million attempts are insufficient

**English** · [Русский](protocol.md) · [All notes](../../../../../README.md)

27 December 2026 · Follow-up to fixed-base-02 · Exploratory experiment after reviewing the results

In the control, 255 bases gave zero hits in a million trials each. For 79 of them the signs of triples of lines agree with the dictionary of archived hits up to a change of starting point and reflection. We will try to obtain explicit solutions with the same six points and the same gluing A. The aim is to find and rigorously verify examples missed by random sampling.

Use the existing finite enumeration of 21 cases in TestCurvatureSigns. For each of the 300 control bases, compare the signs in its plane with the allowed cases while keeping the original labeling. For compatible cases construct strict linear inequalities in the six coefficients. First search for a rational solution, then try scaling and rounding to the original indices −60…60 while checking the inequalities. Coefficient shifts corresponding to linear transformations of space that fix the base plane pointwise are allowed.

Independently verify each claimed construction. Reconstruct the 14 rational vertices and check the faces, genus 1 and all 21 intersections. Count examples on the original grid and rational examples off the grid separately. Use contours with known hits as positive controls. Save certificates, original numbers and code. Check every claim that a system of linear inequalities has no solution by an exact linear combination. Failure to find a witness will not count as proof that the polyhedron is impossible.

Exclude directed search from the numerators of the random series. Do not use unverified heuristics for pruning. Take the input data from the unchanged fixed-base-02 snapshot. The SHA-256 of the table of 300 bases is `aa915239c1f3afd7c3da5165c77678f2188454e62444ebe144ec52b4a95e5e5a`. There are no paid calls.

> **Publication note.** The hash above is for the [original experiment table](../per-base.csv) with CRLF line endings. The same table in the repository with LF endings has SHA-256 `55dce381f7844fcaeb8d7137df55136928833532cb829bbc4a15bc908482242f`.
