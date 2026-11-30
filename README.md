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

## Etap 2

- kodirovanie - convert instruction to bytes.
- mashinny_kod - build binary program.

Stage 1 mode:

python main.py tests/example.asm output.bin --stage1 --test

Stage 2 mode:

python main.py tests/example.asm output.bin --test

Expected binary size: 26 bytes.