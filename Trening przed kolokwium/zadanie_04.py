n = int(input())
lista = []

for i in range(n):
    lista.append(int(input()))
indeks = 0
max = lista[0]

for i in range(1, n):
    if lista[i] > max:
        max = lista[i]
        indeks = i

print(f"Największa: {max}")
print(f"Indeks: {indeks}")