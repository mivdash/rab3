"""Etap 1. Razbor komand."""

SLOVAR_KOMAND = {
    'LOAD': (2, (21, 30)),
    'READ': (3, (21, 21)),
    'WRITE': (5, (21, 21)),
    'SQRT': (6, (21, 21, 8)),
}


def razbor_stroki(stroka):
    """Razbor odnoi komandy."""
    nazvanie, _, argumenty = stroka.partition(' ')
    if nazvanie.upper() not in SLOVAR_KOMAND:
        raise ValueError(f'Unknown command: {nazvanie}')

    kod, razmery = SLOVAR_KOMAND[nazvanie.upper()]
    znacheniya = [
        int(x.strip()) for x in argumenty.split(',')
    ]

    if len(znacheniya) != len(razmery):
        raise ValueError('Incorrect operand count')

    for chislo, razmer in zip(znacheniya, razmery):
        if not 0 <= chislo < (1 << razmer):
            raise ValueError(f'Operand out of range: {chislo}')

    return dict(zip('ABCD', [kod, *znacheniya]))


def razbor_programmy(tekst):
    """Razbor vsei programmy."""
    rezultat = []

    for nomer, stroka in enumerate(tekst.splitlines(), start=1):
        stroka = stroka.split(';', 1)[0].strip()
        if stroka:
            try:
                stroka = ' '.join(stroka.split())
                rezultat.append(razbor_stroki(stroka))
            except ValueError as oshibka:
                raise ValueError(
                    f'Line {nomer}: {oshibka}'
                ) from oshibka

    return rezultat