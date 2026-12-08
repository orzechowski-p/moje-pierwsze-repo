aname = input()
a = int(input())
bname = input()
b = int(input())
cname = input()
c = int(input())

if a <= 49:
    print(f"{aname}: 2")
else:
    if a <= 69:
        print(f"{aname}: 3")
    else:
        if a <= 89:
            print(f"{aname}: 4")
        else:
            print(f"{aname}: 5")

if b <= 49:
    print(f"{bname}: 2")
else:
    if b <= 69:
        print(f"{bname}: 3")
    else:
        if b <= 89:
            print(f"{bname}: 4")
        else:
            print(f"{bname}: 5")

if c <= 49:
    print(f"{cname}: 2")
else:
    if c <= 69:
        print(f"{cname}: 3")
    else:
        if c <= 89:
            print(f"{cname}: 4")
        else:
            print(f"{cname}: 5")