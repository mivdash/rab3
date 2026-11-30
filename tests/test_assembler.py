"""Testy pervogo etapa."""
import unittest
from pathlib import Path
from src.assembler import razbor_programmy, razbor_stroki


class TestAssembler(unittest.TestCase):

    def test_programma(self):
        """проверка разбора программы."""
        tekst = Path('tests/example.asm').read_text(encoding='utf-8')
        self.assertEqual(razbor_programmy(tekst), [
            {'A': 2, 'B': 130, 'C': 624},
            {'A': 3, 'B': 783, 'C': 947},
            {'A': 5, 'B': 230, 'C': 902},
            {'A': 6, 'B': 530, 'C': 939, 'D': 156},
        ])

    def test_neizvestnaya_komanda(self):
        """проверка неизвестной команды."""
        with self.assertRaises(ValueError):
            razbor_stroki('UNKNOWN 1')

    def test_argumenty(self):
        """проверка количества аргументов."""
        with self.assertRaises(ValueError):
            razbor_stroki('LOAD 1')

    def test_granicy(self):
        """проверка диапазона значений."""
        with self.assertRaises(ValueError):
            razbor_stroki('SQRT 1, 2, 256')