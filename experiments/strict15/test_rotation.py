"""Small independent checks. The full refutation replay is verify.py."""
from itertools import combinations, product
from pathlib import Path
import tempfile
import unittest

from . import audit, checkrup, rotations, transport


class RotationTest(unittest.TestCase):
    def test_rup_rejects_bogus_proofs(self):
        with tempfile.TemporaryDirectory() as root:
            cnf = Path(root) / "x.cnf"
            proof = Path(root) / "x.drup"
            cnf.write_text("p cnf 2 4\n1 2 0\n-1 2 0\n1 -2 0\n-1 -2 0\n",
                           encoding="ascii")
            proof.write_text("1 0\nd 1 2 0\n0\n", encoding="ascii")
            self.assertEqual(checkrup.check(cnf, proof)["additions"], 2)
            for bad in ["0\n", "1 0\n", "1 0\nd 0\n", "1 0\n3 0\n0\n"]:
                proof.write_text(bad, encoding="ascii")
                with self.assertRaises(ValueError):
                    checkrup.check(cnf, proof)
            cnf.write_text("p cnf 2 3\n1 2 0\n-1 2 0\n1 -2 0\n", encoding="ascii")
            proof.write_text("1 0\n0\n", encoding="ascii")
            with self.assertRaises(ValueError):
                checkrup.check(cnf, proof)

    def test_signed_xor(self):
        c = rotations.Clauses()
        v = [c.var(i) for i in range(3)]
        r = c.xor(v[0], -v[1], v[2])
        for bits in product([False, True], repeat=4):
            value = lambda x: bits[abs(x)-1] == (x > 0)
            ok = all(any(value(x) for x in row) for row in c.rows)
            self.assertEqual(ok, value(r) == (bits[0] ^ (not bits[1]) ^ bits[2]))

    def test_alternation_and_orbit_action(self):
        sample = audit.run()["maps"][7]
        p = transport.run()["groups"][7]["automorphisms"][1]
        test = rotations.RotationTest(sample, p)
        for n in (3, 4):
            for t in combinations(range(15), n):
                if n == 4 and test.one_orbit(*t):
                    with self.assertRaises(ValueError):
                        test.det(*t)
                    continue
                self.assertEqual(test.det(*t), test.det(*(p[i] for i in t)))
                self.assertEqual(test.det(*t), -test.det(t[1], t[0], *t[2:]))
        self.assertEqual(len(test.lines), 21)

    def test_chord_signs(self):
        # Independent check on exact integer representatives of open phase
        # sectors (units of pi/20). A determinant is negative precisely
        # when the sine is negative, reversed if the height order flips.
        sample = audit.run()["maps"][0]
        p = transport.run()["groups"][0]["automorphisms"][1]
        test = rotations.RotationTest(sample, p)
        test.chords()
        self.assertEqual(len(test.rows), 120)
        for m in range(1, 40, 2):
            for flip in (0, 1):
                bits = {}
                def assign(lit, bit):
                    bit = bool(bit) ^ (lit < 0)
                    self.assertEqual(bits.setdefault(abs(lit), bit), bit)
                for a,b in combinations(test.reps, 2):
                    for i,j in combinations(range(5), 2):
                        for k,l in combinations(range(5), 2):
                            q = test.det(test.group[i][a], test.group[j][a],
                                         test.group[k][b], test.group[l][b])
                            angle = (m + 4*(k+l-i-j)) % 40
                            assign(q, (angle > 20) ^ flip)
                    for r in range(5):
                        assign(test.var("chord", a, b, r), ((m+4*r) % 40 > 20) ^ flip)
                self.assertTrue(all(any(bits[abs(x)] == (x>0) for x in row) for row in test.rows))
