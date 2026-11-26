n = int(input("Podaj dodatnią liczbę: "))
lista = []  
suma = 0 
średnia = 0

for i in range(n):
    temp = int(input("Wczytaj liczbę całkowitą: "))
    lista.append(temp)

for i in range(n):
    suma = suma + lista[i]

średnia = suma / n

print("Suma:", suma)
print("Średnia:", średnia)