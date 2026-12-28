"""Build GitHub Pages from the reviewed offline viewers, without altering them.

Run python -B tools/build_pages.py --output _site in a clean checkout.
The output is portable under any URL prefix. Markdown and source links lead to
GitHub, which renders the equations and provides access to the data and code.
"""

import argparse
from html import escape
from html.parser import HTMLParser
from fractions import Fraction
import json
from pathlib import Path
import posixpath
import re
import shutil
from urllib.parse import unquote, urljoin, urlsplit

if __package__:
    from . import localization
else:
    import localization


ROOT = localization.ROOT
PAGES = ROOT / "tools/pages"
BLOB = "https://github.com/ahnevskiy/szilassi/blob/master/"
VIEWER_ASSETS = ("cmd/szilassi/lab.js", "cmd/szilassi/flow.js", "cmd/szilassi/viewer.js")
ASSET_TYPES = {".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".ico", ".webp", ".woff2"}


def sources():
    """Keep local runs, development files and solver inputs out of the site."""
    for path in (*localization.UI, *VIEWER_ASSETS):
        if path == "experiments/blind/eight-viewer.html":
            continue  # Template with @@MODELS@@, rendered as docs/eight.html.
        if path.endswith((".html", ".js")):
            yield path, ROOT / path
    for path in ("index.html", "robots.txt", "sitemap.xml"):
        if (PAGES / path).is_file():
            yield path, PAGES / path
    for source in sorted((PAGES / "assets").rglob("*")):
        rel = source.relative_to(PAGES)
        if (source.is_file() and source.suffix.lower() in ASSET_TYPES
                and not any(part.startswith(".") for part in rel.parts)):
            yield rel.as_posix(), source


class PageLinks(HTMLParser):
    """Check links in HTML, excluding source examples and inline JS strings."""

    def __init__(self, path, files):
        super().__init__()
        self.path = path
        self.files = files
        self.rewrites = {}

    def check(self, url, anchor=True):
        parts = urlsplit(url)
        if parts.scheme or parts.netloc or not parts.path:
            return
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(self.path), unquote(parts.path)))
        if dest.startswith(("/", "../")) or dest == ".." or "\\" in dest:
            raise ValueError(f"{self.path}: URL outside project: {url}")
        if dest in self.files and (not anchor or not dest.endswith(".js")):
            return
        if not anchor or dest.endswith(".html") or not (ROOT / dest).is_file():
            raise ValueError(f"{self.path}: missing destination: {url}")
        return urljoin(BLOB + self.path, url)

    def handle_starttag(self, tag, attrs):
        for key, url in attrs:
            if not url or key not in ("href", "src"):
                continue
            github = self.check(url, tag == "a")
            if github:
                # The initial URL works without JS. The viewer needs its original
                # relative path to pick the translated target at runtime.
                self.rewrites[url] = github


def publish_html(path, text, files):
    links = PageLinks(path, files)
    links.feed(text)
    links.close()
    if path == "docs/research-map.html":
        for chapter in localization.chapters(text, "const chapters = "):
            for _, href in chapter["links"]:
                links.check(href)
        # A link back to the project home is only needed on the hosted map.
        text = text.replace('<div class="kicker">', '<div class="kicker" id="site-title">', 1)
        text = text.replace('</body>', '''<script>
const siteTitle = document.getElementById("site-title");
const home = document.createElement("a");
home.href = szLocale.en ? "../" : "../?lang=ru";
home.style.cssText = "color:inherit;text-decoration:none";
home.title = szLocale.en ? "Project home" : "Главная страница проекта";
siteTitle.replaceWith(home);
home.append(siteTitle);
</script></body>''', 1)
    for local, github in links.rewrites.items():
        original = escape(local, quote=True)
        text = re.sub(r"""(?<![\w-])href=(["'])""" + re.escape(original) + r"\1",
                      lambda _: f'data-offline="{original}" href="{escape(github)}"', text)
    if path == "index.html":
        # Draw from the same labelled coordinates as the independent verifier.
        models = []
        for key in ("szilassi", "mizhaev", "rost-vigh"):
            src = ROOT / "experiments" / "surfaces" / "models" / (key + ".json")
            model = json.loads(localization.read(src))
            names = list(model["vertices"])
            points = [[float(Fraction(t)) for t in model["vertices"][v]] for v in names]
            faces = [[names.index(v) for v in face] for face in model["faces"].values()]
            models.append({"vertices": points, "faces": faces})
        if text.count("@@REFERENCE_MODELS@@") != 1:
            raise ValueError("The home page must have one model data slot")
        return text.replace("@@REFERENCE_MODELS@@", json.dumps(models, separators=(",", ":")))
    if "@@MODELS@@" in text:
        raise ValueError(f"{path}: gallery template has no embedded models")

    # The map creates some links after loading. Route both its dynamic links
    # and static anchors through the same language selection before resolving
    # repository paths. Keep the offline copy byte-for-byte unchanged.
    target = "function target(path) {"
    href = 'const href = link.getAttribute("href");'
    if text.count(target) != 1 or text.count(href) != 1:
        raise ValueError(f"{path}: expected the shared offline language runtime")
    base = json.dumps(urljoin(BLOB + path, "."))
    wrapper = r"""function target(path) {
    const url = localizedTarget(path);
    if (!url || /^(?:[a-z]+:|[#?\/])/i.test(url) || /\.html(?:[?#]|$)/i.test(url)) return url;
    return new URL(url, BASE_URL).href;
  }
  function localizedTarget(path) {""".replace("BASE_URL", base)
    return text.replace(target, wrapper).replace(href, 'const href = link.dataset.offline || link.getAttribute("href");')


def build(output):
    files = dict(sources())
    if output.is_symlink() or (output.exists() and (not output.is_dir() or any(output.iterdir()))):
        raise ValueError(f"Choose a new or empty output directory: {output}")
    output.mkdir(parents=True, exist_ok=True)
    for path, source in files.items():
        if source.is_symlink() or source.resolve() != source:
            raise ValueError(f"Refusing to publish a symbolic link: {source}")
        dest = output / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        if path.endswith(".html"):
            localization.save(dest, publish_html(path, localization.read(source), files))
        else:
            shutil.copyfile(source, dest)
    (output / ".nojekyll").touch()
    print(f"Built {len(files)} public files in {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("_site"))
    build(parser.parse_args().output)
