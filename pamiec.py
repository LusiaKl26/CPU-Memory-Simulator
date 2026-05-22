def algorytm_fifo(strony, ilosc_ramek):
    # Symulacja algorytmu FIFO (First In First Out)

    pamiec = []
    bledy_stron = 0

    for strona in strony:
        if strona not in pamiec:
            # Blad strony - strona nie jest w pamieci
            bledy_stron += 1
            if len(pamiec) < ilosc_ramek:
                # Mamy jeszcze miejsce, dodajemy strone
                pamiec.append(strona)
            else:
                # Pamiec pelna, usuwamy najstarsza 
                pamiec.pop(0)
                pamiec.append(strona)
    return bledy_stron


def algorytm_lru(strony, ilosc_ramek):
    # Symulacja algorytmu LRU (Least Recently Used)
    pamiec = []
    bledy_stron = 0

    for strona in strony:
        if strona not in pamiec:
            # Blad strony - strona nie jest w pamieci
            bledy_stron += 1
            if len(pamiec) < ilosc_ramek:
                # Mamy jeszcze miejsce
                pamiec.append(strona)
            else:
                # Usuwamy najstarsza  i dodajemy nowa
                pamiec.pop(0)
                pamiec.append(strona)
        else:
            # Strona jest w pamieci, aktualizujemy kolejnosc
            # Przenosimy na koniec (byla uzyta)
            pamiec.remove(strona)
            pamiec.append(strona)
    return bledy_stron