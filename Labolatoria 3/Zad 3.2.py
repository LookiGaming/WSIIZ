#Zad 1
Moja_lista = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]

print("Lista:", Moja_lista)

print("Pierwszy element:", Moja_lista[0])
print("Ostatni element:", Moja_lista[-1])

print("Długość:", len(Moja_lista))
print("Największa liczba:", max(Moja_lista))
print("Najmniejsza liczba:", min(Moja_lista))
print("Suma:", sum(Moja_lista))

print("Posortowana lista:", sorted(Moja_lista))

Moja_lista.append(6)
print("Po dodaniu 6:", Moja_lista)

Moja_lista.insert(2, 5)
print("Po wstawieniu 5:", Moja_lista)

Moja_lista.remove(3)
print("Po usunięciu 3:", Moja_lista)

Moja_lista.pop()
print("Po usunięciu ostatniego:", Moja_lista)

Moja_lista.reverse()
print("Odwrócona lista:", Moja_lista)

lista2 = [10, 20, 30]

print("Połączone listy:", Moja_lista + lista2)
print("Lista powtórzona 5 razy:", Moja_lista * 5)

print("Pierwsze 3 elementy:", Moja_lista[:3])
print("Od trzeciego elementu:", Moja_lista[2:])
print("Co drugi element:", Moja_lista[::2])
print("Lista od końca:", Moja_lista[::-1])

Moja_lista.extend(lista2)
print("Po rozszerzeniu:", Moja_lista)

Moja_lista.sort()
print("Po sortowaniu:", Moja_lista)

Moja_lista.clear()
print("Po wyczyszczeniu:", Moja_lista)

#Zad 2
imiona = ["Adam", "Kasia", "Piotr", "Ola"]

imiona.sort()
print("Posortowana lista:", imiona)

imiona.append("Marek")
imiona.append("Anna")
print("Po dodaniu osób:", imiona)

imiona.pop()
print("Po usunięciu ostatniej osoby:", imiona)

imiona.insert(2, "Tomek")
print("Po dodaniu na trzecią pozycję:", imiona)

imiona.reverse()
print("Odwrócona lista:", imiona)

imiona = imiona * 2
print("Zdublowana lista:", imiona

#Zad 3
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

#Zad 4
zdanie = input("Podaj zdanie: ")

zdanie = zdanie.lower()

alfabet = "aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźż"

litery = []

for znak in zdanie:
    if znak in alfabet:
        litery.append(znak)

litery.sort()

print("Litery w kolejności alfabetycznej:")

for litera in litery:
    print(litera, end=" ")

print()
print("Brakujące litery:")

for litera in alfabet:
    if litera not in zdanie:
        print(litera, end=" ")

#Zad 5
dni = ("Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela")

print(dni)

#Zad 6
owoce = ("jabłko", "banan", "gruszka", "banan", "banan", "malina")

ile = owoce.count("banan")

print("Liczba bananów:", ile)

#Zad 7
moja_krotka = (10, 2, 6, 6, 9, 13, 0, 1)

lista = list(moja_krotka)

lista.sort()

moja_krotka = tuple(lista)

print(moja_krotka)

#Zad 8
stopnie = (
    "Szeregowy",
    "Kapral",
    "Sierżancie",
    "Porucznik",
    "Kapitan",
    "Major",
    "Pułkownik"
)

ilosc_stopnii = len(stopnie)

Major_index = stopnie.index("Major")

Pulkownik_wystepowanie = "Pułkownik" in stopnie

print(ilosc_stopnii)
print(Major_index)
print(Pulkownik_wystepowanie)

#Zad 9
zakupy = {
    "Chleb": 5,
    "Mleko": 4,
    "Masło": 8,
    "Ser": 10,
    "Jajka": 12
}

print("Lista zakupów:")

for artykul in zakupy:
    print(artykul, zakupy[artykul], "zł")

suma = 0

for artykul in zakupy:
    suma = suma + zakupy[artykul]

print("Suma wydatków:", suma, "zł")