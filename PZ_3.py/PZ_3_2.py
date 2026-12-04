a = input ("Введите месяц от 1 до 12:")

while type(a) != int:
    try:
        a = int(a)
    except valueError:
        print ("")
        a = input("введите заново")
b=(a/2)*10%10
if a == 2:
    print("28 day")
elif b == 0:
    print("30 day")
elif b == 5:
    print("31 day")
