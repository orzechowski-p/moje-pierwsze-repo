points = int(input("Podaj liczbę punktów: "))

if points >= 10:
    print("Zaliczone")
else:
    print("Niezaliczone")
    print("Brakuje punktów:", 10 - points)