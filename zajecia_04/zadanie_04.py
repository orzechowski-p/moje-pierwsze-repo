n = int(input("Podaj nieujemną liczbę: "))
lista = [] 
lista2 = [] 


for i in range(n):
    temp = int(input("Wczytaj liczbę całkowitą: "))
    lista.append(temp)

for i in range(n):
    if lista[i] > 0:
        lista2.append(lista[i])

print("Dodatnie:", lista2)
print("Liczba dodatnich:", len(lista2))

