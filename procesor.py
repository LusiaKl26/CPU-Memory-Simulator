def algorytm_fcfs(procesy_input):
    # Symulacja algorytmu FCFS (First Come First Serve)
    
    procesy = procesy_input
    czas_obecny = 0
    calkowity_czas_oczekiwania = 0
    zrealizowane = []
    log = []
    n = len(procesy)
    
    if n == 0:
        return 0.0, []

    while len(zrealizowane) < n:
        # Sprawdzamy ktore procesy juz nadeszly i nie sa zakonczone
        dostepne = [p for p in procesy if p['at'] <= czas_obecny and p not in zrealizowane]

        if not dostepne:
            # Jesli brak dostepnych procesow, przeskakujemy do najblizszego
            pozostale = [p for p in procesy if p not in zrealizowane]
            najblizszy_at = min(pozostale, key=lambda x: x['at'])['at']
            czas_obecny = najblizszy_at
            continue

        # Wybieramy proces z najmniejszym czasem nadejscia
        wybrany = min(dostepne, key=lambda x: x['at'])
        
        # Obliczamy czas oczekiwania i wykonujemy proces do konca
        czas_oczekiwania = czas_obecny - wybrany['at']
        calkowity_czas_oczekiwania += czas_oczekiwania
        czas_obecny += wybrany['bt']
        zrealizowane.append(wybrany)
        log.append(f"[Czas {czas_obecny - wybrany['bt']}->{czas_obecny}] P{wybrany['id']} (Czekal: {czas_oczekiwania})")

    sredni_czas = calkowity_czas_oczekiwania / n
    return sredni_czas, log


def algorytm_sjf(procesy_input):
    # Symulacja algorytmu SJF (Shortest Job First)
    
    procesy = procesy_input
    czas_obecny = 0
    calkowity_czas_oczekiwania = 0
    zrealizowane = []
    log = []
    n = len(procesy)
    
    if n == 0:
        return 0.0, []

    while len(zrealizowane) < n:
        # Tworzymy liste procesow ktore juz nadeszly (nie patrzymy w przyszlosc)
        dostepne = [p for p in procesy if p['at'] <= czas_obecny and p not in zrealizowane]

        if not dostepne:
            # Czekamy na nadejscie najblizszego procesu
            pozostale = [p for p in procesy if p not in zrealizowane]
            najblizszy_at = min(pozostale, key=lambda x: x['at'])['at']
            czas_obecny = najblizszy_at
            continue

        # Wybieramy proces z najmniejszym czasem wykonania (bt)
        najkrotszy = min(dostepne, key=lambda x: x['bt'])
        
        # Wykonujemy proces do konca
        czas_oczekiwania = czas_obecny - najkrotszy['at']
        calkowity_czas_oczekiwania += czas_oczekiwania
        czas_obecny += najkrotszy['bt']
        zrealizowane.append(najkrotszy)
        log.append(f"[Czas {czas_obecny - najkrotszy['bt']}->{czas_obecny}] P{najkrotszy['id']} (Czekal: {czas_oczekiwania}, BT: {najkrotszy['bt']})")

    sredni_czas = calkowity_czas_oczekiwania / n
    return sredni_czas, log