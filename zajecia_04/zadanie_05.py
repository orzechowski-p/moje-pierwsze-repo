n = int(input("Podaj dodatnią liczbę: "))
lista = []  

for i in range(n):
    temp = int(input("Wczytaj liczbę całkowitą: "))
    lista.append(temp)

najw = lista[0]

for i in range(n): 
    if lista[i] > najw:
        najw = lista[i]
        print(lista[i])
        print(najw)


print("Największa:", najw)
