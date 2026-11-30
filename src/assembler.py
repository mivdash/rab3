"""Assembler for variant 7, stages 1 and 2."""

SPECS = {
    'LOAD': (2, (21, 30)),
    'READ': (3, (21, 21)),
    'WRITE': (5, (21, 21)),
    'SQRT': (6, (21, 21, 8)),
}


def parse_line(line):
    """Translate one instruction into named fields."""
    name, _, operands = line.partition(' ')
    if name.upper() not in SPECS:
        raise ValueError(f'Unknown command: {name}')
    opcode, widths = SPECS[name.upper()]
    values = [int(value.strip()) for value in operands.split(',')]
    if len(values) != len(widths):
        raise ValueError('Incorrect operand count')
    for value, width in zip(values, widths):
        if not 0 <= value < (1 << width):
            raise ValueError(f'Operand out of range: {value}')
    return dict(zip('ABCD', [opcode, *values]))


def assemble(source):
    """Translate source text into intermediate representation."""
    result = []
    for number, line in enumerate(source.splitlines(), start=1):
        line = line.split(';', 1)[0].strip()
        if line:
            try:
                result.append(parse_line(' '.join(line.split())))
            except ValueError as error:
                raise ValueError(f'Line {number}: {error}') from error
    return result


OPCODE_WIDTH = 3
ENCODING = {
    opcode: (widths, size)
    for (opcode, widths), size in zip(SPECS.values(), (7, 6, 6, 7))
}


def encode(command):
    """Pack instruction fields into little-endian bytes."""
    opcode = command['A']
    widths, size = ENCODING[opcode]
    value = opcode
    shift = OPCODE_WIDTH
    for field, width in zip('BCD', widths):
        value |= command[field] << shift
        shift += width
    return value.to_bytes(size, 'little')


def machine_code(commands):
    """Join encoded instructions into the binary program."""
    return b''.join(encode(command) for command in commands)
