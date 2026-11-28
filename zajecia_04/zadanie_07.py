n = int(input("Wczytaj liczbę nieujemną: "))
x = 0
lista = []
znaleziono = False
szukana = 0
i = 0
if n >= 0:
    for i in range(n):
        x = int(input("Podaj liczby całkowite do zapisania na liście: " ))
        lista.append(x)
    szukana = int(input("Szukana: "))
    for i in range(n):
        if lista[i] == szukana:
            print("Indeks:", i)
            znaleziono = True
    if znaleziono == False:
        print("Nie znaleziono")
            
else:
    print("Wczytano liczbę z poza zakresu!") 