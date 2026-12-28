# Languages and publication workflow

**English** · [Русский](localization.ru.md) · [All notes](../README.md)

English is the default for public readers. The Russian texts retain their published paths so existing citations continue to work. A translation describes the same work, with the same authorship, date, scope and level of verification. Use the commit permalink for the version you cite.

## Find a document

| Material | English | Russian |
|---|---|---|
| Repository index | [README.md](../README.md) | [README.ru.md](../README.ru.md) |
| Research overview | [Overview](research-overview.md) | [Russian overview](research-overview.ru.md) |
| Numbered notes, search guides and historical reports | [English directory](en/) | [Original directory](./) |
| Journal questions | [English index](en/publications/README.md) | [Russian index](publications.ru.md) |
| Protocols and verification in `experiments/` | Adjacent `*.en.md` files | Original `*.md` files |
| Offline tools | [Map](research-map.html) · [Lab](../cmd/szilassi/view.html) | [Map](research-map.html?lang=ru) · [Lab](../cmd/szilassi/view.html?lang=ru) |
| Branch 07 · Seven-face energy | [Model and flow](../experiments/energy7/view.html) | [Russian model and flow](../experiments/energy7/view.html?lang=ru) |
| Branch 09 · Eight-face curvature | [43 hits and limits](curvature-09-report.html) | [Russian report](curvature-09-report.html?lang=ru) |
| Branch 09 · Three openings | [Mizhaev V2](mizhaev-handles.html) | [Russian viewer](mizhaev-handles.html?lang=ru) |
| Branch 10 · Plane search | [15 faces](strict15-search.html) | [Russian viewer](strict15-search.html?lang=ru) |

Open the HTML files from a downloaded checkout. English is the default. Use the language link or add `?lang=ru` before the fragment, for example [branch 08.5 in Russian](research-map.html?lang=ru#8.5). Switching reloads the page. The fragment survives, but transient controls can reset. Export a lab trajectory as JSON before switching. The portable viewer embeds both languages.

Set `SZILASSI_LANG=ru` to get Russian messages from the original polygon command and the seven-plane Szilassi command. The separate blind-search CLI uses English. Newly prepared background queues contain a bilingual progress page. A running queue keeps the files installed at setup. Do not edit an active run to update its presentation.

## Publishing the interactive site

[GitHub Pages](https://ahnevskiy.github.io/szilassi/) serves the interactive map and viewers. The [workflow](../.github/workflows/pages.yml) runs after pushes to `master`. A failed language or site check prevents that deployment. Algebraic owns the journal export. Publish its selection first, then update both indexes, translations and the language record in the next commit.

For a local preview use Python 3.10 or later. The [builder](../tools/build_pages.py) requires a new or empty output directory. It embeds the reference models, keeps the interactive pages on the site and sends readers to GitHub for Markdown, source and archives. To preview, open the local address printed by the server.

~~~sh
python -B -m unittest tools.test_build_pages
python -B tools/build_pages.py --output _site
python -B -m http.server 8000 --bind 127.0.0.1 --directory _site
~~~

## Keep a translation aligned

1. Edit each mathematical argument in both languages in the same change. Preserve labels, assumptions, equations, coefficients, proof status, citations, seeds, trial ranges and exact commands. Use “angular defect”, “gluing”, “extreme vertex” and “convex hull” consistently.
2. Keep links within the reader’s language. The two search summaries and the research overview use English at their original paths and `.ru.md` for Russian. New numbered notes keep their Russian path under `docs/` with the English equivalent under `docs/en/`.
3. Algebraic owns the Russian files in `docs/publications/` and the marked publication sections of the map. Publish changes through its preview and approval workflow. Leave those exports intact. Translate each changed entry under `docs/en/publications/` and update both indexes and the map dictionary. The Russian index supplies the reverse links for the managed originals. An open journal question can have a checked partial answer.
4. Keep the first `const chapters` array in the map readable by Algebraic. Match branch and step positions in the English array. Update the inline `english-text` dictionaries when changing labels. The shared code in [offline-language.js](../tools/offline-language.js) is embedded for offline use. For the generated galleries update their templates and regenerate the pages.
5. Review the content and the rendered result. The checker compares mathematical expressions and fenced commands across all pairs. It checks local links, compares reference targets outside the managed journal entries and matches journal titles, statuses and branch numbers against the map. For branch 08 it checks five intervals for the supremum of the curvature share and their bar widths against Notes 13, 19, 24, 31 and 34. It checks the final point on the same axis against the enclosure in Notes 17 and 39. The language check also covers the offline pages for branches 07 and 09. Each experiment has its own [reproduction instructions](en/reproduce.md). Headings can have different translated anchors. Plain text examples outside numbered notes can include translated prose. It records text hashes to detect changes. It cannot certify mathematical equivalence of translated prose.

Run the following from the root with Python 3.10 or later. No network or third-party packages are needed.

~~~sh
python -B tools/localization.py
~~~

After editing the shared browser code, synchronize the standalone copies. After reviewing the translations, update the version record and check it again.

~~~sh
python -B tools/localization.py --sync --record
python -B tools/localization.py
~~~

The record uses SHA-256 of UTF-8 text with normalized line endings. Commit [the record](../tools/translations.json) with the reviewed texts. Numeric data, exported JSON, model identifiers and the private Algebraic notebook are independent of the display language.
