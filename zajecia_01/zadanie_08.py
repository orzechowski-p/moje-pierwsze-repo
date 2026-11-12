name = input("Podaj imię: ")
score_1 = int(input("Podaj wynik z pierwszej części sprawdzianu: "))
score_2 = int(input("Podaj wynik z drugiej części sprawdzianu: "))



if (score_1 + score_2) >= 15 and score_1 >= 5 and score_2 >= 5:
    status = "Zaliczone"
else:
    status = "Niezaliczone"

print("Student:", name)
print("Suma:", score_1 + score_2)
print("Status:", status)
