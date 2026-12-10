n = int(input())
parzysta = 0
nieparzysta = 0
while n >= 0:
    if n % 2 == 0:
        parzysta += 1
    else:
        nieparzysta += 1
    n = int(input())

print("Parzyste:", parzysta)
print("Nieparzyste", nieparzysta)

