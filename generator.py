import numpy as np
import random


def generuj_procesy_numpy(ilosc, sr_czas_nadejscia, odchylenie_nadejscia, sr_czas_wykonania, odchylenie_wykonania):
    # Generuje liste procesow z rozkladem normalnym lub stalymi wartosciami
    
    procesy = []

    # Generowanie czasow nadejscia
    if odchylenie_nadejscia == 0:
        # Wszystkie procesy maja ten sam czas nadejscia
        czasy_at = np.full(ilosc, sr_czas_nadejscia)
    else:
        # Rozklad normalny z podanym srednim i odchyleniem
        czasy_at = np.random.normal(loc=sr_czas_nadejscia, scale=odchylenie_nadejscia, size=ilosc)
        czasy_at = np.abs(czasy_at)

    # Generowanie czasow wykonania
    if odchylenie_wykonania == 0:
        czasy_bt = np.full(ilosc, sr_czas_wykonania)
    else:
        # Rozklad normalny
        czasy_bt = np.random.normal(loc=sr_czas_wykonania, scale=odchylenie_wykonania, size=ilosc)
        czasy_bt = np.abs(czasy_bt)

    czasy_at = np.round(czasy_at).astype(int)
    czasy_bt = np.round(czasy_bt).astype(int)

    # Tworzymy liste procesow
    for i in range(ilosc):
        bt = max(1, czasy_bt[i])  # Czas wykonania musi byc co najmniej 1
        procesy.append({'id': i + 1, 'at': int(czasy_at[i]), 'bt': int(bt)})

    return procesy


def generuj_procesy_jednorodne(ilosc, zakres_at, zakres_bt):
    # Generuje procesy z rozkladem jednostajnym (kazda wartosc rownie prawdopodobna)
    
    procesy = []
    for i in range(ilosc):
        at = random.randint(zakres_at[0], zakres_at[1])
        bt = random.randint(zakres_bt[0], zakres_bt[1])
        procesy.append({'id': i + 1, 'at': at, 'bt': bt})
    return procesy


def generuj_strony(dlugosc_ciagu, zakres_stron):
    # Generuje losowy ciag odwolan do stron
    return [random.randint(1, zakres_stron) for _ in range(dlugosc_ciagu)]