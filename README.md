# PR 3 - Variant 7

Assembler for educational virtual machine.

## Komandy

- LOAD B, C
- READ B, C
- WRITE B, C
- SQRT B, C, D

## Funkcii

- SLOVAR_KOMAND - specification.
- razbor_stroki - parse one instruction.
- razbor_programmy - parse entire source.
- main - command line interface.

## Zapusk

python main.py tests/example.asm output.bin --test

## Testy

python -m unittest discover -s tests -v

Python 3.8+ is required. No external dependencies.