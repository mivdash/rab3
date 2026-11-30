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

RAZMER_KODA = 3  # количество битов кода операции

SLOVAR_KODIROVANIYA = {  # размеры полей и длины команд в байтах
    kod: (razmery, razmer)
    for (kod, razmery), razmer in
    zip(SLOVAR_KOMAND.values(), (7, 6, 6, 7))
}


def kodirovanie(komanda):  # перевод одной команды в байты.
    kod = komanda['A']  # получение кода операции
    razmery, razmer = SLOVAR_KODIROVANIYA[kod]  # получение размеров команды
    chislo = kod  # начальное значение машинной команды
    sdvig = RAZMER_KODA

    for pole, dlina in zip('BCD', razmery):  # упаковка полей с помощью битовых сдвигов
        chislo |= komanda[pole] << sdvig
        sdvig += dlina

    return chislo.to_bytes(razmer, 'little')  # перевод числа в байты little endian


def mashinny_kod(komandy):  # объединение байтов всех команд.
    return b''.join(kodirovanie(x) for x in komandy)