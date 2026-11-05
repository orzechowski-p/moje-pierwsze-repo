dni_tygodnia = 7

temp = int(input("Podaj liczbę dni tygodnia: "))

if temp == dni_tygodnia:
    print("Poprawna odpowiedź!")
else:
    temp = int(input("Druga próba: "))
    if temp == dni_tygodnia:
        print("Poprawna odpowiedź!")
    else:
        print("Błędna odpowiedź!")