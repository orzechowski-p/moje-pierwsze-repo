def suma_liczb(liczby):
    suma = 0
    for i in range(len(liczby)):
        suma += liczby[i]
    return suma

lista = []
n = int(input())
for i in range(n):
    a = int(input())
    lista.append(a)

print(suma_liczb(lista))