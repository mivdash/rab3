"""CLI assembler. Etap 1."""
import argparse
from pathlib import Path
from src.assembler import razbor_programmy


def main():
    """чтение файла и вывод полей."""
    # настройка аргументов командной строки
    parser = argparse.ArgumentParser()
    parser.add_argument('istochnik', type=Path)
    parser.add_argument('vyhod', type=Path)
    parser.add_argument('--test', action='store_true')
    # получение введённых аргументов
    parametry = parser.parse_args()

    try:
        # чтение исходного файла
        tekst = parametry.istochnik.read_text(encoding='utf-8')
        # перевод текста в список словарей
        komandy = razbor_programmy(tekst)
    # обработка ошибок
    except (OSError, ValueError) as oshibka:
        parser.error(str(oshibka))

    # вывод результатов в режиме тестирования
    if parametry.test:
        for komanda in komandy:
            print(', '.join(
                f'{pole}={chislo}'
                for pole, chislo in komanda.items()
            ))


if __name__ == '__main__':
    main()