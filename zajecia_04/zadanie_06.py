n = int(input("Podaj dodatnią liczbę studentów: "))
if n <= 0:
    print ("Wczytano błędną liczbę studentów: ")
else:    
    lista = []  
    wynik = 0
    temp = 0
    suma = 0
    for i in range(n):
        while True:
            wynik = int(input("Wczytaj liczbę całkowitą: "))
            if 0 < wynik < 100:
                break
            print("Wartość jest poza zakresem")
        lista.append(wynik)
        



    for i in range(n):
        suma = suma + lista[i]
        if lista[i] >= 50:
            temp += 1

    średnia = suma / n

    print("Wyniki:", lista)
    print("Średnia:", średnia)
    print("Liczba zaliczeń:", temp)


