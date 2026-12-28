"""Check the bilingual archive without network access or third-party packages."""

import argparse
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
TOOLS = ROOT / "tools"
MANIFEST = TOOLS / "translations.json"
ENGLISH_REPORTS = {"research-overview.md", "blind-results.md", "generator-results.md"}
UI = (
    "docs/research-map.html",
    "docs/curvature-09-report.html",
    "docs/mizhaev-handles.html",
    "docs/strict15-search.html",
    "experiments/energy7/view.html",
    "docs/base-shapes.html",
    "docs/generator-path.html",
    "docs/blind.html",
    "docs/eight.html",
    "cmd/szilassi/view.html",
    "experiments/blind/eight-viewer.html",
    "experiments/blind/gallery.py",
    "experiments/generator/results-02/legacy-2020/models.html",
    "experiments/generator/results-02/fixed-base-02/witness/compare.html",
)
FORMULA = re.compile(r"\$\$[\s\S]*?\$\$|(?<!\\)\$(?:\\.|[^\n$])+\$")
FENCE = re.compile(r"^(~~~|```)([^\n]*)\n(.*?)^\1[ \t]*$", re.M | re.S)
LINK = re.compile(r"\]\(([^) \n]+)\)")
CYRILLIC = re.compile("[А-Яа-яЁё]")
SHARED = re.compile(r"(?s)// Embedded verbatim in the offline pages .*?\n\}\)\(\);")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def save(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def name(path):
    return path.relative_to(ROOT).as_posix()


def pairs():
    yield ROOT / "README.md", ROOT / "README.ru.md"
    yield ROOT / "LICENSES/README.md", ROOT / "LICENSES/README.ru.md"
    yield DOCS / "en/publications/README.md", DOCS / "publications.ru.md"
    for folder in (DOCS, DOCS / "publications", DOCS / "generator-results"):
        for path in sorted(folder.glob("*.md")):
            if path.name.endswith(".ru.md"):
                continue
            if path.name in ENGLISH_REPORTS or path.name == "localization.md":
                yield path, path.with_suffix(".ru.md")
            else:
                yield DOCS / "en" / path.relative_to(DOCS), path
    for path in sorted((ROOT / "experiments").rglob("*.md")):
        if not path.name.endswith(".en.md") and "replay" not in path.parts:
            yield path.with_suffix(".en.md"), path


def formulas(text):
    # Only the words inside these mathematical expressions change language.
    for source, target in [
        (r"\text{ не крайняя}", r"\text{ is nonextreme}"),
        (r"\rm крайняя", r"\rm extreme"),
        (r"\text{или}", r"\text{or}"),
        ("для профилей D+R и C+S, в том числе D+RT и C+SU",
         "for profiles D+R and C+S, including D+RT and C+SU"),
    ]:
        text = text.replace(source, target)
    return FORMULA.findall(text)


def anchor_exists(target, fragment):
    text = read(target)
    if f'id="{fragment}"' in text or f'name="{fragment}"' in text:
        return True
    if target.name == "research-map.html":
        data = chapters(text, "const chapters = ")
        if re.fullmatch(r"[1-9]\d*(?:\.[1-9]\d*)?", fragment):
            branch, _, step = fragment.partition(".")
            return int(branch) <= len(data) and (
                not step or int(step) <= len(data[int(branch) - 1]["steps"])
            )
    if target.name == "eight.html" and fragment in ("11450969", "15093349"):
        return True
    for heading in re.findall(r"^#+ (.+)$", text, re.M):
        if re.sub(r"[^\w -]", "", heading).lower().replace(" ", "-") == fragment:
            return True
    return False


def chapters(text, marker):
    return json.JSONDecoder().raw_decode(text.split(marker, 1)[1].lstrip())[0]


def references(path, text, canonical):
    """Compare destinations, ignoring translated heading slugs and navigation."""
    for url in LINK.findall(text):
        split = urlsplit(url)
        if split.scheme or split.netloc:
            if (split.netloc == "ahnevskiy.github.io" and split.path.startswith("/szilassi/")
                    and split.query == "lang=ru"):
                split = split._replace(query="")
            yield split.geturl()
            continue
        target = (path.parent / unquote(split.path)).resolve() if split.path else path
        dest = canonical.get(target, target)
        if dest in (canonical[path], ROOT / "README.md") and not split.fragment:
            continue
        # A map step or model ID must be identical in both languages.
        yield (dest, split.fragment if target.suffix != ".md" else "")


def check_journal(page, dictionary, issues):
    rows = re.findall(r'<li data-branch="([^"]+)"[^>]*>(.*?)</li>', page, re.S)
    entries = {}
    for branch, row in rows:
        match = re.search(r'href="publications/([^"]+)">([^<]+)</a><span class="meta">([^<]+)</span>', row)
        if not match or match[1] in entries or f'href="#{branch}"' not in row:
            issues.append("Check map publication row for branch " + branch)
            continue
        entries[match[1]] = (branch, unescape(match[2]), match[3])
    statuses = {"Открыто": "Open", "Доказано": "Proved", "Опровергнуто": "Refuted"}
    ru_index = read(DOCS / "publications.ru.md")
    en_index = read(DOCS / "en/publications/README.md")
    for note in (DOCS / "publications").glob("*.md"):
        translated = DOCS / "en/publications" / note.name
        if not translated.is_file():
            continue  # Reported by the language pair check.
        ru, en = read(note), read(translated)
        title = ru.partition("\n")[0].removeprefix("# ")
        translated_title = en.partition("\n")[0].removeprefix("# ")
        branch, label, status = entries.pop(note.name, ("", "", ""))
        if (label != title or dictionary.get(title) != translated_title
                or status not in statuses
                or f"[{branch} · {title}](publications/{note.name})" not in ru_index
                or f"[{branch} · {translated_title}]({note.name})" not in en_index
                or not ru.startswith(f"# {title}\n\n**{status}** · [Ветвь {branch}](../research-map.html#{branch})")
                or f"\n\n**{statuses[status]}** · [Branch {branch}](../../research-map.html#{branch})" not in en):
            issues.append("Check journal title, status and map branch for " + name(note))
    for file in entries:
        issues.append("Map links to unknown publication " + file)


def check_ranges(page, issues):
    """All bars share a 99.5–100% axis. Round each endpoint outwards."""
    def bounds(file, count):
        matches = []
        for line in read(DOCS / file).splitlines():
            digits = re.findall(r"99\{,\}(\d+)\\,\\%", line)
            if r"\sup" in line and len(digits) == count:
                matches.append([Decimal("99." + value) for value in digits])
        result, = matches
        return result

    try:
        initial, first = bounds("13-curvature-gap.md", 2)
        middle, = bounds("19-curvature-slices.md", 1)
        lower, upper = bounds("24-curvature-bound.md", 2)
        # The boxed estimate in note 31 spans two lines and uses decimal points.
        statement, = re.findall(r"\\boxed\{[^$]+?\\sup[^$]+?\\%\}", read(DOCS / "31-curvature-global.md"))
        start, end = [Decimal(x) for x in re.findall(r"(99\.\d+)\\,\\%", statement)]
        if start != lower or not lower < end < upper:
            issues.append("Check the refinement of the supremum interval in note 31")
        refined, = re.findall(r"\\boxed\{[^$]+?\\sup[^$]+?\\%\}", read(DOCS / "34-curvature-separation.md"))
        first34, end34 = [Decimal(x) for x in re.findall(r"(99\.\d+)\\,\\%", refined)]
        if first34 != lower or not lower < end34 < end:
            issues.append("Check the refinement of the supremum interval in note 34")
    except ValueError:
        issues.append("Check the supremum intervals in notes 13, 19, 24, 31 and 34")
        return
    expected = [("13", initial, first), ("17, 19", lower, middle),
                ("17, 24", lower, upper), ("17, 31", start, end),
                ("17, 34", first34, end34)]
    bars = re.findall(r'<b>§ ([\d, ]+)</b>.*?--lo:([\d.]+)%;--hi:([\d.]+)%.*?<span>(.*?)</span>', page)
    if len(bars) != len(expected):
        issues.append("Missing or unexpected curvature interval on the map")
    for (label, left, right, text), (ref, lo, hi) in zip(bars, expected):
        lo = lo.quantize(Decimal("0.000001"), rounding=ROUND_FLOOR)
        hi = hi.quantize(Decimal("0.000001"), rounding=ROUND_CEILING)
        if (label != ref or text != f"{lo} – {hi} %".replace(".", ",")
                or Decimal(left) != (lo - Decimal("99.5")) * 200
                or Decimal(right) != (100 - hi) * 200):
            issues.append("Check map interval and bar for § " + ref)
    # The final result is a point at this scale. Both ends of the certified
    # enclosure must give the same displayed digits and pixel position.
    try:
        interval = r"(0\.99795\d+)\s*<\s*C_\*\s*<\s*(0\.99795\d+)"
        pair, = re.findall(interval, read(DOCS / "39-curvature-supremum.md"))
        if pair not in re.findall(interval, read(DOCS / "17-curvature-peak.md")):
            issues.append("The enclosures in notes 17 and 39 disagree")
        (position, label), = re.findall(
            r'<b>§ 39</b>.*?--point:([\d.]+)%.*?<span class="estimate">(.*?)</span>', page
        )
        dictionary = chapters(page, '<script id="english-text" type="application/json">')
        for value in map(Decimal, pair):
            percent = value * 100
            point = (percent - Decimal("99.5")) * 200
            if (label != f"≈ {percent:.14f} %".replace(".", ",")
                    or dictionary.get(label) != f"≈ {percent:.14f}%"
                    or Decimal(position) != point.quantize(Decimal("0.000000000001"))):
                issues.append("Check the value and position of the supremum in § 39")
                break
    except ValueError:
        issues.append("Missing or repeated enclosure or map point for note 39")


def check_ui(sync, issues):
    core = read(TOOLS / "offline-language.js").strip()
    for path in UI:
        page = ROOT / path
        text = read(page)
        if len(SHARED.findall(text)) != 1:
            issues.append(path + " has no unique inline language runtime")
        elif SHARED.search(text)[0] != core:
            if sync:
                save(page, SHARED.sub(lambda _: core, text))
            else:
                issues.append(path + " needs --sync")
        if 'id="language"' not in text:
            issues.append(path + " has no language switch")
        dictionary = chapters(text, '<script id="english-text" type="application/json">')
        original = read(ROOT / "cmd/szilassi/viewer.js") if path == "cmd/szilassi/view.html" else text
        for match in re.finditer(r"""szLocale\.t\((['"])(.*?)\1\)""", original):
            if match[2].strip() not in dictionary:
                issues.append(f"{path} lacks a translation for {match[2][:40]}")
    page = read(DOCS / "research-map.html")
    ru = chapters(page, "const chapters = ")
    en = chapters(page, "const english = ")
    if len(ru) != len(en):
        issues.append("Research map branch counts differ")
    for i, (src, dst) in enumerate(zip(ru, en), 1):
        for key in ("links", "steps", "short"):
            if len(src[key]) != len(dst[key]):
                issues.append(f"Map branch {i} has mismatched {key}")
        if len(src["steps"]) != len(src["short"]):
            issues.append(f"Map branch {i} needs one short label per step")
        for j, (original, translated) in enumerate(zip(src["steps"], dst["steps"]), 1):
            if len(original) != len(translated):
                issues.append(f"Map step {i}.{j} has mismatched paragraphs")
        for label, url in src["links"]:
            if not url.startswith("https:") and not (DOCS / urlsplit(url).path).exists():
                issues.append(f"Map branch {i} has a missing link to {url}")
    dictionary = chapters(page, '<script id="english-text" type="application/json">')
    check_journal(page, dictionary, issues)
    check_ranges(page, issues)


def check(args):
    issues = []
    check_ui(args.sync, issues)
    seen, signatures = set(), {}
    links = equations = fences = 0
    files = list(pairs())
    canonical = {path: en for en, ru in files for path in (en, ru)}
    for en, ru in files:
        if not en.is_file() or not ru.is_file():
            issues.append(f"Missing language pair {name(en)} and {name(ru)}")
            continue
        a, b = read(en), read(ru)
        seen.update((en, ru))
        signatures[name(en)] = {
            "en": sha256(a.encode()).hexdigest(),
            "ru": sha256(b.encode()).hexdigest(),
        }
        if CYRILLIC.search(a.replace("Русский", "")):
            issues.append(name(en) + " contains untranslated Cyrillic text")
        terms = formulas(a)
        equations += len(terms)
        if terms != formulas(b):
            issues.append(name(en) + " has different mathematical expressions")
        # Plain text examples outside the numbered notes can include translated prose.
        blocks = [[(lang, body) for _, lang, body in FENCE.findall(s)
                   if lang != "text" or re.match(r"\d\d-", en.name)] for s in (a, b)]
        fences += len(blocks[0])
        if blocks[0] != blocks[1]:
            issues.append(name(en) + " has different fenced code")
        # The managed originals cite evidence as plain paths. The translations
        # add clickable references. Compare their journal metadata in check_ui.
        if ru.parent != DOCS / "publications":
            left, right = set(references(en, a, canonical)), set(references(ru, b, canonical))
            if left != right:
                issues.append(f"{name(en)} has different references: {left ^ right}")
        for path, text, alternate in ((en, a, ru), (ru, b, en)):
            targets = set()
            for url in LINK.findall(text):
                split = urlsplit(url)
                if split.scheme or split.netloc:
                    continue
                links += 1
                target = (path.parent / unquote(split.path)).resolve() if split.path else path
                targets.add(target)
                if not target.is_relative_to(ROOT) or not target.exists():
                    issues.append(f"{name(path)} has a missing or external file {url}")
                elif split.fragment and not anchor_exists(target, unquote(split.fragment)):
                    issues.append(f"{name(path)} has an unknown anchor {url}")
            # Algebraic owns the Russian publication files. Their language
            # navigation lives in the two indexes and on the interactive map.
            if path.parent != DOCS / "publications" and alternate not in targets:
                issues.append(name(path) + " is missing its language switch")
    for folder in (DOCS, ROOT / "experiments"):
        for path in folder.rglob("*.md"):
            if path not in seen and "replay" not in path.parts:
                issues.append(f"Unpaired document {name(path)}")
    if not args.record:
        previous = json.loads(read(MANIFEST)) if MANIFEST.is_file() else {}
        for file in sorted(set(previous) | set(signatures)):
            if previous.get(file) != signatures.get(file):
                issues.append(f"Review both languages for {file} before --record")
    if issues:
        raise SystemExit("\n".join(issues))
    if args.record:
        save(MANIFEST, json.dumps(signatures, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(f"Checked {len(signatures)} language pairs, {equations} math expressions, {fences} code blocks, "
          f"{links} local links, {len(UI)} offline pages and templates.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="refresh embedded copies of offline-language.js")
    parser.add_argument("--record", action="store_true", help="record reviewed translations after checks pass")
    check(parser.parse_args())
