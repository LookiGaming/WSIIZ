litera = input("Podaj literę: ")

if litera.isupper():
    print("Podana litera jest duża")
elif litera.islower():
    print("Podana litera jest mała")
else:
    print("Nie podano litery")