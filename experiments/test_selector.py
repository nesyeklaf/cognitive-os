import unittest
from itertools import product
from selector import plan


class Plans(unittest.TestCase):
    def test_catalog(self):
        names = ["review", "debug", "ground", "prove", "stress-test"]
        self.assertEqual(plan("small")["catalog"], names)
        for name in names + ["plain"]:
            p = plan(name)
            self.assertEqual(p["catalog"], [])
            self.assertEqual(p["expand"], None if name == "plain" else name)
            self.assertFalse(p["can_publish"])

    def test_menu(self):
        for size in range(1, 6):
            for seq in product("123", repeat=size):
                for sep in (", ", " + ", " "):
                    expected = [int(x) for x in sorted(set(seq), key=seq.index)]
                    self.assertEqual(
                        plan("menu", sep.join(seq)),
                        dict(ids=expected, can_publish=False),
                    )

    def test_no_partial_results(self):
        for text in (
            "",
            "5",
            "1 + 4",
            "2,,3",
            "1,3 + publish",
            "21",
            "2 +",
            "1\n2",
            "alles",
        ):
            self.assertEqual(plan("menu", text), dict(ids=None, can_publish=False))
        for args in [("menu",), ("unknown",), ("small", "2")]:
            with self.assertRaises(ValueError):
                plan(*args)


if __name__ == "__main__":
    unittest.main()
