"""Exercise the offline queue display without opening a database or starting a job."""

import copy
import unittest

from . import display


class DisplayTests(unittest.TestCase):
    def setUp(self):
        self.data = dict(
            phase="running", updated="2026-12-27T23:27:22+03:00", seed=2026122718,
            first=10001, goal=1000000000, done=582400000, blocks=11648,
            found=28, hits=28, degenerate=988793, empty=581411179, recentRate=11600,
            byGenus={"3": 28}, byType={"mizhaev": 16, "rost-vigh": 12},
        )

    def panels(self):
        original = copy.deepcopy(self.data)
        html = display.render(self.data)
        self.assertEqual(self.data, original)
        en, rest = html.split('<template id="ru">')
        ru, script = rest.split("</template>")
        return en, ru, script

    def test_default_and_language_switch(self):
        en, ru, script = self.panels()
        self.assertIn('<html lang="en">', en)
        self.assertIn('<meta http-equiv="refresh" content="15">', en)
        self.assertIn("58.240% · Running · 8 planes", en)
        self.assertIn('href="?lang=ru">Русский</a>', en)
        self.assertIn('href="?lang=en">English</a>', ru)
        self.assertIn('new URLSearchParams(location.search).get("lang") === "ru"', script)
        self.assertIn('document.documentElement.lang = "ru"', script)
        for panel in en, ru:
            self.assertIn('aria-valuenow="58.240000"', panel)
            self.assertIn("582 400 000", panel)
            self.assertIn("Seed 2026122718", panel)
            self.assertIn("10 001 – 1 000 010 000", panel)
            self.assertIn("python -B run.py --pause", panel)
            self.assertIn("python -B run.py --resume", panel)
            self.assertIn('href="progress.json"', panel)
            self.assertIn('href="history.log"', panel)
        self.assertIn("Genus 3 — 28", en)
        self.assertIn("Род 3 — 28", ru)
        self.assertIn("Mizhaev V2</span><b>16</b><small>57.1%", en)
        self.assertIn("Мижаев V2</span><b>16</b><small>57,1 %", ru)
        self.assertIn("Röst–Vígh</span><b>12</b><small>42.9%", en)
        self.assertIn("10 h 00 min", en)
        self.assertIn("10 ч 00 мин", ru)
        self.assertIn("Around 09:27 · 2026-12-28", en)
        self.assertIn("Около 09:27 · 28.12.2026", ru)

    def test_phases_and_stale_warning(self):
        for phase, (english, russian) in display.LABEL.items():
            with self.subTest(phase=phase):
                self.data["phase"] = phase
                en, ru, script = self.panels()
                self.assertIn(f'id="status">{english}</span>', en)
                self.assertIn(f'id="status">{russian}</span>', ru)
                active = phase in ("starting", "running", "retry")
                self.assertIn(f"if (!{str(active).lower()} ||", script)
                self.assertIn("No updates for over three minutes", en)
                self.assertIn("Обновлений нет больше трёх минут", ru)
                self.assertIn("Estimate out of date", script)
                self.assertIn("Прогноз устарел", script)

    def test_details_are_escaped_and_preserve_diagnostics(self):
        self.data.update(phase="retry", device="GPU <test>",
                         detail="Повтор через 20 с. </template><script>alert(1)</script>")
        en, ru, _ = self.panels()
        for panel in en, ru:
            self.assertIn("GPU &lt;test&gt;", panel)
            self.assertIn("&lt;/template&gt;&lt;script&gt;alert(1)&lt;/script&gt;", panel)
        self.assertIn("Retry in 20 s.", en)
        self.assertIn("Повтор через 20 с.", ru)
        self.data.update(phase="paused", detail="Архив проверен. Для старта запустите python -B run.py.")
        en, ru, _ = self.panels()
        self.assertIn("Archive verified. To start, run python -B run.py.", en)
        self.assertIn(self.data["detail"], ru)

    def test_no_hits_no_estimate_and_unclassified_models(self):
        self.data.update(recentRate=0, hits=0, found=0, byGenus={}, byType={})
        en, ru, _ = self.panels()
        self.assertIn("Waiting for a speed estimate", en)
        self.assertIn("После оценки скорости", ru)
        self.assertNotIn("Unclassified", en)
        self.assertNotIn("Не проверено", ru)
        self.data.update(phase="complete", done=self.data["goal"], hits=5,
                         byType={"other": 2, "unclassified": 3})
        en, ru, _ = self.panels()
        self.assertIn("All blocks saved", en)
        self.assertIn("Все блоки сохранены", ru)
        self.assertIn("No match</span><b>2</b><small>40.0%", en)
        self.assertIn("Unclassified</span><b>3</b><small>60.0%", en)
        self.assertIn("Не проверено</span><b>3</b><small>60,0 %", ru)
        self.assertIn("Gluings that match neither reference", en)
        self.assertIn("Для части моделей тип пока не определён", ru)
