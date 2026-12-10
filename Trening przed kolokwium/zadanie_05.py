n = int(input("Wczytaj liczbę studentów: "))
lista = []

for i in range(n):
    a = int(input("Wczytaj liczbę punktów: "))
    while a > 100 or a < 0:
        print("Niepoprawny wynik")
        a = int(input("Wczytaj liczbę punktów: "))
    lista.append(a)

prog = int(input("Podaj próg: "))
pow_prog = 0
suma_pow = 0
for i in range(n):
    if lista[i] > prog:
        pow_prog += 1
        suma_pow += lista[i]

print("Wyniki:", lista)
print("Powyzej progu:", pow_prog)
print("Suma powyej progu:", suma_pow)
