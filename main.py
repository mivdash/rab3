"""CLI assembler. Etapy 1 i 2."""
import argparse
from pathlib import Path
from src.assembler import (
    razbor_programmy, kodirovanie, mashinny_kod
)


def main():  # разбор программы и запись машинного кода.
    parser = argparse.ArgumentParser()  # настройка аргументов командной строки
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--stage1', action='store_true')
    parametry = parser.parse_args()  # получение введённых аргументов

    try:
        tekst = parametry.istochnik.read_text(encoding='utf-8')  # чтение исходного файла
        komandy = razbor_programmy(tekst)  # перевод текста в список словарей

        if not parametry.stage1:  # формирование машинного кода на втором этапе
            dannye = mashinny_kod(komandy)  # получение последовательности байтов
            parametry.vyhod.write_bytes(dannye)  # запись двоичного файла
            print(f'Razmer faila: {len(dannye)} bait')

    except (OSError, ValueError) as oshibka:  # обработка ошибок
        parser.error(str(oshibka))

    if parametry.test:  # вывод результатов в режиме тестирования
        for komanda in komandy:
            if parametry.stage1:  # вывод промежуточного представления
                print(', '.join(
                    f'{p}={x}' for p, x in komanda.items()
                ))
            else:  # вывод машинного кода
                print(', '.join(
                    f'0x{x:02X}' for x in kodirovanie(komanda)
                ))


if __name__ == '__main__':
    main()