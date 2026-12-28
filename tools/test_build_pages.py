"""Run with python -B -m unittest tools.test_build_pages from the project root."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote, urlsplit

from tools import build_pages as pages


class PagesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.site = Path(tmp.name) / "szilassi"
        pages.build(cls.site)
        cls.map = (cls.site / "docs/research-map.html").read_text(encoding="utf-8")

    def test_viewers_and_language_links(self):
        self.assertTrue((self.site / ".nojekyll").is_file())
        self.assertTrue((self.site / "docs/eight.html").is_file())
        self.assertFalse((self.site / "experiments/blind/eight-viewer.html").exists())
        self.assertFalse(list(self.site.rglob("*.md")))
        for path in pages.VIEWER_ASSETS:
            self.assertEqual((self.site / path).read_bytes(), (pages.ROOT / path).read_bytes())
        self.assertIn('href="../cmd/szilassi/view.html"', self.map)
        self.assertIn('data-offline="01-szilassi.md" href="' + pages.BLOB + 'docs/01-szilassi.md"', self.map)
        self.assertNotIn("data-offline=", pages.localization.read(pages.ROOT / "docs/research-map.html"))

    def test_home_and_references(self):
        html = (self.site / "index.html").read_text(encoding="utf-8")
        models = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html)[1])
        self.assertEqual([(len(m["faces"]), len(m["vertices"])) for m in models],
                         [(7, 14), (8, 24), (8, 24)])
        for model in models:
            for face in model["faces"]:
                self.assertEqual(len(face), len(set(face)))
                self.assertTrue(all(0 <= i < len(model["vertices"]) for i in face))
        for href in re.findall(r'data-alt="([^"]+)"', html):
            self.assertTrue((pages.ROOT / href).is_file(), href)
        for link in re.findall(r'href="([^"]+)"', html):
            if link.startswith(pages.BLOB):
                self.assertTrue((pages.ROOT / link[len(pages.BLOB):]).is_file(), link)
        self.assertIn('id="site-title"', self.map)
        sitemap = ET.parse(self.site / "sitemap.xml")
        for url in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
            self.assertTrue(url.text.startswith("https://ahnevskiy.github.io/szilassi/"))
            dest = url.text.removeprefix("https://ahnevskiy.github.io/szilassi/") or "index.html"
            self.assertTrue((self.site / dest).is_file(), dest)

    def test_missing_and_out_of_prefix_links_fail(self):
        for tag in ('<a href="/docs/eight.html">', '<img src="absent.png">',
                    '<a href="../../README.md">', '<a href="%2e%2e/README.md">'):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                pages.publish_html("index.html", tag, {})
        with self.assertRaises(ValueError):
            pages.build(self.site)

    def test_strict15_diagrams_match_published_coordinates(self):
        from experiments.strict15.coordinates import check

        page = pages.localization.read(self.site / "docs/strict15-search.html")
        data = pages.localization.chapters(page, '<script id="strict15-data" type="application/json">')
        source = pages.ROOT / "experiments/strict15/evidence/selection.json"
        selected = json.loads(source.read_bytes())
        self.assertEqual(selected.keys(), data["groups"].keys())
        self.assertEqual(len(data["store"]), 48)
        checked = {}
        for key, rows in selected.items():
            for entry, row in zip(data["groups"][key], rows, strict=True):
                if entry not in checked:
                    case = {"scheme": row["scheme"], "planes": row["planes"]}
                    computed = check(case, details=True)
                    computed.update(ref=row["ref"], clique=row["clique"])
                    self.assertEqual(json.loads(json.dumps(computed)), data["store"][entry], row["ref"])
                    checked[entry] = row
                self.assertEqual(checked[entry], row)
        self.assertEqual(checked.keys(), data["store"].keys())

    @unittest.skipUnless(shutil.which("node"), "Node checks the actual JS link resolver")
    def test_runtime_links_in_both_languages(self):
        # Exercise the deployed code, including the links generated after load.
        start = self.map.index("function target(path)")
        end = self.map.index("for (const link of document.querySelectorAll", start)
        chapters = pages.localization.chapters(self.map, "const chapters = ")
        urls = [url for chapter in chapters for _, url in chapter["links"]]
        script = self.map[start:end] + """
        const urls = JSON.parse(require("fs").readFileSync(0, "utf8"));
        let en = true;
        const english = urls.map(target);
        en = false;
        console.log(JSON.stringify([english, urls.map(target)]));
        """
        result = subprocess.run(["node", "-e", script], input=json.dumps(urls),
                                capture_output=True, check=True, encoding="utf-8")
        english, russian = json.loads(result.stdout)
        self.assertIn(pages.BLOB + "docs/en/blind.md#eight-hits", english)
        self.assertIn(pages.BLOB + "docs/blind.md#eight-hits", russian)
        self.assertIn("../cmd/szilassi/view.html?lang=ru", russian)
        for url in english + russian:
            if url.startswith(pages.BLOB):
                path = unquote(urlsplit(url[len(pages.BLOB):]).path)
                self.assertTrue((pages.ROOT / path).is_file(), url)
            elif not urlsplit(url).scheme and not url.startswith("#"):
                self.assertTrue((self.site / "docs" / urlsplit(url).path).is_file(), url)


if __name__ == "__main__":
    unittest.main()
