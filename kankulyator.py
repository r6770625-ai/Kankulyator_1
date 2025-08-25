a=int(input("1 soni kiriting"))
d=int (input("2 soni kiriting"))
b=input("amalni kiriting")

if b== "+":
    print(a+d)

elif b == "-":
    print(a-d)

elif b == "*":
    print(a*d)

elif b == "/":
    if a !=0 and b !=0:
        print(a/d)

    else:
        print("amal notogri")

else:
    print("Amal notogri kiritilgan")