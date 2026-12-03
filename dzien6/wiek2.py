def ile_dni(lata):
    return lata * 365

def ile_tygodni(lata):
    return ile_dni(lata) // 7

def ile_miesiecy(lata):
    return lata * 12

imie = input("Jak masz na imię? ")
wiek = int(input("Ile masz lat? "))

print("Hej,", imie)
print("Żyjesz około", ile_dni(wiek), "dni")
print("To jest około", ile_tygodni(wiek), "tygodni")
print("To jest około", ile_miesiecy(wiek), "miesięcy")

