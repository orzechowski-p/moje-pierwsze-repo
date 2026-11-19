n = int(input("Podaj dodatnią liczbę całkowitą: "))
out = 0
if n > 0:
    for i in range (n):
        out = out + (i + 1)
    print(out)
else:
    print ("Podałeś niepoprawną liczbę!")