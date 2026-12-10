n = int(input())
lista = []
for i in range(n):
    lista.append(int(input()))

for i in range(n - 1, -1, -1):
    print(lista[i])