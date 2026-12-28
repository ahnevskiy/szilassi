"""Cross-check the two independent certificates of the K15 sample."""
from itertools import islice
import unittest

from . import audit, transport
from ..topology import large


class CatalogueTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.primary = audit.run()
        cls.secondary = transport.run()

    def test_invariants(self):
        self.assertEqual(self.primary["inputSha256LF"], self.secondary["catalogSHA256"])
        self.assertEqual(self.secondary["pairsChecked"], 120)
        self.assertEqual(self.secondary["inputsPerScheme"],
                         [4, 4, 4, 3, 4, 4, 4, 4, 4, 4, 3, 4, 3, 3, 4, 4])
        self.assertEqual(self.primary["controls"]["szilassi"]["genus"], 1)
        self.assertEqual(self.primary["controls"]["tetrahedron"]["genus"], 0)
        self.assertEqual(self.secondary["controls"]["szilassi"], 42)
        self.assertEqual(self.secondary["controls"]["tetrahedron"], 24)

    def test_groups_match_element_by_element(self):
        for a, b in zip(self.primary["maps"], self.secondary["groups"], strict=True):
            self.assertEqual(a["id"], b["scheme"])
            flags = a["minimizingFlags"]
            permutations = {tuple(int(s[flags[0].index(x)], 16) for x in audit.DIGITS)
                            for s in flags}
            self.assertEqual(permutations, set(map(tuple, b["automorphisms"])))
            self.assertEqual(len(permutations), 5)
            for name, count in zip(("faces", "edges", "vertices", "flags"),
                                   (3, 21, 14, 84)):
                self.assertEqual(b[name]["orbitsBySize"], {5: count})
                self.assertEqual(b[name]["cellsByStabilizerOrder"], {1: count * 5})

    def test_transport_witnesses(self):
        # Apply the published permutation directly, without calling either
        # isomorphism procedure or using the order of the input triangles.
        for i, (src, entry) in enumerate(zip(islice(large.cyclic15(), 60),
                                             self.secondary["witnesses"], strict=True), 1):
            self.assertEqual(entry["input"], i)
            p = entry["permutation"]
            self.assertEqual(sorted(p), list(range(15)))
            got = {"".join(sorted(audit.DIGITS[p[v]] for v in t)) for t in src}
            self.assertEqual(got, set(self.primary["maps"][entry["scheme"]-1]["word"].split()))

    def test_bad_controls(self):
        word = self.primary["maps"][0]["word"]
        for broken in (word + " 012", word[4:], "00f " + word[4:]):
            with self.assertRaises(ValueError):
                audit.reconstruct(15, broken)
        # Minimal triangulation of RP^2. Every edge occurs twice and every
        # polygon closes, but consistent boundary orientations cannot exist.
        with self.assertRaisesRegex(ValueError, "orientation mismatch"):
            audit.reconstruct(6, "012 013 024 035 045 125 134 145 234 235")


if __name__ == "__main__":
    unittest.main()
