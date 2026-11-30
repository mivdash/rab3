"""первый этап — разбор команд."""

# словарь команд и размеры полей
SLOVAR_KOMAND = {
    'LOAD': (2, (21, 30)),  # загрузка константы
    'READ': (3, (21, 21)),  # чтение из памяти
    'WRITE': (5, (21, 21)),  # запись в память
    'SQRT': (6, (21, 21, 8)),  # квадратный корень
}


def razbor_stroki(stroka):
    """разбор одной команды."""
    # разделение команды и аргументов
    nazvanie, _, argumenty = stroka.partition(' ')
    # проверка существования команды
    if nazvanie.upper() not in SLOVAR_KOMAND:
        raise ValueError(f'Unknown command: {nazvanie}')

    # получение кода и размеров полей
    kod, razmery = SLOVAR_KOMAND[nazvanie.upper()]
    # преобразование аргументов в числа
    znacheniya = [
        int(x.strip()) for x in argumenty.split(',')
    ]

    # проверка количества аргументов
    if len(znacheniya) != len(razmery):
        raise ValueError('Incorrect operand count')

    # проверка диапазона значений
    for chislo, razmer in zip(znacheniya, razmery):
        if not 0 <= chislo < (1 << razmer):
            raise ValueError(f'Operand out of range: {chislo}')

    # создание промежуточного представления
    return dict(zip('ABCD', [kod, *znacheniya]))


def razbor_programmy(tekst):
    """разбор всей программы."""
    # список разобранных команд
    rezultat = []

    # построчное чтение программы
    for nomer, stroka in enumerate(tekst.splitlines(), start=1):
        # удаление комментариев и пробелов
        stroka = stroka.split(';', 1)[0].strip()
        if stroka:
            try:
                stroka = ' '.join(stroka.split())
                # добавление команды в список
                rezultat.append(razbor_stroki(stroka))
            # обработка ошибки с номером строки
            except ValueError as oshibka:
                raise ValueError(
                    f'Line {nomer}: {oshibka}'
                ) from oshibka

    return rezultat