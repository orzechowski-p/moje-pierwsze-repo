n = int(input("Podaj nieujemną liczbę całkowitą: "))
temp = 0
for i in range (n):
    if i >= 1:
        temp = 2 ** i
    else:
        temp = 0
    print ("Python", temp) 
