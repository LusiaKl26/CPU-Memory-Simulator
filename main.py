import generator
import procesor
import pamiec
import os


def zapisz_procesy_do_pliku(dane, nazwa_pliku):
    # Zapisuje liste procesow do pliku CSV
    
    with open(nazwa_pliku, 'w', encoding='utf-8') as f:
        f.write("ID;AT;BT\n")
        for p in dane:
            linia = f"{p['id']};{p['at']};{p['bt']}\n"
            f.write(linia)
    print(f"Zapisano dane testowe do pliku: {nazwa_pliku}")


def zapisz_strony_do_pliku(strony, nazwa_pliku):
    # Zapisuje ciag odwolan do stron jako liczby oddzielone przecinkami
    
    with open(nazwa_pliku, 'w', encoding='utf-8') as f:
        f.write(",".join(map(str, strony)))
    print(f"Zapisano dane stron do pliku: {nazwa_pliku}")


def zapisz_wyniki_cpu_do_pliku(nazwa_testu, liczba_procesow, wynik_fcfs, wynik_sjf, nazwa_pliku):
    # Zapisuje wyniki eksperymentow CPU do pliku CSV

    plik_istnieje = os.path.exists(nazwa_pliku) and os.path.getsize(nazwa_pliku) > 0
    
    with open(nazwa_pliku, 'a', encoding='utf-8') as f:
        if not plik_istnieje:
            f.write("Nazwa testu;Liczba procesow;Sredni czas oczekiwania FCFS;Sredni czas oczekiwania SJF\n")
        f.write(f"{nazwa_testu};{liczba_procesow};{wynik_fcfs:.2f};{wynik_sjf:.2f}\n")
    print(f"Zapisano wyniki CPU do pliku: {nazwa_pliku}")


def zapisz_wyniki_pamiec_do_pliku(ilosc_ramek, bledy_fifo, bledy_lru, nazwa_pliku):
    # Zapisuje wyniki eksperymentow pamieci do pliku CSV
    
    plik_istnieje = os.path.exists(nazwa_pliku) and os.path.getsize(nazwa_pliku) > 0
    
    with open(nazwa_pliku, 'a', encoding='utf-8') as f:
        if not plik_istnieje:
            f.write("Liczba ramek;Bledy FIFO;Bledy LRU\n")
        f.write(f"{ilosc_ramek};{bledy_fifo};{bledy_lru}\n")
    print(f"Zapisano wyniki pamieci do pliku: {nazwa_pliku}")


def drukuj_wynik_cpu(nazwa_testu, dane, plik_wynikow="wyniki_cpu.csv"):
    # Wykonuje test obu algorytmow CPU i wyswietla porownanie wynikow
    
    print(f"\nTEST: {nazwa_testu}")
    print(f"(Liczba procesow: {len(dane)})")

    fcfs, _ = procesor.algorytm_fcfs(dane)
    sjf, _ = procesor.algorytm_sjf(dane)

    print(f"Sredni czas oczekiwania FCFS: {fcfs:.2f}")
    print(f"Sredni czas oczekiwania SJF:  {sjf:.2f}")

    if fcfs > sjf:
        zysk = ((fcfs - sjf) / fcfs) * 100
        print(f"SJF byl lepszy o {zysk:.1f}%")
    else:
        print(f"Wyniki zblizone lub FCFS lepszy.")

    zapisz_wyniki_cpu_do_pliku(nazwa_testu, len(dane), fcfs, sjf, plik_wynikow)


if __name__ == "__main__":
    plik_wynikow_cpu = "wyniki_cpu.csv"
    plik_wynikow_pamiec = "wyniki_pamiec.csv"
    
    # Usuwamy stare pliki zeby zaczac od nowa
    if os.path.exists(plik_wynikow_cpu):
        os.remove(plik_wynikow_cpu)
    if os.path.exists(plik_wynikow_pamiec):
        os.remove(plik_wynikow_pamiec)

    # Scenariusz 1: Standardowy rozklad normalny
    dane_standard = generator.generuj_procesy_numpy(
        ilosc=50,
        sr_czas_nadejscia=50, odchylenie_nadejscia=15,
        sr_czas_wykonania=10, odchylenie_wykonania=3
    )
    drukuj_wynik_cpu("Scenariusz 1: Standardowy ruch (Gauss)", dane_standard, plik_wynikow_cpu)
    zapisz_procesy_do_pliku(dane_standard, "dane_test_1_standard.txt")

    # Scenariusz 2: Dominacja krotkich zadan
    dane_krotkie = generator.generuj_procesy_numpy(
        ilosc=50,
        sr_czas_nadejscia=10, odchylenie_nadejscia=10,
        sr_czas_wykonania=2, odchylenie_wykonania=1
    )
    drukuj_wynik_cpu("Scenariusz 2: Duzo krotkich zadan", dane_krotkie, plik_wynikow_cpu)
    zapisz_procesy_do_pliku(dane_krotkie, "dane_test_2_krotkie.txt")

    # Scenariusz 3: Test pamieci
    print("\n\nTEST PAMIECI: Wplyw liczby ramek na bledy stron")
    strony = generator.generuj_strony(dlugosc_ciagu=100, zakres_stron=15)

    for ilosc_ramek in [3, 5, 8]:
        print(f"\n[RAM: {ilosc_ramek} ramki]")
        bledy_fifo = pamiec.algorytm_fifo(strony, ilosc_ramek)
        bledy_lru = pamiec.algorytm_lru(strony, ilosc_ramek)

        print(f"Bledy FIFO: {bledy_fifo}")
        print(f"Bledy LRU:  {bledy_lru}")

        if bledy_lru < bledy_fifo:
            print("LRU lepsze")
        elif bledy_lru > bledy_fifo:
            print("FIFO lepsze")
        else:
            print("Remis")

        zapisz_wyniki_pamiec_do_pliku(ilosc_ramek, bledy_fifo, bledy_lru, plik_wynikow_pamiec)

    zapisz_strony_do_pliku(strony, "dane_test_3_pamiec.txt")