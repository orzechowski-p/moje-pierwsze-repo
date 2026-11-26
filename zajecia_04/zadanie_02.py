
n = int(input("Podaj nieujemną liczbę całkowitą: "))
if n != 0:
    lista = []  
    

    for i in range(n):
        temp = int(input("Wczytaj liczbę: "))
        lista.append(temp)

    for i in range(n):
        print(lista[i])
