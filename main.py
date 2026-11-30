"""CLI assembler. Etapy 1 i 2."""
import argparse
from pathlib import Path
from src.assembler import (
    razbor_programmy, kodirovanie, mashinny_kod
)


def main():
    """Razbor programmy i zapis mashinnogo koda."""
    parser = argparse.ArgumentParser()
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--stage1', action='store_true')
    parametry = parser.parse_args()

    try:
        tekst = parametry.istochnik.read_text(encoding='utf-8')
        komandy = razbor_programmy(tekst)

        if not parametry.stage1:
            dannye = mashinny_kod(komandy)
            parametry.vyhod.write_bytes(dannye)
            print(f'Razmer faila: {len(dannye)} bait')

    except (OSError, ValueError) as oshibka:
        parser.error(str(oshibka))

    if parametry.test:
        for komanda in komandy:
            if parametry.stage1:
                print(', '.join(
                    f'{p}={x}' for p, x in komanda.items()
                ))
            else:
                print(', '.join(
                    f'0x{x:02X}' for x in kodirovanie(komanda)
                ))


if __name__ == '__main__':
    main()