# Reusing and citing this work

**English** · [Русский](README.ru.md) · [Project](../README.md)

The licenses below cover Aleksey Ahnevskiy’s original contributions to [The Szilassi polyhedron](https://github.com/ahnevskiy/szilassi). Both allow commercial use and adaptation.

| What you reuse | Terms |
|---|---|
| Source code, tests, scripts, GPU kernels and code examples | [MIT](../LICENSE). Include the copyright and permission notices in copies or substantial portions of the software. |
| Research notes, translations, figures, original datasets and experiment reports | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). When sharing, credit the author, link to the source and license, retain supplied notices and indicate any changes. [Full license text](CC-BY-4.0.txt). |

For mixed files, apply the terms to the part you use. For example, the JavaScript in an interactive model is MIT licensed. Its original explanatory text and research data are under CC BY 4.0. Keep both notices when redistributing the complete page. The licenses apply only where copyright or related rights exist.

## Attribution and citation

An example for an adapted figure or dataset follows. Replace the link with the source you used and describe your own changes.

> Adapted from [The Szilassi polyhedron](https://github.com/ahnevskiy/szilassi) by Aleksey Ahnevskiy, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Vertex labels have been reordered.

Use [CITATION.cff](../CITATION.cff) for software citation. To make a result reproducible, include the note number or dataset name and a link pinned to the release or commit you used. See the [citation example](../docs/en/history.md#how-to-cite-a-result).

## Third-party materials

Third-party works retain their own terms, including when embedded in examples or reports.

- [The 59 twelve-face maps](../experiments/topology/maps12.txt) encode matrices from [Polyhedraproof v1.0.2](https://github.com/pirozhkov-andrei/polyhedraproof/tree/v1.0.2/data/matrices). Preserve [Andrei Pirozhkov’s MIT notice](../experiments/topology/LICENSE-matrices.txt) when redistributing these matrices. [Note 12](../docs/en/12-scope.md) explains the conversion.
- The [branch 10](../experiments/strict15/README.en.md) archive `strict15-diagnostics.zip` includes code from Andrei Pirozhkov’s [neighbourly package](https://github.com/pirozhkov-andrei/polyhedraproof/tree/dc8e4d355f39f93a17d0663f66891145cbefa152/packages/neighbourly). Keep its MIT notice in `pp/LICENSE` with that code.
- The [Mizhaev V2](../experiments/surfaces/models/mizhaev.json) and [Röst–Vígh](../experiments/surfaces/models/rost-vigh.json) reference models use tables from the original papers. [Note 03](../docs/en/03-inward-corners.md) links to the sources. The [43 models from the project’s own search](../docs/en/47-eight-sample.md) are separate data.
- The [external controls](../experiments/controls/README.en.md) identify their sources and versions. Check the original terms when obtaining models, dependencies or other materials separately.
