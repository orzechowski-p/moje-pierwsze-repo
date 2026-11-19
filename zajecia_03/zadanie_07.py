n = int(input("Podaj dodatnią liczbę studentów: "))
w = 0
suma = 0
if n > 0:
    for i in range(n):
        w = int(input("Podaj liczbę całkowitą od 0 do 100 włącznie: "))
        while w > 100 or w < 0:
            print("Niepoprawny wynik")
            w = int(input("Podaj ponownie liczbę punktów:"))
        suma = suma + w
    print("Suma:", suma)
else:
    print ("Podałeś niepoprawną liczbę!")