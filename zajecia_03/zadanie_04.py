n = int(input("Podaj dodatnią liczbę całkowitą: "))

if n > 0:
    for i in range(n):
        print((i+1)*"#")
else:
    print ("Podałeś niepoprawną liczbę!")