def wczytaj_wynik():
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    return wynik

def liczba_zaliczen(wyniki):
    zaliczone = 0
    for i in range(len(wyniki)):
        if wyniki[i] >= 50:
            zaliczone += 1
    return zaliczone

def suma_liczb(liczby):
    suma = 0
    for i in range(len(liczby)):
        suma += liczby[i]
    return suma

def srednia(wyniki):
    return suma_liczb(wyniki) / len(wyniki)

n = int(input())
wyniki = []
for i in range(n):
    wyniki.append(wczytaj_wynik())

print("Wyniki:", wyniki)
print("Średnia:", srednia(wyniki))
print("Liczba zaliczeń:", liczba_zaliczen(wyniki))