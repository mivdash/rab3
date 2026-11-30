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

# количество битов кода операции
RAZMER_KODA = 3

# размеры полей и длины команд в байтах
SLOVAR_KODIROVANIYA = {
    kod: (razmery, razmer)
    for (kod, razmery), razmer in
    zip(SLOVAR_KOMAND.values(), (7, 6, 6, 7))
}


def kodirovanie(komanda):
    """перевод одной команды в байты."""
    # получение кода операции
    kod = komanda['A']
    # получение размеров команды
    razmery, razmer = SLOVAR_KODIROVANIYA[kod]
    # начальное значение машинной команды
    chislo = kod
    sdvig = RAZMER_KODA

    # упаковка полей с помощью битовых сдвигов
    for pole, dlina in zip('BCD', razmery):
        chislo |= komanda[pole] << sdvig
        sdvig += dlina

    # перевод числа в байты little endian
    return chislo.to_bytes(razmer, 'little')


def mashinny_kod(komandy):
    """объединение байтов всех команд."""
    return b''.join(kodirovanie(x) for x in komandy)