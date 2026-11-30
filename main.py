"""CLI assembler. Etap 1."""
import argparse
from pathlib import Path
from src.assembler import razbor_programmy


def main():
    """Chtenie faila i vyvod poley."""
    parser = argparse.ArgumentParser()
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    parametry = parser.parse_args()

    try:
        tekst = parametry.istochnik.read_text(encoding='utf-8')
        komandy = razbor_programmy(tekst)
    except (OSError, ValueError) as oshibka:
        parser.error(str(oshibka))

    if parametry.test:
        for komanda in komandy:
            print(', '.join(
                f'{pole}={chislo}'
                for pole, chislo in komanda.items()
            ))


if __name__ == '__main__':
    main()