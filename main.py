"""CLI assembler. Etapy 1 i 2."""
import argparse
from pathlib import Path
from src.assembler import (
    razbor_programmy, kodirovanie, mashinny_kod
)


def main():
    """разбор программы и запись машинного кода."""
    # настройка аргументов командной строки
    parser = argparse.ArgumentParser()
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--stage1', action='store_true')
    # получение введённых аргументов
    parametry = parser.parse_args()

    try:
        # чтение исходного файла
        tekst = parametry.istochnik.read_text(encoding='utf-8')
        # перевод текста в список словарей
        komandy = razbor_programmy(tekst)

        # формирование машинного кода на втором этапе
        if not parametry.stage1:
            # получение последовательности байтов
            dannye = mashinny_kod(komandy)
            # запись двоичного файла
            parametry.vyhod.write_bytes(dannye)
            print(f'Razmer faila: {len(dannye)} bait')

    # обработка ошибок
    except (OSError, ValueError) as oshibka:
        parser.error(str(oshibka))

    # вывод результатов в режиме тестирования
    if parametry.test:
        for komanda in komandy:
            # вывод промежуточного представления
            if parametry.stage1:
                print(', '.join(
                    f'{p}={x}' for p, x in komanda.items()
                ))
            # вывод машинного кода
            else:
                print(', '.join(
                    f'0x{x:02X}' for x in kodirovanie(komanda)
                ))


if __name__ == '__main__':
    main()