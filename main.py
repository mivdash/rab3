"""CLI assembler. Etap 1."""
import argparse
from pathlib import Path
from src.assembler import razbor_programmy


def main():  # чтение файла и вывод полей.
    parser = argparse.ArgumentParser()  # настройка аргументов командной строки
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    parametry = parser.parse_args()  # получение введённых аргументов

    try:
        tekst = parametry.istochnik.read_text(encoding='utf-8')  # чтение исходного файла
        komandy = razbor_programmy(tekst)  # перевод текста в список словарей
    except (OSError, ValueError) as oshibka:  # обработка ошибок
        parser.error(str(oshibka))

    if parametry.test:  # вывод результатов в режиме тестирования
        for komanda in komandy:
            print(', '.join(
                f'{pole}={chislo}'
                for pole, chislo in komanda.items()
            ))


if __name__ == '__main__':
    main()