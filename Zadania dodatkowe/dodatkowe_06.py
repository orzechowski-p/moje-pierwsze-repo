n = int(input())
lista = []
parzyste = []
nieparzyste = []
for i in range(n):
    lista.append(int(input()))

for i in range(n):
    if lista[i] % 2 == 0:
        parzyste.append(lista[i])
    else:
        nieparzyste.append(lista[i])

print("Parzyste:", parzyste)
print("Nieparzyste:", nieparzyste)