"""Check the bilingual archive without network access or third-party packages."""

import argparse
from hashlib import sha256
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
        for label, url in src["links"]:
            if not url.startswith("https:") and not (DOCS / urlsplit(url).path).exists():
                issues.append(f"Map branch {i} has a missing link to {url}")
    dictionary = chapters(page, '<script id="english-text" type="application/json">')
    for note in (DOCS / "publications").glob("*.md"):
        title = read(note).splitlines()[0].removeprefix("# ")
        if title not in dictionary or f'href="publications/{note.name}"' not in page:
            issues.append("Check map entry for " + name(note))


def check(args):
    issues = []
    check_ui(args.sync, issues)
    seen, signatures = set(), {}
    links = equations = 0
    for en, ru in pairs():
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
        if ru.parent == DOCS / "publications":
            for original, translated in (("Открыто", "Open"), ("Доказано", "Proved"), ("Опровергнуто", "Refuted")):
                if ("**" + original + "**") in b and ("**" + translated + "**") not in a:
                    issues.append(name(en) + " has an inconsistent journal status")
        if re.match(r"\d\d-", en.name):
            terms = formulas(a)
            equations += len(terms)
            if terms != formulas(b):
                issues.append(name(en) + " has different mathematical expressions")
            if re.findall(r"(?ms)^~~~.*?^~~~", a) != re.findall(r"(?ms)^~~~.*?^~~~", b):
                issues.append(name(en) + " has different fenced code")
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
    print(f"Checked {len(signatures)} language pairs, {equations} math expressions, "
          f"{links} local links, {len(UI)} offline pages and templates.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="refresh embedded copies of offline-language.js")
    parser.add_argument("--record", action="store_true", help="record reviewed translations after checks pass")
    check(parser.parse_args())
