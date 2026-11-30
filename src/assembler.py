"""первый этап — разбор команд."""

SLOVAR_KOMAND = {  # словарь команд и размеры полей
    'LOAD': (2, (21, 30)),  # загрузка константы
    'READ': (3, (21, 21)),  # чтение из памяти
    'WRITE': (5, (21, 21)),  # запись в память
    'SQRT': (6, (21, 21, 8)),  # квадратный корень
}


def razbor_stroki(stroka):  # разбор одной команды.
    nazvanie, _, argumenty = stroka.partition(' ')  # разделение команды и аргументов
    if nazvanie.upper() not in SLOVAR_KOMAND:  # проверка существования команды
        raise ValueError(f'Unknown command: {nazvanie}')

    kod, razmery = SLOVAR_KOMAND[nazvanie.upper()]  # получение кода и размеров полей
    znacheniya = [  # преобразование аргументов в числа
        int(x.strip()) for x in argumenty.split(',')
    ]

    if len(znacheniya) != len(razmery):  # проверка количества аргументов
        raise ValueError('Incorrect operand count')

    for chislo, razmer in zip(znacheniya, razmery):  # проверка диапазона значений
        if not 0 <= chislo < (1 << razmer):
            raise ValueError(f'Operand out of range: {chislo}')

    return dict(zip('ABCD', [kod, *znacheniya]))  # создание промежуточного представления


def razbor_programmy(tekst):  # разбор всей программы.
    rezultat = []  # список разобранных команд

    for nomer, stroka in enumerate(tekst.splitlines(), start=1):  # построчное чтение программы
        stroka = stroka.split(';', 1)[0].strip()  # удаление комментариев и пробелов
        if stroka:
            try:
                stroka = ' '.join(stroka.split())
                rezultat.append(razbor_stroki(stroka))  # добавление команды в список
            except ValueError as oshibka:  # обработка ошибки с номером строки
                raise ValueError(
                    f'Line {nomer}: {oshibka}'
                ) from oshibka

    return rezultat