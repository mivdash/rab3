"""Tests for the specification and invalid operands."""
import unittest
from pathlib import Path
from src.assembler import assemble


class AssemblerTest(unittest.TestCase):
    """Check intermediate representation."""

    def test_specification(self):
        """Match all four specification examples."""
        source = Path(__file__).with_name('example.asm').read_text()
        self.assertEqual(assemble(source), [
            {'A': 2, 'B': 130, 'C': 624},
            {'A': 3, 'B': 783, 'C': 947},
            {'A': 5, 'B': 230, 'C': 902},
            {'A': 6, 'B': 530, 'C': 939, 'D': 156},
        ])

    def test_invalid(self):
        """Reject unknown commands, wrong counts and overflowing fields."""
        for source in ('BAD 1', 'LOAD 1', 'SQRT 1, 2, 256', 'READ -1, 2'):
            with self.subTest(source=source):
                with self.assertRaises(ValueError):
                    assemble(source)

    def test_comments(self):
        """Ignore comments and blank lines."""
        self.assertEqual(assemble('; comment\n\nload 1, 2 ; note'), [
            {'A': 2, 'B': 1, 'C': 2},
        ])

    def test_machine_code(self):
        """Match every reference byte sequence."""
        from src.assembler import encode, machine_code
        source = Path(__file__).with_name('example.asm').read_text()
        commands = assemble(source)
        expected = [bytes.fromhex(row) for row in (
            '12 04 00 70 02 00 00',
            '7B 18 00 B3 03 00',
            '35 07 00 86 03 00',
            '96 10 00 AB 03 80 13',
        )]
        self.assertEqual([encode(cmd) for cmd in commands], expected)
        self.assertEqual(machine_code(commands), b''.join(expected))
