n = int(input("Podaj dodatnią liczbę całkowitą: "))
t = 0
b = 0
if n > 0:
    for i in range(n):
        w = int(input(f"Podaj kwadrat liczby {i + 1}: "))
        while (i+1)*(i+1) != w and t < n:
            print("Błędna odpowiedź")
            w = int(input(f"Podaj kwadrat liczby: {i + 1}: "))
            t = t + 1
        if t < n:
            print("Poprawna odpowiedź")
            b = b + 1
    print ("Poprawnie rozwiązane: ", b)
else:
    print ("Podałeś liczbę z poza zakresu!")