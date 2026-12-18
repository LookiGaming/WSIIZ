#Zad 1
paliwo = 100
paliwo_zuzyte_na_s = 10
czas = 0

while paliwo > 0:
    print("Pozostałe paliwo:", paliwo, "litrów")
    paliwo = paliwo - paliwo_zuzyte_na_s
    czas = czas + 1

print("Koniec lotu.")
print("Czas lotu:", czas, "sekund")

#Zad 2
liczba = 2
ile = 0

while True:
    dzielniki = 0

    for i in range(1, liczba + 1):
        if liczba % i == 0:
            dzielniki = dzielniki + 1

    if dzielniki == 2:
        if ile > 0:
            print(",", end="")
        print(liczba, end="")
        ile = ile + 1

    if ile == 10:
        break

    liczba = liczba + 1

    #Zad 3
    ulice = ["Jagodowa", "Lipowa", "Kwiatowa", "Kasztanowa", "Polna"]

    for ulica in ulice:
        for blok in range(1, 6):
            for lokal in range(1, 11):
                print("ul.", ulica, "blok", blok, "lokal", lokal)

#Zad 3
przyjaciele = int(input("Podaj liczbę przyjaciół: "))
potrawy = int(input("Podaj liczbę potraw: "))

suma = 0
i = 0

while i < potrawy:
    cena = float(input("Podaj cenę potrawy: "))
    suma = suma + cena
    i = i + 1

if potrawy > 0:
    srednia = suma / potrawy
    print("Średnia cena potrawy:", srednia)
else:
    print("Nie zamówiono potraw.")

print("Cały rachunek:", suma)

if przyjaciele >= 0:
    rachunek = suma / (przyjaciele + 1)
    print("Każda osoba płaci:", rachunek)
else:
    print("Nieprawidłowa liczba przyjaciół.")

#Zad 5
for i in range(80, -1, -4):
    print(i)

#Zad 6
while True:
    liczba = int(input("Podaj liczbę: "))

    if liczba < 0:
        break

    print("Podana liczba:", liczba)

print("Koniec programu")

#Zad 7a
n = int(input("Podaj liczbę studentów: "))

suma = 0
i = 0

while i < n:
    punkty = int(input("Podaj punkty: "))

    if punkty < 0 or punkty > 100:
        print("Nieprawidłowa liczba punktów")
        continue

    suma = suma + punkty
    i = i + 1

if n > 0:
    srednia = suma / n
    print("Średnia punktów:", srednia)
else:
    print("Brak studentów")

#Zad 7b
n = int(input("Podaj liczbę studentów: "))

suma = 0
i = 0

while True:
    if i == n:
        break

    punkty = int(input("Podaj punkty: "))

    if punkty < 0 or punkty > 100:
        print("Nieprawidłowa liczba punktów")
        continue

    suma = suma + punkty
    i = i + 1

if n > 0:
    srednia = suma / n
    print("Średnia punktów:", srednia)
else:
    print("Brak studentów")

#Zad 8
tekst = "Python jest super"

print(tekst[0])
print(tekst[-1])
print(tekst[::2])
print(tekst[1::3])
print(tekst[10:])
print(tekst[::-1])

#Zad 9
#a
imie = input("Podaj imię: ")

print("Witaj", imie)

#b
wiek = input("Podaj wiek: ")

print("Twój wiek to:", wiek)

#c
imie = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")

print(imie[0], nazwisko[0])

#d
tekst = input("Podaj tekst: ")

for i in range(5):
    print(tekst)

#e
tekst1 = input("Podaj pierwszy tekst: ")
tekst2 = input("Podaj drugi tekst: ")

tekst3 = tekst1 + tekst2

print(tekst3)

#f
tekst1 = input("Podaj pierwszy tekst: ")
tekst2 = input("Podaj drugi tekst: ")

polowa1 = len(tekst1) // 2
polowa2 = len(tekst2) // 2

tekst3 = tekst1[:polowa1] + tekst2[:polowa2]

print(tekst3)