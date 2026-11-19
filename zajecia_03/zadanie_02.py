n = int(input("Podaj nieujemną liczbę całkowitą: "))
i = 0
if n >= 0:
    while i <= n:
        print(n - i)
        i = i + 1
    print("Start!")
else:
    print("Podałeś złą liczbę")