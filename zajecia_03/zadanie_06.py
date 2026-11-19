n = 0
s = 0
i = 0
while n != 0 or i == 0:
    n = int(input("Podaj liczbę całkowitą: "))
    s = s + n
    i = i + 1

print("Suma:", s)
print("Liczba wartości:", i - 1)