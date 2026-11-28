n = int(input("Podaj liczbę dodatnią: "))
x = 0
if n > 0:
    for i in range (n):
        x = x + 1
        for i in range(x):
            print("#", end="")
        print()
else: 
    print("Wczytano niepoprawną wartość!")