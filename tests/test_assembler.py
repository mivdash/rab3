import unittest
from pathlib import Path
from src.assembler import razbor_programmy, razbor_stroki


class TestAssembler(unittest.TestCase):
    def test_programma(self):
        put = Path("tests/example.asm")
        komandy = razbor_programmy(put.read_text(encoding="utf-8"))
        self.assertEqual(komandy, [
            {"A": 2, "B": 130, "C": 624},
            {"A": 3, "B": 783, "C": 947},
            {"A": 5, "B": 230, "C": 902},
            {"A": 6, "B": 530, "C": 939, "D": 156},
        ])

    def test_oshibka(self):
        with self.assertRaises(ValueError):
            razbor_stroki("UNKNOWN 1")


if __name__ == "__main__":
    unittest.main()
