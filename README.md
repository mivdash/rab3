# PR 3 - Variant 7 - Etap 1

CLI assembler. Intermediate representation.

## Commands

- LOAD address, constant
- READ address, address
- WRITE address, address
- SQRT address, address, offset

## Run

python main.py tests/example.asm output.bin --test

## Tests

python -m unittest discover -s tests -v

## Functions

- razbor_stroki: parses one instruction.
- razbor_programmy: parses the entire program.
- main: handles command-line arguments.

Binary encoding is implemented in etap2.
