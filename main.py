"""CLI for the assembler, variant 7, stages 1 and 2."""
import argparse
from pathlib import Path
from src.assembler import assemble, encode, machine_code


def main():
    """Read source, assemble, save bytes and optionally show tests."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--stage1', action='store_true')
    args = parser.parse_args()
    try:
        commands = assemble(args.source.read_text(encoding='utf-8'))
        if not args.stage1:
            data = machine_code(commands)
            args.output.write_bytes(data)
            print(f'Размер файла: {len(data)} байт')
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.test:
        for command in commands:
            if args.stage1:
                print(', '.join(f'{k}={v}' for k, v in command.items()))
            else:
                print(', '.join(f'0x{b:02X}' for b in encode(command)))


if __name__ == '__main__':
    main()
